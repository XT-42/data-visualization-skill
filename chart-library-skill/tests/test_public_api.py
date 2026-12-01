import inspect
import json
from pathlib import Path
import subprocess
import sys
import warnings
import pytest
from openpyxl import load_workbook
from chartlib import render, render_workbook, ChartRequest, refresh_workbook
from chartlib.prepare import prepare
from chartlib.renderers.mpl_renderer import render_mpl


def test_default_is_editable_excel_and_multi_chart_inputs_are_independent(tmp_path):
    result = render('c13', {'items':[{'label':'甲','value':8}]}, path=tmp_path/'a.xlsx', capacity=20)
    assert result.path.exists() and result.charts[0]['level']=='native'
    render_workbook([ChartRequest('c13',{'items':[{'label':'A','value':1}]}),
                     ChartRequest('c13',{'items':[{'label':'B','value':2}]})],tmp_path/'multi.xlsx',capacity=20)
    w=load_workbook(tmp_path/'multi.xlsx')
    assert len(w['图表']._charts)==2
    assert w['数据']['B2'].value==1 and w['数据_02']['B2'].value==2
    w.close()


def test_rejected_approximation_does_not_replace_existing_output(tmp_path):
    p=tmp_path/'old.xlsx';p.write_bytes(b'keep me')
    with pytest.raises(ValueError,match='approximation'):
        render('c28',{'rows':[{'name':'A','stat':'10%','why':'Reason','prove':'Proof'}]},path=p,capacity=20,fallback='error')
    assert p.read_bytes()==b'keep me'
    assert not list(tmp_path.glob('.chartlib-*'))


def test_input_file_is_not_overwritten(tmp_path):
    p=tmp_path/'x.xlsx';p.write_bytes(b'original')
    with pytest.raises(ValueError,match='differ'):
        render('c13',p,path=p)
    assert p.read_bytes()==b'original'


def test_mpl_font_stack_survives_context_exit():
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    if 'Microsoft YaHei' not in {f.name for f in font_manager.fontManager.ttflist}:
        pytest.skip('Windows Chinese font validation requires Microsoft YaHei')
    c=prepare('c13',{'items':[{'label':'中文标签','value':4}]})
    fig=render_mpl(c)
    try:
        assert 'Microsoft YaHei' in fig.axes[0].texts[-1].get_fontfamily()
        with warnings.catch_warnings(record=True) as caught:
            fig.canvas.draw()
        assert not [x for x in caught if 'Glyph' in str(x.message)]
    finally:plt.close(fig)


def test_cli_uses_the_same_mapping_api(tmp_path):
    root=Path(__file__).resolve().parents[1]
    source=tmp_path/'data.csv';source.write_text('category,amount\nA,12\n',encoding='utf8')
    mapping=tmp_path/'map.json';mapping.write_text(json.dumps({'items':{'label':'category','value':'amount'}}))
    target=tmp_path/'result.xlsx'
    p=subprocess.run([sys.executable,'-m','chartlib','render','--chart','c13','--data',str(source),
                      '--mapping',str(mapping),'--out',str(target),'--capacity','20'],cwd=root,capture_output=True,text=True)
    assert p.returncode==0,p.stderr
    assert target.exists()


def test_large_donut_grid_has_explicit_editable_alternative():
    data={'row_labels':[f'R{i}' for i in range(11)],'col_labels':[f'C{i}' for i in range(10)],
          'values':[[50]*10 for _ in range(11)]}
    c=prepare('c32',data)
    assert len(c.views)==1 and c.views[0]['kind']=='table'
    assert any('100' in w for w in c.warnings)
    assert len(c.tables[0].rows)==11
    assert c.tables[0].source_paths[0]['c0']=='/values/0/0'


def test_refresh_does_not_overwrite_its_source(tmp_path):
    p=tmp_path/'source.xlsx';p.write_bytes(b'keep source')
    with pytest.raises(ValueError,match='differ'):
        refresh_workbook(p,p)
    assert p.read_bytes()==b'keep source'


def test_flow_display_coordinates_are_required_but_metrics_can_be_missing():
    c=prepare('c23',{'nodes':[{'label':'A','x':1,'y':2,'cagr':None,'inflow':None}],
                     'sources':[{'label':'Origin','x':3,'y':4}]})
    assert c.tables[0].rows[0]['cagr'] is None
    with pytest.raises(ValueError,match='sources'):
        prepare('c23',{'nodes':[{'label':'A','x':1,'y':2}],
                       'sources':[{'label':'Origin','x':None,'y':4}]})
