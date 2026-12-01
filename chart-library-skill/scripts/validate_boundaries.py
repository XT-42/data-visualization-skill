"""Full four-format boundary matrix, with explicit rejection/limit outcomes."""
import copy,csv,json,math,pathlib,random,sys,tempfile,traceback
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'tests'),str(ROOT/'scripts')]
from chartlib import render
from chartlib.prepare import prepare
from chartlib.registry import list_specs
from chartlib.transforms import evaluate
from validate_formats import validate
import random_data

def walk(value,schema,mode,key=''):
    if isinstance(value,dict):
        return {k:walk(v,schema.get('properties',{}).get(k,{}),mode,k) for k,v in value.items()}
    if isinstance(value,list):return [walk(v,schema.get('items',{}),mode,key) for v in value]
    types=schema.get('type',[]);types=[types] if isinstance(types,str) else types
    if mode=='missing' and 'number' in types and 'null' in types:return None
    if mode=='long' and isinstance(value,str) and key in {'label','name','title','metric','workflow','capability','body','note'}:return '超长中文标签'+value+' / long analytical label '*8
    if mode=='extreme' and isinstance(value,(int,float)) and not isinstance(value,bool) and key not in {'x','y','from','x_bounds','y_bounds','value_decimals','columns','rank','highlight','xmax','bubble_threshold','card_columns','position'}:
        if 'enum' in schema:return value
        return schema.get('maximum',1e9)
    return value

def primary(data,n):
    keys={1:'regions',2:'rows',3:'panels',4:'rows',5:'items',6:'points',7:'rows',8:'rows',9:'cards',10:'stages',11:'stats',13:'items',14:'gauges',15:'items',16:'categories',17:'sections',18:'groups',19:'groups',21:'layers',22:'rows',23:'flows',24:'columns',25:'modules',26:'regions',27:'series',28:'rows',29:'rows',30:'items',31:'row_labels',32:'row_labels',33:'items',34:'groups',35:'rows',36:'series',37:'challenges',38:'panels',39:'panels',40:'rows'}
    return keys.get(n)

def resized(data,n,count):
    d=copy.deepcopy(data);key=primary(d,n)
    if n==12:return d
    if n==20:
        for side in ['left','right']:d[side]['steps']=(d[side]['steps']*count)[:count]
        return d
    seq=d.get(key,[])
    if not seq:return d
    d[key]=[copy.deepcopy(seq[i%len(seq)]) for i in range(count)]
    for i,row in enumerate(d[key]):
        if isinstance(row,dict):
            for label in ['label','name','title','capability','workflow']:
                if label in row:row[label]=str(row[label])+f' #{i+1}'
    if n in (31,32):
        matrix='matrix' if n==31 else 'values'
        d[matrix]=[copy.deepcopy(data[matrix][i%len(data[matrix])]) for i in range(count)]
        d['row_labels']=[str(data['row_labels'][i%len(data['row_labels'])])+f' #{i+1}' for i in range(count)]
    return d

def formula_check(chart):
    for t in chart.tables:
        for i,row in enumerate(t.rows):
            recipes=dict(t.formulas);recipes.update(getattr(t,'cell_formulas',{}).get(i,{}))
            for key,recipe in recipes.items():
                actual=row.get(key);expected=evaluate(recipe,t.rows,i)
                if actual is None or expected is None:assert actual is expected,(chart.chart_id,t.key,i,key,actual,expected)
                else:assert math.isclose(actual,expected,rel_tol=1e-9,abs_tol=1e-9),(chart.chart_id,t.key,i,key,actual,expected)

def main():
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--out',required=True);ap.add_argument('--cases',nargs='*');ap.add_argument('--charts',nargs='*');ap.add_argument('--formats',nargs='+',choices=['xlsx','png','svg','html'],default=['xlsx','png','svg','html']);ap.add_argument('--capacity',type=int,default=2048);args=ap.parse_args()
    out=pathlib.Path(args.out);out.mkdir(parents=True,exist_ok=True);results=[]
    for spec in list_specs():
        cid=spec['id'];short=cid.split('_')[0];n=int(short[1:])
        if args.charts and short not in args.charts:continue
        data=json.loads((ROOT/spec['example']).read_text(encoding='utf8'))
        random.seed(43)
        cases={'random':random_data.GENERATORS[short](),'single':resized(data,n,1),'missing':walk(data,spec['data_schema'],'missing'),'large':resized(data,n,128),'extreme':walk(data,spec['data_schema'],'extreme'),'long':walk(data,spec['data_schema'],'long'),'empty':{},'infinite':copy.deepcopy(data)}
        if n==23:cases['long']=copy.deepcopy(data) # node labels are identifiers; exercise long display text through source caption
        if n==23:cases['long']['_source']='超长来源说明'*80
        if n==40:cases['long']['series']=copy.deepcopy(data['series']) # names are mapping identifiers, not display-only labels
        cases['infinite']['_invalid_nonfinite_probe']=float('inf')
        for case,inp in cases.items():
            if args.cases and case not in args.cases:continue
            prep_error=None
            try:formula_check(prepare(cid,inp))
            except Exception as e:prep_error=e
            for fmt in args.formats:
                expected_rejection=case in {'empty','infinite'}
                try:
                    if prep_error:raise prep_error
                    with tempfile.TemporaryDirectory(prefix='case-',dir=out) as temp:
                        path=pathlib.Path(temp)/('chart.'+fmt)
                        res=render(cid,inp,output=fmt,path=path,style={'dpi':40},capacity=args.capacity)
                        validate(path,fmt)
                    if expected_rejection:raise AssertionError('Invalid input was accepted')
                    status='PASS';level=res.charts[0]['level'];notes='; '.join(res.warnings)
                except ValueError as exc:
                    notes=str(exc);level=''
                    if expected_rejection:status='EXPECTED_REJECTION'
                    elif 'megapixel' in notes or 'capacity' in notes or 'dimensions' in notes:status='LIMITED'
                    else:status='FAIL'
                except Exception as exc:
                    status='FAIL';level='';notes=f'{type(exc).__name__}: {exc}';traceback.print_exc()
                results.append(dict(chart_id=cid,case=case,format=fmt,status=status,level=level,notes=notes))
            print(cid,case,[x['status'] for x in results[-len(args.formats):]],flush=True)
            with (out/'boundary_matrix.csv').open('w',encoding='utf-8-sig',newline='') as f:
                w=csv.DictWriter(f,fieldnames=results[0].keys());w.writeheader();w.writerows(results)
    failures=[r for r in results if r['status']=='FAIL'];print(json.dumps({'rows':len(results),'failures':failures},ensure_ascii=False))
    return bool(failures)
if __name__=='__main__':raise SystemExit(main())
