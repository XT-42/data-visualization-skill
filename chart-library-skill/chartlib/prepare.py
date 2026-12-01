"""Prepare all forty legacy chart shapes into shared facts and semantic views."""
import copy
from .models import Column, DataTable, PreparedChart
from .registry import load_spec, list_specs
from .inputs import load_input
from .transforms import numeric, normalize_percent, cumulative_bounds, bubble_area, diameter_areas

def _validate(spec,data):
    from jsonschema import Draft202012Validator
    errors=sorted(Draft202012Validator(spec['data_schema']).iter_errors(data),key=lambda e:str(list(e.path)))
    if errors:
        error=errors[0]; path='$'+''.join('['+str(k)+']' if isinstance(k,int) else '.'+k for k in error.path)
        raise ValueError(f'{spec["id"]}: {path}: {error.message}')
    n=int(spec['id'][1:3])
    def same(values,count,path):
        if len(values)!=count:raise ValueError(f'{path}: expected {count} values, received {len(values)}')
    def unique(values,path):
        if len(set(values))!=len(values):raise ValueError(f'{path}: duplicate identifiers are not allowed')
    if n==1 and data.get('tables'):
        same(data.get('table_years',['2024','2025','2030']),3,'table_years')
    if n==3:
        for i,p in enumerate(data['panels']):
            same(p.get('years',['A','B']),2,f'panels[{i}].years')
            for j,s in enumerate(p['segments']):same(s['values'],2,f'panels[{i}].segments[{j}].values')
    if n==6:
        for key,default in [('x_bounds',[33,66]),('y_bounds',[25,65])]:
            a=data.get(key,default); same(a,2,key)
            if not 0<a[0]<a[1]<100:raise ValueError(key+': expected increasing bounds strictly within 0..100')
    if n==8:
        for i,row in enumerate(data['rows']):same(row['values'],len(data['columns']),f'rows[{i}].values')
    if n in (19,4):
        rows=data['rows'] if n==4 else [item for g in data['groups'] for item in g['items']+([g['total']] if g.get('total') else [])]
        low,high=('aum_min','aum_max') if n==4 else ('min','max')
        for row in rows:
            if row.get(low) is not None and row.get(high) is not None and row[low]>row[high]:raise ValueError(f'{low} must not exceed {high}')
    if n==23:
        labels=[node['label'] for node in data['nodes']];unique(labels,'nodes.label')
        for flow in data.get('flows',[]):
            if flow['to'] not in labels or isinstance(flow['from'],str) and flow['from'] not in labels:raise ValueError('flows: unknown node reference')
    if n==25:
        tree=data.get('tree',{'nodes':[],'edges':[]}); ids=[node['id'] for node in tree['nodes']];unique(ids,'tree.nodes.id')
        for edge in tree['edges']:
            same(edge,2,'tree.edges')
            if any(x not in ids for x in edge):raise ValueError('tree.edges: unknown node reference')
    if n==26:
        for i,r in enumerate(data['regions']):
            for key in ('txn','non'):same(r[key],len(data.get('years',['2019','2025','2030'])),f'regions[{i}].{key}')
            for pair in r.get('cagr',[]):same(pair,2,'cagr pair')
    if n in (27,30,36):
        rows=data['items'] if n==30 else data['series']; cats=data['stages'] if n==36 else data['periods']
        for i,row in enumerate(rows):same(row['values'],len(cats),f'values[{i}]')
    if n in (31,32):
        matrix=data['matrix'] if n==31 else data['values']; same(matrix,len(data['row_labels']),'matrix rows')
        width=len(data['cols'] if n==31 else data['col_labels'])
        for i,row in enumerate(matrix):same(row,width,f'matrix[{i}]')
    if n==39:
        for i,p in enumerate(data['panels']):
            for key in ('bars','bubbles'):
                if p.get(key):same(p[key],len(p.get('categories',[])),f'panels[{i}].{key}')
    if n==40:
        names=[s['name'] for s in data['series']];unique(names,'series.name')
        for i,row in enumerate(data['rows']):
            unknown=set(row.get('values',{}))-set(names)
            if unknown:raise ValueError(f'rows[{i}].values: unknown series names {sorted(unknown)}')

def prepare(chart_id, data, style=None, mapping=None):
    spec=load_spec(chart_id)
    d=load_input(data,mapping=mapping,spec=spec)
    d=copy.deepcopy(d)
    _validate(spec,d)
    from themes import get_theme
    n=int(spec['id'][1:3]); supplied=dict(style or {})
    default=spec['default_theme']
    # Base tokens plus selected theme retains old names and supplements semantic roles.
    default=spec.get('default_theme',default)
    st=get_theme(default); st.update(get_theme(supplied.get('theme') or default))
    st.update({k:copy.deepcopy(v['default']) for k,v in spec.get('parameters',{}).items() if v.get('default') is not None and k!='theme'}); st.update(supplied)
    st.setdefault('theme',default)
    st.setdefault('positive',st.get('green_bright','#21BF61')); st.setdefault('negative',st.get('coral','#F48067'))
    tables=[]; views=[]; warnings=[]
    def table(key,rows,numeric_keys=(),formulas=None,pointers=None):
        rows=[dict(r) for r in rows]; formulas=formulas or {}
        ptrs=pointers or [r.pop('_source_paths',None) or {} for r in rows]
        for j,r in enumerate(rows): r.setdefault('row_id',str(j+1))
        keys=list(dict.fromkeys(k for r in rows for k in r))
        cols=[Column(k,k,'boolean' if any(isinstance(r.get(k),bool) for r in rows) else 'number' if k in numeric_keys or any(isinstance(r.get(k),(int,float)) and not isinstance(r.get(k),bool) for r in rows) else 'string') for k in keys]
        ptrs=[{k:v for k,v in p.items() if k not in formulas} for p in ptrs]
        t=DataTable(key,cols,rows,formulas,ptrs); tables.append(t); return key
    def view(kind,key,cat,series=(),title='',**options):
        ss=[dict(s) if isinstance(s,dict) else {'name':s,'value':s} for s in series]
        views.append({'kind':kind,'title':title or st.get('title',''),'table':key,'category':cat,'series':ss,'options':options})
    def simple(rows,cat='label',values=('value',),kind='bar',key='main',title='',**opts):
        table(key,rows,values); view(kind,key,cat,values,title,**opts)
    def info(key,rows,title=''):
        table(key,rows); view('table',key,next(iter(rows[0]),'label') if rows else 'label',title=title)
    def number(v): return numeric(v)
    def normal_rows(items,label='label',value='value'):
        return [dict(it,**{value:number(it.get(value))}) for it in items]
    def stacked_groups(groups,key='main',name='name',segments='segments',horizontal=True):
        labels=list(dict.fromkeys(s.get('label','') for g in groups for s in g[segments]))
        keys=['s'+str(i) for i in range(len(labels))]; rawkeys=['raw_'+k for k in keys]; rows=[]
        for g in groups:
            lookup={s.get('label',''):s.get('value') for s in g[segments]}
            raw=[number(lookup.get(lab)) for lab in labels]; pct=normalize_percent(raw)
            rows.append(dict({'label':g.get(name,'')},**dict(zip(rawkeys,raw)),**dict(zip(keys,pct))))
        formulas={k:{'op':'normalize','column':rk,'columns':rawkeys} for k,rk in zip(keys,rawkeys)}
        table(key,rows,keys+rawkeys,formulas)
        view('stacked_barh' if horizontal else 'stacked',key,'label',[{'name':lab,'value':k} for lab,k in zip(labels,keys)],normalized=True,unit='%')
    if n==1:
        rows=normal_rows(d['regions'],value='usd')
        for r in rows:
            for k in ('local','cagr_usd','cagr_local'): r[k]=number(r.get(k))
        table('regions',rows,('usd','local','cagr_usd','cagr_local'))
        view('bar','regions','name',('usd','local'))
        view('bar','regions','name',('cagr_usd','cagr_local'),title='CAGR',unit='%')
        for i,t in enumerate(d.get('tables') or []): info('detail_'+str(i),t.get('rows',[]),t.get('region',''))
        warnings.append('CAGR dot pairs are represented by a separate editable view; original map silhouette was already simplified.')
    elif n==2:
        rows=[]
        for i,r in enumerate(d['rows']):
            rr=dict(r); rr['rank']=r.get('rank',i+1); rr['v_now']=number(r.get('v_now')); rr['v_future']=number(r.get('v_future'))
            if rr['v_future'] is None: rr['v_future']=rr['v_now']
            rr['cagr']=number(r.get('cagr')); rows.append(rr)
        simple(rows,cat='name',values=('v_now','v_future'),kind='barh')
        warnings.append('Rank/CAGR/growth annotation columns are preserved in the editable source table.')
    elif n==3:
        for i,p in enumerate(d['panels']):
            segs=p['segments']; raw=[[number(s['values'][j]) for s in segs] for j in range(2)]
            pct=[normalize_percent(v) for v in raw]; rows=[]; rawkeys=['raw_'+str(k) for k in range(len(segs))]; pkeys=['pct_'+str(k) for k in range(len(segs))]
            for j,year in enumerate(p.get('years',['A','B'])[:2]): rows.append(dict({'year':str(year)},**dict(zip(rawkeys,raw[j])),**dict(zip(pkeys,pct[j]))))
            key='panel_'+str(i); table(key,rows,rawkeys+pkeys,{k:{'op':'normalize','column':rk,'columns':rawkeys} for k,rk in zip(pkeys,rawkeys)})
            view('stacked',key,'year',[{'name':s['label'],'value':k} for s,k in zip(segs,pkeys)],p.get('title',''),normalized=True,unit='%')
        warnings.append('Cross-year dashed connectors and free-positioned legends are approximated.')
    elif n==4:
        rows=[]
        for r in d['rows']:
            lo=number(r.get('aum_min')); hi=number(r.get('aum_max'))
            rows.append(dict(r,offset=lo,span=hi-lo if lo is not None and hi is not None else None))
        table('main',rows,('aum_min','aum_max','offset','span'),{'offset':{'op':'identity','column':'aum_min'},'span':{'op':'difference','left':'aum_max','right':'aum_min'}})
        view('stacked_barh','main','market',('offset','span'),hidden_series=['offset'],range=True)
    elif n==5:
        items=d['items']; vals=[number(it.get('value')) for it in items]; starts,ends=cumulative_bounds(vals)
        rows=[{'label':it.get('label',''),'raw_value':v,'start':a,'end':b,'offset':min(a,b),'positive':max(v,0) if v is not None else None,'negative_raw':-v if v is not None else None,'negative':max(-v,0) if v is not None else None,'cagr':number(it.get('cagr'))} for it,v,a,b in zip(items,vals,starts,ends)]
        total=number(d.get('total')); total=sum(v or 0 for v in vals) if total is None else total
        rows.append({'label':d.get('total_label','Total'),'raw_value':total,'start':0,'end':total,'offset':min(0,total),'positive':max(total,0),'negative_raw':-total,'negative':max(-total,0),'cagr':number(d.get('total_cagr')),'is_total':True})
        for i,r in enumerate(rows):
            r['_source_paths']={'label':f'/items/{i}/label','raw_value':f'/items/{i}/value','cagr':f'/items/{i}/cagr'} if i<len(items) else {'raw_value':'/total'} if 'total' in d else {}
        f={'start':{'op':'cumsum','column':'raw_value','exclude_current':True,'total_last':True},'end':{'op':'cumsum','column':'raw_value','total_last':True},'offset':{'op':'clamp','column':'start','max_column':'end'},'positive':{'op':'clamp','column':'raw_value','min':0},'negative_raw':{'op':'difference','left':0,'right':'raw_value'},'negative':{'op':'clamp','column':'negative_raw','min':0}}
        table('main',rows,tuple(k for k in rows[0] if k not in ('label','_source_paths','is_total')),f)
        if d.get('total') is None: tables[-1].cell_formulas={len(rows)-1:{'raw_value':{'op':'sum','column':'raw_value','exclude_total':True,'exclude_self':True}}}
        view('stacked','main','label',[{'name':'offset','value':'offset'},{'name':'increase','value':'positive','base':'offset','color':st['positive']},{'name':'decrease','value':'negative','base':'offset','color':st['negative']}],waterfall=True,hidden_series=['offset'],total_row=len(rows)-1,formula_exceptions={len(rows)-1:['start','end','offset']})
        warnings.append('Explicit total is preserved; total bar must use zero baseline rather than cumulative helper formulas.')
        # Excel stacks positive/negative values on different sides of zero.
        # Split a floating interval at zero; a single offset fails for negative totals.
        from .transforms import evaluate
        t=tables[-1]
        extra={
            'high':{'op':'clamp','column':'start','min_column':'end'},
            'base_positive':{'op':'clamp','column':'offset','min':0},
            'base_negative':{'op':'clamp','column':'high','max':0},
            'high_positive':{'op':'clamp','column':'high','min':0},
            'low_negative':{'op':'clamp','column':'offset','max':0},
            'span_positive':{'op':'difference','left':'high_positive','right':'base_positive'},
            'span_negative':{'op':'difference','left':'low_negative','right':'base_negative'},
        }
        for sign in ('increase','decrease'):
            for zone in ('positive','negative'):
                extra[sign+'_'+zone]={'op':'choose_sign','column':'raw_value','value':'span_'+zone,'nonnegative':sign=='increase'}
        for key,recipe in extra.items():
            t.columns.append(Column(key,key,'number'));t.formulas[key]=recipe
            for i,row in enumerate(t.rows):row[key]=evaluate(recipe,t.rows,i)
        views[-1]['options']['excel_series']=[
            {'name':'Base +','value':'base_positive','hidden':True},
            {'name':'Base -','value':'base_negative','hidden':True},
        ]+[
            {'name':sign,'value':sign+'_'+zone,'color':st['positive'] if sign=='increase' else st['negative']}
            for sign in ('increase','decrease') for zone in ('positive','negative')
        ]
    elif n==6:
        rows=[dict(p,x=number(p.get('x')) if number(p.get('x')) is not None else 50,y=number(p.get('y')) if number(p.get('y')) is not None else 50,area=bubble_area(p.get('size'))) for p in d['points']]
        table('main',rows,('x','y','size','area'),{'area':{'op':'log_area','column':'size'}})
        view('bubble','main','label',[{'name':'market','x':'x','value':'y','size':'area'}],sizemode='area',x_range=[0,100],y_range=[0,100],hover_fields=['label','x','y','size'])
        warnings.append('Bubble area uses the legacy logarithmic calibration; band decorations and label nudging may differ.')
    elif n==7:
        rows=[{'capability':r.get('capability',''),'stage':s,'bullet':str(b)} for r in d['rows'] for j,s in enumerate(d['stages']) for b in (r['cells'][j] if j<len(r['cells']) and r['cells'][j] else [''])]
        info('roadmap',rows); warnings.append('Editable worksheet matrix; chevron headers are simplified.')
    elif n==8:
        dots=[]; texts=[]; flat=[v for r in d['rows'] if r.get('mode','dot')=='dot' for v in r['values']]
        nc,nr=len(d['columns']),len(d['rows'])
        fw,fh=st.get('figsize') or (2.2+1.05*nc,1.6+1.35*nr)
        diameter_cap=min(.84/nc*.82,.90/nr*.72)*min(fw*.94*72,fh*.78*72)
        areas=iter(diameter_areas(flat,max_diameter=diameter_cap))
        for i,r in enumerate(d['rows']):
            for j,v in enumerate(r['values']):
                if j>=len(d['columns']): break
                item={'metric':r.get('metric',''),'market':d['columns'][j].get('label',''),'x':j,'y':len(d['rows'])-i-1,'value':number(v),'suffix':r.get('suffix','')}
                if r.get('mode','dot')=='dot': item['area']=next(areas); dots.append(item)
                else: texts.append(item)
        if dots:
            table('dots',dots,('x','y','value','area'),{'area':{'op':'square','column':'value','scale_by_max':True,'max_diameter':diameter_cap,'min_diameter':3}}); view('bubble','dots','market',[{'name':'dot','x':'x','value':'y','size':'area'}],sizemode='area',x_tickvals=list(range(len(d['columns']))),x_ticktext=[c.get('label','') for c in d['columns']],y_tickvals=[len(d['rows'])-i-1 for i in range(len(d['rows']))],y_ticktext=[r.get('metric','') for r in d['rows']],hover_fields=['metric','market','value','suffix'])
        if texts: info('text_rows',texts)
        warnings.append('Diameter encoding is preserved as shared squared areas; worksheet text rows are separate.')
    elif n==9:
        info('kpis',d.get('kpis',[])); info('cards',d.get('cards',[]))
        if d.get('banner'): info('banner',[{'text':d['banner']}])
    elif n==10:
        info('matrix',[{'stage':s.get('name',''),'unlock':s.get('unlock',''),'tier':tier,'text':s.get('cells',{}).get(tier)} for s in d['stages'] for tier in ('primarily_ai','ai_augmented','top_opportunity','human_led')])
    elif n==11:
        info('stats',d['stats']); warnings.append('Icons use editable text/worksheet decoration rather than original geometric glyphs.')
    elif n==12:
        rows=[dict(d[k],label=d[k].get('label',k),raw_value=number(d[k].get('value')),value=None if number(d[k].get('value')) is None else max(number(d[k].get('value')),0)) for k in ('before','after')]
        table('main',rows,('raw_value','value'),{'value':{'op':'clamp','column':'raw_value','min':0}}); view('barh','main','label',('value',),direction=d.get('direction','auto'))
    elif n==13:
        simple(normal_rows(d['items']),unit=d.get('unit',''),benchmark=d.get('benchmark'),benchmark_label=d.get('benchmark_label',''))
    elif n==14:
        for i,g in enumerate(d['gauges']):
            raw=number(g.get('value')); v=None if raw is None else min(max(raw,0),100)
            simple([{'label':'value','raw_value':raw,'value':v,'_source_paths':{'raw_value':f'/gauges/{i}/value'}},{'label':'remaining','raw_value':None,'value':None if v is None else 100-v}],kind='donut',key='gauge_'+str(i),title=g.get('label',''),unit='%')
            tables[-1].cell_formulas={0:{'value':{'op':'clamp','column':'raw_value','min':0,'max':100}},1:{'value':{'op':'difference','left':100,'right':'value','right_index':0}}}
    elif n==15:
        rows=normal_rows(d['items'])
        for i,r in enumerate(rows):r['_source_paths']={k:f'/items/{i}/{k}' for k in ('label','value') if k in d['items'][i]}
        rows=sorted(rows,key=lambda r:-(r['value'] or 0)) if d.get('sort',False) else rows
        simple(rows,kind='barh',unit=d.get('unit',''))
    elif n==16:
        rows=[dict(r,diverging_value=number(r.get('diverging_value')),companion_value=number(r.get('companion_value'))) for r in d['categories']]
        table('main',rows,('diverging_value','companion_value')); view('barh','main','label',('diverging_value',),d.get('left_title','')); view('barh','main','label',('companion_value',),d.get('right_title',''))
    elif n==17:
        info('cases',[{'section':s['name'],'stage':t['name'],'label':c['label'],'status':c.get('status','few_started')} for s in d['sections'] for t in s['stages'] for c in t['cases']])
    elif n==18:
        stacked_groups(d['groups'])
    elif n==19:
        rows=[]
        for g in d['groups']:
            for it in list(g['items'])+([dict(g['total'],is_total=True)] if g.get('total') else []):
                lo=number(it.get('min')); hi=number(it.get('max')); rows.append(dict(it,group=g.get('name',''),offset=lo,span=hi-lo if lo is not None and hi is not None else None))
        table('main',rows,('min','max','offset','span'),{'offset':{'op':'identity','column':'min'},'span':{'op':'difference','left':'max','right':'min'}}); view('stacked_barh','main','label',('offset','span'),hidden_series=['offset'],range=True,unit=d.get('unit',''))
    elif n==20:
        info('steps',[dict(step,side=side,sequence=i+1,panel_title=d[side].get('title','')) for side in ('left','right') for i,step in enumerate(d[side]['steps'])])
    elif n==21:
        info('layers',d['layers'])
    elif n==22:
        years=d.get('years',['2019','2024','2029']); rows=[]
        for r in d['rows']:
            rr={k:v for k,v in r.items() if k!='sizes'}
            rr.update({'year_'+str(i):number(r.get('sizes',{}).get(str(y))) for i,y in enumerate(years)}); rows.append(rr)
        table('main',rows,tuple('year_'+str(i) for i in range(len(years)))); view('table','main','name'); warnings.append('Booking-center sparklines are represented by editable year columns.')
    elif n==23:
        rows=[dict(r,x=number(r['x']),y=number(r['y'])) for r in d['nodes']]
        table('nodes',rows,('x','y','cagr','inflow')); view('scatter','nodes','label',[{'name':'nodes','x':'x','value':'y'}],x_range=[0,100],y_range=[0,100])
        if d.get('flows'): info('flows',d['flows'])
        if d.get('sources'): info('sources',d['sources'])
        warnings.append('Node coordinates are retained; curved arrows are listed as editable flow records rather than Sankey widths.')
    elif n==24:
        labels=d.get('segment_labels',['Source 1','Source 2','Source 3','Source 4'])
        groups=[{'name':c.get('name',''),'segments':[{'label':labels[i] if i<len(labels) else 'Segment '+str(i+1),'value':v} for i,v in enumerate(c['segments'])]} for c in d['columns']]
        stacked_groups(groups,horizontal=False)
        info('annotations',[{'name':c.get('name',''),'total_growth':c.get('total_growth',''),'kpi_size':c.get('kpi',{}).get('size',''),'kpi_cagr':c.get('kpi',{}).get('cagr','')} for c in d['columns']])
    elif n==25:
        tree=d.get('tree',{'nodes':[],'edges':[]})
        if tree.get('nodes'):
            table('nodes',tree['nodes'],('x','y')); view('scatter','nodes','label',[{'name':'nodes','x':'x','value':'y'}])
        if tree.get('edges'): info('edges',[{'from':e[0],'to':e[1]} for e in tree['edges']])
        info('levers',[dict(l,module=m['name']) for m in d['modules'] for l in m['levers']]); warnings.append('Tree links and lever cards use editable tables; displayed node values are not computed parent totals.')
    elif n==26:
        years=d.get('years',['2019','2025','2030'])
        for i,r in enumerate(d['regions']):
            rows=[{'year':str(y),'transaction':number(r['txn'][j]),'non_transaction':number(r['non'][j])} for j,y in enumerate(years)]
            simple(rows,cat='year',values=('non_transaction','transaction'),kind='stacked',key='region_'+str(i),title=r['name'])
            growth,cagr=r.get('growth',[]),r.get('cagr',[])
            periods=d.get('periods',['2019-2025','2025-2030'])
            if growth or cagr:
                info('rates_'+str(i),[{'period':periods[k] if k<len(periods) else str(k+1),
                    'growth':growth[k] if k<len(growth) else None,
                    'non_cagr':cagr[k][0] if k<len(cagr) else None,
                    'txn_cagr':cagr[k][1] if k<len(cagr) else None} for k in range(max(len(growth),len(cagr)))])
    elif n==27:
        keys=['s'+str(i) for i in range(len(d['series']))]; rows=[dict({'period':p},**{k:number(s['values'][j]) for k,s in zip(keys,d['series'])}) for j,p in enumerate(d['periods'])]
        table('main',rows,keys); view('line','main','period',[{'name':s['name'],'value':k,'color':s.get('color',st['positive'])} for k,s in zip(keys,d['series'])],connect_gaps=True)
        info('annual_tsr',[{'name':s['name'],'annual_tsr':s.get('annual_tsr')} for s in d['series']])
    elif n==28:
        info('battlegrounds',d['rows'])
    elif n==29:
        rows=[dict(r,left_raw=number(r.get('left')),left=None if number(r.get('left')) is None else -abs(number(r.get('left'))),right=number(r.get('right'))) for r in d['rows']]
        table('main',rows,('left_raw','left','right'),{'left':{'op':'negative_abs','column':'left_raw'}}); view('barh','main','label',('left','right'),diverging=True)
        if d.get('summary'): info('summary',d['summary'])
    elif n==30:
        periods=d['periods']; keys=['p'+str(i) for i in range(len(periods))]
        rows=[dict({'label':it.get('label',''),'growth':it.get('growth','')},**{k:number(it['values'][j]) for j,k in enumerate(keys)}) for it in d['items']]
        table('main',rows,keys); view('bar','main','label',[{'name':p,'value':k} for p,k in zip(periods,keys)])
        if d.get('summary'): info('summary',d['summary'])
    elif n==31:
        keys=['c'+str(i) for i in range(len(d['cols']))]
        rows=[dict({'label':label},**{k:d['matrix'][i][j] for j,k in enumerate(keys)}) for i,label in enumerate(d['row_labels'])]
        table('matrix',rows,keys); view('table','matrix','label',column_labels={k:c['label'] for k,c in zip(keys,d['cols'])},heatmap=True)
    elif n==32:
        if len(d['row_labels'])*len(d['col_labels']) > 100:
            keys=['c'+str(j) for j in range(len(d['col_labels']))]
            rows=[dict({'label':label},**{key:number(d['values'][i][j]) for j,key in enumerate(keys)}) for i,label in enumerate(d['row_labels'])]
            table('matrix',rows,keys)
            view('table','matrix','label',heatmap=True,column_labels=dict(zip(keys,d['col_labels'])))
            warnings.append('More than 100 donut cells: an editable heatmap table preserves every value without creating hundreds of chart objects.')
        else:
            for i,rl in enumerate(d['row_labels']):
                for j,cl in enumerate(d['col_labels']):
                    raw=number(d['values'][i][j]); v=None if raw is None else min(max(raw,0),100)
                    simple([{'label':'value','value':v,'raw_value':raw,'_source_paths':{'raw_value':f'/values/{i}/{j}'}},{'label':'remaining','value':None if v is None else 100-v,'raw_value':None}],kind='donut',key='cell_'+str(i)+'_'+str(j),title=str(rl)+' / '+str(cl),unit='%')
                    tables[-1].cell_formulas={0:{'value':{'op':'clamp','column':'raw_value','min':0,'max':100}},1:{'value':{'op':'difference','left':100,'right':'value','right_index':0}}}
    elif n==33:
        simple(normal_rows(d['items'],value='multiple'),values=('multiple',),kind='barh',unit=d.get('unit','x'))
    elif n==34:
        # Legacy normalizes geometry across the complete decomposition, not per group.
        rows=[{'label':s['label'],'group':g['name'],'raw_value':number(s.get('value'))} for g in d['groups'] for s in g['segments']]
        pct=normalize_percent([r['raw_value'] for r in rows])
        for r,v in zip(rows,pct): r['percentage']=v
        table('segments',rows,('raw_value','percentage'),{'percentage':{'op':'normalize','column':'raw_value'}}); view('barh','segments','label',('percentage',),unit='%')
        info('groups',[{k:v for k,v in g.items() if k!='segments'} for g in d['groups']])
        if d.get('changes'): info('changes',d['changes'])
        warnings.append('Whole-decomposition shares are shown as editable bars; rounded source group totals remain independent annotations.')
    elif n==35:
        rows=[]
        for r in d['rows']:
            ai=r.get('ai_type') or {}; pr=number(ai.get('predictive')); pr=50 if pr is None else pr
            gen=number(ai.get('genai')); gen=100-pr if gen is None else gen
            rows.append(dict({k:v for k,v in r.items() if k!='ai_type'},predictive=pr,genai=gen))
        table('main',rows,('predictive','genai','adoption','impact_current','impact_expected')); view('table','main','workflow'); view('barh','main','workflow',('adoption',),title='Adoption'); view('barh','main','workflow',('impact_current','impact_expected'),title='Impact')
        warnings.append('Mixed pie/bar/dumbbell row layout is decomposed into editable tables and chart panels.')
    elif n==36:
        keys=['s'+str(i) for i in range(len(d['series']))]
        rows=[dict({'stage':stage},**{k:number(s['values'][j]) for k,s in zip(keys,d['series'])}) for j,stage in enumerate(d['stages'])]
        table('main',rows,keys); view('area','main','stage',[{'name':s['name'],'value':k,'color':s.get('color',st['positive'])} for k,s in zip(keys,d['series'])])
        info('annotations',[{'name':s['name'],'deployed_total':s.get('deployed_total','')} for s in d['series']])
    elif n==37:
        if d.get('iceberg'): info('iceberg',d['iceberg'])
        if d.get('challenges'): simple(normal_rows(d['challenges']),kind='barh',key='challenges')
        warnings.append('Iceberg outline is represented by editable zone/percentage records, not an area-proportional chart.')
    elif n==38:
        for pi,p in enumerate(d['panels']):
            labels=list(dict.fromkeys(s['label'] for c in p['columns'] for s in c['segments'])); keys=['s'+str(i) for i in range(len(labels))]; rawkeys=['raw_'+k for k in keys]
            totals=[max(number(c.get('total')) or 0,0.001) for c in p['columns']]; tsum=sum(totals); rows=[]
            for c,t in zip(p['columns'],totals):
                by={s['label']:s.get('value') for s in c['segments']}; raw=[number(by.get(l)) for l in labels]; pct=normalize_percent(raw)
                rows.append(dict({'label':c.get('label',''),'total':number(c.get('total')),'weight':t,'width':t/tsum,'growth':number(c.get('growth'))},**dict(zip(rawkeys,raw)),**dict(zip(keys,pct))))
            recipes={k:{'op':'normalize','column':rk,'columns':rawkeys} for k,rk in zip(keys,rawkeys)}
            recipes.update({'weight':{'op':'clamp','column':'total','min':0.001,'missing':0.001},'width':{'op':'normalize','column':'weight','scale':1}})
            key='panel_'+str(pi); table(key,rows,keys+rawkeys+['total','weight','width','growth'],recipes)
            view('stacked',key,'label',[{'name':lab,'value':k} for lab,k in zip(labels,keys)],p.get('name',''),variable_width=True,width='width',normalized=True,unit='%')
        warnings.append('Excel equal-width stacked-column approximation cannot preserve variable-width Marimekko geometry; raw totals and widths remain editable.')
    elif n==39:
        for i,p in enumerate(d['panels']):
            rows=[{'label':cat,'bar':number(p.get('bars',[])[j]) if j<len(p.get('bars',[])) else None,'bubble':number(p.get('bubbles',[])[j]) if j<len(p.get('bubbles',[])) else None,'change':p.get('changes',[])[j] if j<len(p.get('changes',[])) else ''} for j,cat in enumerate(p.get('categories',[]))]
            simple(rows,values=('bar',),key='panel_'+str(i),title=p.get('title',''))
            warnings.append('Panel '+str(i+1)+': threshold bubble badges/change labels retained as editable table columns, separate from native bars.')
    elif n==40:
        keys=['s'+str(i) for i in range(len(d['series']))]
        rows=[dict({'label':r.get('label',''),'group':r.get('group',''),'position':len(d['rows'])-i-1},**{k:number(r.get('values',{}).get(s['name'])) for k,s in zip(keys,d['series'])}) for i,r in enumerate(d['rows'])]
        table('main',rows,keys+['position']); view('scatter','main','label',[{'name':s['name'],'x':k,'value':'position','color':s.get('color',st['positive'])} for k,s in zip(keys,d['series'])],x_range=[0,d.get('xmax',100)],y_tickvals=[len(d['rows'])-i-1 for i in range(len(d['rows']))],y_ticktext=[r.get('label','') for r in d['rows']])
    else: raise ValueError('No semantic adapter for '+spec['id'])
    # Bind editable original facts by explicit structural paths, never by matching values.
    def existing(pointer):
        x=d
        try:
            for part in pointer.split('/')[1:]:
                part=part.replace('~1','/').replace('~0','~')
                x=x[int(part)] if isinstance(x,list) else x[part]
            return True
        except (KeyError,IndexError,ValueError,TypeError):return False
    def bound(t,i,mapping):
        target=t.source_paths[i]
        target.update({k:p for k,p in mapping.items() if k not in t.formulas and existing(p)})
    def direct(t,root,aliases=None):
        aliases=aliases or {}
        for i,row in enumerate(t.rows):bound(t,i,{k:f'{root}/{i}/{aliases.get(k,k)}' for k in row if k!='row_id'})
    for t in tables:
        if n==1:
            direct(t,'/regions' if t.key=='regions' else '/tables/'+t.key.split('_')[-1]+'/rows')
        elif n in (2,4,28,29,35):
            direct(t,'/rows',{'left_raw':'left'})
            if n==35:
                for i,row in enumerate(t.rows):bound(t,i,{'predictive':f'/rows/{i}/ai_type/predictive','genai':f'/rows/{i}/ai_type/genai'})
            if n==29 and t.key=='summary': direct(t,'/summary')
        elif n==3:
            pi=int(t.key.split('_')[-1])
            for j,row in enumerate(t.rows):bound(t,j,dict({'year':f'/panels/{pi}/years/{j}'},**{k:f'/panels/{pi}/segments/{k[4:]}/values/{j}' for k in row if k.startswith('raw_')}))
        elif n==6:direct(t,'/points')
        elif n==7:
            paths=[]
            for i,r in enumerate(d['rows']):
                for j,s in enumerate(d['stages']):
                    cell=r['cells'][j] if j<len(r['cells']) and r['cells'][j] else ['']
                    for k,_ in enumerate(cell):paths.append({'capability':f'/rows/{i}/capability','stage':f'/stages/{j}','bullet':f'/rows/{i}/cells/{j}/{k}'})
            for i,m in enumerate(paths):bound(t,i,m)
        elif n==8:
            paths=[]
            for i,r in enumerate(d['rows']):
                if (r.get('mode','dot')=='dot') != (t.key=='dots'):continue
                for j,_ in enumerate(r['values'][:len(d['columns'])]):paths.append({'metric':f'/rows/{i}/metric','market':f'/columns/{j}/label','value':f'/rows/{i}/values/{j}','suffix':f'/rows/{i}/suffix'})
            for i,m in enumerate(paths):bound(t,i,m)
        elif n==9:
            if t.key=='banner':bound(t,0,{'text':'/banner'})
            else:direct(t,'/'+t.key)
        elif n==10:
            tiers=('primarily_ai','ai_augmented','top_opportunity','human_led')
            for j,row in enumerate(t.rows):
                i,ti=divmod(j,4);bound(t,j,{'stage':f'/stages/{i}/name','unlock':f'/stages/{i}/unlock','text':f'/stages/{i}/cells/{tiers[ti]}'})
        elif n==11:direct(t,'/stats')
        elif n==12:
            for i,key in enumerate(('before','after')):bound(t,i,{'label':f'/{key}/label','unit':f'/{key}/unit','raw_value':f'/{key}/value'})
        elif n in (13,33):direct(t,'/items')
        elif n==16:direct(t,'/categories')
        elif n==17:
            paths=[{'section':f'/sections/{si}/name','stage':f'/sections/{si}/stages/{ti}/name','label':f'/sections/{si}/stages/{ti}/cases/{ci}/label','status':f'/sections/{si}/stages/{ti}/cases/{ci}/status'} for si,s in enumerate(d['sections']) for ti,stage in enumerate(s['stages']) for ci,c in enumerate(stage['cases'])]
            for i,m in enumerate(paths):bound(t,i,m)
        elif n in (18,24):
            if t.key=='annotations':
                for i,r in enumerate(t.rows):bound(t,i,{'name':f'/columns/{i}/name','total_growth':f'/columns/{i}/total_growth','kpi_size':f'/columns/{i}/kpi/size','kpi_cagr':f'/columns/{i}/kpi/cagr'})
            else:
                labels=[s['name'] for s in views[0]['series']]
                groups=d['groups'] if n==18 else d['columns']
                for i,g in enumerate(groups):
                    root='/groups' if n==18 else '/columns'; m={'label':f'{root}/{i}/name'}
                    for j,lab in enumerate(labels):
                        si=next((k for k,s in enumerate(g['segments']) if isinstance(s,dict) and s.get('label')==lab),None) if n==18 else j
                        if si is not None:m['raw_s'+str(j)]=f'{root}/{i}/segments/{si}'+('/value' if n==18 else '')
                    bound(t,i,m)
        elif n==19:
            paths=[]
            for gi,g in enumerate(d['groups']):
                for ii,it in enumerate(g['items']):paths.append({k:f'/groups/{gi}/items/{ii}/{k}' for k in it})
                if g.get('total'):paths.append({k:f'/groups/{gi}/total/{k}' for k in g['total']})
            for i,m in enumerate(paths):bound(t,i,m)
        elif n==20:
            paths=[dict({k:f'/{side}/steps/{j}/{k}' for k in step},panel_title=f'/{side}/title') for side in ('left','right') for j,step in enumerate(d[side]['steps'])]
            for i,m in enumerate(paths):bound(t,i,m)
        elif n==21:direct(t,'/layers')
        elif n==22:
            direct(t,'/rows')
            for i,row in enumerate(t.rows):bound(t,i,{'year_'+str(j):f'/rows/{i}/sizes/{year}' for j,year in enumerate(d.get('years',['2019','2024','2029']))})
        elif n==23:direct(t,'/'+t.key)
        elif n==25:
            if t.key=='nodes':direct(t,'/tree/nodes')
            elif t.key=='edges':
                for i,row in enumerate(t.rows):bound(t,i,{'from':f'/tree/edges/{i}/0','to':f'/tree/edges/{i}/1'})
            else:
                paths=[dict({k:f'/modules/{mi}/levers/{li}/{k}' for k in lever},module=f'/modules/{mi}/name') for mi,m in enumerate(d['modules']) for li,lever in enumerate(m['levers'])]
                for i,m in enumerate(paths):bound(t,i,m)
        elif n==26:
            ri=int(t.key.split('_')[-1])
            for j,row in enumerate(t.rows):bound(t,j,{'year':f'/years/{j}','transaction':f'/regions/{ri}/txn/{j}','non_transaction':f'/regions/{ri}/non/{j}'} if t.key.startswith('region_') else {'period':f'/periods/{j}','growth':f'/regions/{ri}/growth/{j}','non_cagr':f'/regions/{ri}/cagr/{j}/0','txn_cagr':f'/regions/{ri}/cagr/{j}/1'})
        elif n in (27,36):
            if t.key=='annotations' or t.key=='annual_tsr':direct(t,'/series')
            else:
                cats='stages' if n==36 else 'periods';cat='stage' if n==36 else 'period'
                for j,row in enumerate(t.rows):bound(t,j,dict({cat:f'/{cats}/{j}'},**{k:f'/series/{k[1:]}/values/{j}' for k in row if k.startswith('s') and k[1:].isdigit()}))
        elif n==30:
            if t.key=='summary':direct(t,'/summary')
            else:
                for i,row in enumerate(t.rows):bound(t,i,dict({'label':f'/items/{i}/label','growth':f'/items/{i}/growth'},**{k:f'/items/{i}/values/{k[1:]}' for k in row if k.startswith('p') and k[1:].isdigit()}))
        elif n==31:
            for i,row in enumerate(t.rows):bound(t,i,dict({'label':f'/row_labels/{i}'},**{k:f'/matrix/{i}/{k[1:]}' for k in row if k.startswith('c') and k[1:].isdigit()}))
        elif n==32 and t.key=='matrix':
            for i,row in enumerate(t.rows):bound(t,i,dict({'label':f'/row_labels/{i}'},**{k:f'/values/{i}/{k[1:]}' for k in row if k.startswith('c') and k[1:].isdigit()}))
        elif n==34:
            if t.key!='segments':direct(t,'/'+t.key)
            else:
                paths=[{'label':f'/groups/{gi}/segments/{si}/label','group':f'/groups/{gi}/name','raw_value':f'/groups/{gi}/segments/{si}/value'} for gi,g in enumerate(d['groups']) for si,s in enumerate(g['segments'])]
                for i,m in enumerate(paths):bound(t,i,m)
        elif n==37:direct(t,'/'+t.key)
        elif n==38:
            pi=int(t.key.split('_')[-1]);series=[s['name'] for v in views if v['table']==t.key for s in v['series']]
            for i,c in enumerate(d['panels'][pi]['columns']):
                m={k:f'/panels/{pi}/columns/{i}/{k}' for k in ('label','total','growth')}
                for j,lab in enumerate(series):
                    si=next((k for k,s in enumerate(c['segments']) if s['label']==lab),None)
                    if si is not None:m['raw_s'+str(j)]=f'/panels/{pi}/columns/{i}/segments/{si}/value'
                bound(t,i,m)
        elif n==39:
            pi=int(t.key.split('_')[-1])
            for j,row in enumerate(t.rows):bound(t,j,{'label':f'/panels/{pi}/categories/{j}','bar':f'/panels/{pi}/bars/{j}','bubble':f'/panels/{pi}/bubbles/{j}','change':f'/panels/{pi}/changes/{j}'})
        elif n==40:
            for i,row in enumerate(t.rows):bound(t,i,dict({'label':f'/rows/{i}/label','group':f'/rows/{i}/group'},**{k:f'/rows/{i}/values/{s["name"].replace("~","~0").replace("/","~1")}' for k,s in zip(keys,d['series'])}))
    if not tables or not views or not any(t.rows for t in tables): raise ValueError(spec['id']+': no renderable data rows; supply at least one populated section')
    for t in tables:
        if not t.columns: t.columns=[Column('label','label')]
    for index,v in enumerate(views):
        if str(index) in st.get('view_titles',{}):v['title']=st['view_titles'][str(index)]
        unit=v.get('options',{}).get('unit')
        if unit:
            target=next(t for t in tables if t.key==v['table'])
            values={s.get('value') for s in v.get('series',[])}
            for col in target.columns:
                if col.key in values and col.key not in {'x','y','offset'}:col.unit=unit
    return PreparedChart(spec['id'],d,st,spec,tables,views,warnings)
