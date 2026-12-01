"""Small shared numeric operators and their spreadsheet expressions."""
import math

def numeric(v):
    if v is None or v == '': return None
    if isinstance(v, bool): raise ValueError('Boolean is not a numeric metric')
    try: x=float(v)
    except (TypeError, ValueError): return None
    if not math.isfinite(x): raise ValueError('Metrics must be finite')
    return x

def normalize_percent(values):
    vals=[max(numeric(v) or 0, 0) for v in values]
    total=sum(vals)
    return [v/total*100 if total else 0.0 for v in vals]

def cumulative_bounds(values):
    starts=[]; ends=[]; cum=0.0
    for value in values:
        starts.append(cum); cum += numeric(value) or 0; ends.append(cum)
    return starts, ends

def bubble_area(value):
    v=numeric(value)
    return max(357*math.log10(v)+618,90) if v is not None and v>0 else 120.0

def diameter_areas(values, min_diameter=3, max_diameter=60):
    nums=[numeric(v) for v in values]
    vmax=max([v for v in nums if v is not None]+[0]) or 1
    return [None if v is None else max(v/vmax*max_diameter,min_diameter)**2 for v in nums]

def evaluate(recipe, rows, index):
    op=recipe['op']; col=recipe.get('column'); raw=rows[index].get(col); v=numeric(raw)
    vals=[numeric(r.get(col)) or 0 for r in rows] if col else []
    if op=='identity': return raw
    if op=='negative_abs': return None if v is None else -abs(v)
    if op=='choose_sign':
        return None if v is None else (numeric(rows[index].get(recipe['value'])) if (v >= 0) == recipe.get('nonnegative', True) else 0.0)
    if op=='sum': return sum(value for j,(value,r) in enumerate(zip(vals,rows)) if not (recipe.get('exclude_total') and r.get('is_total')) and not (recipe.get('exclude_self') and j==index))
    if op=='cumsum':
        if recipe.get('total_last') and rows[index].get('is_total'): return 0 if recipe.get('exclude_current') else v
        end=index if recipe.get('exclude_current') else index+1
        return sum(value for value,r in zip(vals[:end],rows[:end]) if not (recipe.get('total_last') and r.get('is_total')))
    if op=='difference':
        a=numeric(rows[recipe.get('left_index',index)].get(recipe['left'])) if isinstance(recipe['left'],str) else numeric(recipe['left']); b=numeric(rows[recipe.get('right_index',index)].get(recipe['right'])) if isinstance(recipe['right'],str) else numeric(recipe['right'])
        return None if a is None or b is None else a-b
    if op=='clamp':
        lo=numeric(rows[index].get(recipe['min_column'])) if recipe.get('min_column') else recipe.get('min',-math.inf)
        hi=numeric(rows[index].get(recipe['max_column'])) if recipe.get('max_column') else recipe.get('max',math.inf)
        value=recipe.get('missing') if v is None else v
        return None if value is None else min(max(value,lo if lo is not None else -math.inf),hi if hi is not None else math.inf)
    if op=='square':
        if v is None:return None
        if recipe.get('scale_by_max'):
            vmax=max(vals+[0]) or 1
            return max(v/vmax*recipe.get('max_diameter',60),recipe.get('min_diameter',3))**2
        return v*v
    if op=='log_area': return bubble_area(raw)
    if op=='normalize':
        cols=recipe.get('columns')
        total=sum(max(numeric(rows[index].get(c)) or 0,0) for c in cols) if cols else sum(max(x,0) for x in vals)
        return max(v or 0,0)/total*recipe.get('scale',100) if total else 0.0
    raise ValueError('Unsupported expression '+str(op))

def excel_formula(recipe, row, columns, first_row, last_row, sheet):
    def letter(key):
        value=columns[key]
        if isinstance(value,str): return value
        n=value; s=''
        while n: n,r=divmod(n-1,26); s=chr(65+r)+s
        return s
    def cell(key,r=row): return f"'{sheet.replace(chr(39),chr(39)*2)}'!${letter(key)}{r}"
    col=recipe.get('column'); c=cell(col) if col else ''
    def rng(key,a=first_row,b=last_row): return f"{cell(key,a)}:${letter(key)}{b}"
    op=recipe['op']
    if op=='identity': expr=f'IF({c}="","",{c})'
    elif op=='negative_abs': expr=f'IF({c}="","",-ABS({c}))'
    elif op=='choose_sign':
        condition=f'{c}>=0' if recipe.get('nonnegative',True) else f'{c}<0'
        expr=f'IF({c}="","",IF({condition},{cell(recipe["value"])},0))'
    elif op=='sum':
        intervals=[(first_row,last_row)] if not recipe.get('exclude_self') else [(first_row,row-1),(row+1,last_row)]
        terms=[]
        for a,b in intervals:
            if a>b:continue
            terms.append(f'SUMIF({rng("is_total",a,b)},"<>TRUE",{rng(col,a,b)})' if recipe.get('exclude_total') else f'SUM({rng(col,a,b)})')
        expr='+'.join(terms) or '0'
    elif op=='cumsum':
        end=row-1 if recipe.get('exclude_current') else row
        normal='0' if end<first_row else f'SUMIF({rng("is_total",first_row,end)},"<>TRUE",{rng(col,first_row,end)})' if recipe.get('total_last') and 'is_total' in columns else f'SUM({rng(col,first_row,end)})'
        expr=f'IF({cell("is_total")},'+('0' if recipe.get('exclude_current') else c)+','+normal+')' if recipe.get('total_last') and 'is_total' in columns else normal
    elif op=='difference':
        a=cell(recipe['left'],first_row+recipe['left_index'] if 'left_index' in recipe else row) if isinstance(recipe['left'],str) else str(recipe['left']); b=cell(recipe['right'],first_row+recipe['right_index'] if 'right_index' in recipe else row) if isinstance(recipe['right'],str) else str(recipe['right']); expr=f'IF(OR({a}="",{b}=""),"",{a}-{b})'
    elif op=='clamp':
        expr=c
        if 'min' in recipe: expr=f'MAX({expr},{recipe["min"]})'
        if 'max' in recipe: expr=f'MIN({expr},{recipe["max"]})'
        if 'min_column' in recipe: expr=f'MAX({expr},{cell(recipe["min_column"])})'
        if 'max_column' in recipe: expr=f'MIN({expr},{cell(recipe["max_column"])})'
        blank=str(recipe['missing']) if 'missing' in recipe else '""'
        expr=f'IF({c}="",{blank},{expr})'
    elif op=='square':
        expr=f'MAX({c}/IF(MAX({rng(col)})=0,1,MAX({rng(col)}))*{recipe.get("max_diameter",60)},{recipe.get("min_diameter",3)})^2' if recipe.get('scale_by_max') else f'{c}^2'
        expr=f'IF({c}="","",{expr})'
    elif op=='log_area': expr=f'IF(OR({c}="",{c}<=0),120,MAX(357*LOG10({c})+618,90))'
    elif op=='normalize':
        cols=recipe.get('columns')
        denom='+'.join(f'MAX({cell(k)},0)' for k in cols) if cols else f'SUMIF({rng(col)},">0",{rng(col)})'
        expr=f'IF(({denom})=0,0,MAX({c},0)/({denom})*{recipe.get("scale",100)})'
    else: raise ValueError('Unsupported expression '+str(op))
    return '='+expr
