"""Behavior contracts for the forty-chart shared core."""
import json
from pathlib import Path
import pytest
from chartlib.prepare import prepare
from chartlib.registry import list_specs, load_spec
from chartlib.transforms import evaluate, excel_formula, normalize_percent, cumulative_bounds, bubble_area, diameter_areas

ROOT=Path(__file__).resolve().parents[1]
def sample(number):
    p=ROOT/'examples'/f'c{number:02}.json'
    if not p.exists():p=ROOT.parent/'v2-feature'/'chart-library-skill'/'examples'/p.name
    return json.loads(p.read_text(encoding='utf8'))

@pytest.mark.parametrize('number',range(1,41))
def test_every_chart_has_valid_shared_facts_and_real_views(number):
    chart=prepare(f'c{number:02}',sample(number))
    assert chart.chart_id==load_spec(f'c{number:02}')['id']
    assert chart.tables and chart.views
    tables={t.key:t for t in chart.tables}
    for view in chart.views:
        table=tables[view['table']]; keys={c.key for c in table.columns}
        assert view['category'] in keys
        for series in view['series']:
            for key in ('value','x','size','base'):
                if key in series:assert series[key] in keys
    for table in chart.tables:
        assert len(table.source_paths)==len(table.rows)
        assert all(row['row_id'] for row in table.rows)
        for i,row in enumerate(table.rows):
            recipes=dict(table.formulas);recipes.update(table.cell_formulas.get(i,{}))
            for key,recipe in recipes.items():
                expected=row.get(key);got=evaluate(recipe,table.rows,i)
                assert got==pytest.approx(expected) if isinstance(expected,(int,float)) else got==expected
            for key,pointer in table.source_paths[i].items():
                assert key in row and key not in table.formulas
                value=chart.data
                for part in pointer.split('/')[1:]:
                    part=part.replace('~1','/').replace('~0','~')
                    value=value[int(part)] if isinstance(value,list) else value[part]
                assert value==row[key]

def test_registry_has_forty_unique_long_ids_and_aliases():
    specs=list_specs();assert len(specs)==40
    assert len({s['id'] for s in specs})==40
    for spec in specs:assert load_spec(spec['id'].split('_')[0])==spec

def test_waterfall_negative_cumulative_geometry_and_editable_total():
    chart=prepare('c05',{'items':[{'label':'A','value':-5},{'label':'B','value':-5}]})
    t=chart.tables[0]
    assert [r['offset'] for r in t.rows]==[-5,-10,-10]
    assert t.rows[-1]['raw_value']==-10
    t.rows[0]['raw_value']=-8
    assert evaluate(t.cell_formulas[2]['raw_value'],t.rows,2)==-13
    assert evaluate(t.formulas['start'],t.rows,2)==0
    columns={c.key:chr(65+i) for i,c in enumerate(t.columns)}
    formula=excel_formula(t.cell_formulas[2]['raw_value'],4,columns,2,10001,'数据')
    assert 'SUMIF' in formula and '"<>TRUE"' in formula
    assert "$B4" not in formula  # total is excluded from its own source ranges

def test_numeric_transforms_keep_their_units():
    assert normalize_percent([1,3,None,-1])==[25,75,0,0]
    assert cumulative_bounds([3,None,-5])==([0,3,3],[3,3,-2])
    assert bubble_area(1)==618
    assert bubble_area(0)==120
    assert bubble_area(1e-9)==90
    assert diameter_areas([1,2,None],min_diameter=0,max_diameter=20)==[100,400,None]

def test_donut_missing_is_not_zero_and_raw_edit_recalculates():
    c=prepare('c14',{'gauges':[{'label':'Missing','value':None}]});t=c.tables[0]
    assert t.rows[0]['raw_value'] is None and t.rows[0]['value'] is None
    t.rows[0]['raw_value']=70
    t.rows[0]['value']=evaluate(t.cell_formulas[0]['value'],t.rows,0)
    assert evaluate(t.cell_formulas[1]['value'],t.rows,1)==30

@pytest.mark.parametrize('data',[{'items':[]},{'items':[{'label':'A','value':float('inf')}]},{'items':[{'label':'A','value':True}]}])
def test_empty_infinite_and_boolean_metrics_are_rejected(data):
    with pytest.raises(ValueError):prepare('c13',data)

def test_nested_dimension_error_has_context():
    with pytest.raises(ValueError,match='expected 2 values'):
        prepare('c03',{'panels':[{'segments':[{'label':'A','values':[10]}]}]})

def test_unknown_flow_reference_is_readable():
    with pytest.raises(ValueError,match='unknown node'):
        prepare('c23',{'nodes':[{'label':'A','x':1,'y':2}],'flows':[{'from':'A','to':'missing'}]})

def test_csv_and_xlsx_column_mapping(tmp_path):
    p=tmp_path/'data.csv';p.write_text('部门,金额\n甲,2.5\n乙,\n',encoding='utf8')
    mapping={'root':'items','fields':{'label':'部门','value':'金额'}}
    c=prepare('c13',p,mapping=mapping)
    assert [r['value'] for r in c.tables[0].rows]==[2.5,None]
    from openpyxl import Workbook
    wb=Workbook();ws=wb.active;ws.title='输入';ws.append(['部门','金额']);ws.append(['甲',8]);xp=tmp_path/'data.xlsx';wb.save(xp)
    c=prepare('c13',xp,mapping=dict(mapping,sheet='输入'))
    assert c.tables[0].rows[0]['value']==8

def test_dataframe_mapping_if_installed():
    pd=pytest.importorskip('pandas')
    df=pd.DataFrame({'Name':['A','B'],'Amount':[3,float('nan')]})
    c=prepare('c13',df,mapping={'root':'items','fields':{'label':'Name','value':'Amount'}})
    assert [r['value'] for r in c.tables[0].rows]==[3,None]

def test_formula_cache_missing_is_not_silently_zero(tmp_path):
    from openpyxl import Workbook
    wb=Workbook();ws=wb.active;ws.append(['label','value']);ws.append(['A','=1+2']);p=tmp_path/'f.xlsx';wb.save(p)
    with pytest.raises(ValueError,match='formula has no saved cache'):
        prepare('c13',p,mapping={'root':'items','fields':{'label':'label','value':'value'}})
