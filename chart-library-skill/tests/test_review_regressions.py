"""User-visible regressions reproduced by the independent release review."""
import json
from pathlib import Path
from openpyxl import load_workbook
from chartlib import render, refresh_workbook
from chartlib.prepare import prepare
from chartlib.transforms import evaluate

ROOT=Path(__file__).resolve().parents[1]


def titles(book):
    return [book['参数'][chart.title.tx.strRef.f.split('!',1)[1].replace('$','')].value
            for chart in book['图表']._charts]


def test_refresh_preserves_each_view_title_and_only_changes_edited_title(tmp_path):
    data=json.loads((ROOT/'examples/c26.json').read_text(encoding='utf8'))
    source=tmp_path/'source.xlsx';same=tmp_path/'same.xlsx';changed=tmp_path/'changed.xlsx'
    render('c26',data,path=source,capacity=20)
    book=load_workbook(source);expected=titles(book);book.close()
    assert len(set(expected))>1
    refresh_workbook(source,same,capacity=20)
    book=load_workbook(same);assert titles(book)==expected
    address=book['图表']._charts[1].title.tx.strRef.f.split('!',1)[1].replace('$','')
    book['参数'][address]='Only the second region';book.save(same);book.close()
    refresh_workbook(same,changed,capacity=20)
    book=load_workbook(changed)
    expected[1]='Only the second region'
    assert titles(book)==expected
    book.close()


def test_negative_left_value_uses_the_same_direction_in_python_and_excel(tmp_path):
    data={'rows':[{'label':'A','left':-5,'right':8}]}
    c=prepare('c29',data);table=c.tables[0]
    assert table.rows[0]['left']==-5
    assert evaluate(table.formulas['left'],table.rows,0)==-5
    path=tmp_path/'negative.xlsx';render('c29',data,path=path,capacity=20)
    book=load_workbook(path)
    assert any('-ABS(' in str(cell.value) for row in book['数据'] for cell in row)
    book.close()


def test_optional_cagr_does_not_remove_growth_records():
    data=json.loads((ROOT/'examples/c26.json').read_text(encoding='utf8'))
    for region in data['regions']:region.pop('cagr',None)
    c=prepare('c26',data)
    rates=[t for t in c.tables if t.key.startswith('rates_')]
    assert len(rates)==len(data['regions'])
    for region,table in zip(data['regions'],rates):
        assert [row['growth'] for row in table.rows]==region['growth']
        assert [row['period'] for row in table.rows]==data['periods']
        assert all(row['non_cagr'] is None and row['txn_cagr'] is None for row in table.rows)
