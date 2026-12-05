"""Fail publication when schema, generated samples or native-chart claims fail."""
import collections
import json
from pathlib import Path
from zipfile import ZipFile
import jsonschema
from openpyxl import load_workbook
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]

def main():
    catalog=json.loads((ROOT/'chart-catalog.json').read_text(encoding='utf8'))
    schema=json.loads((ROOT/'chart-dna.schema.json').read_text(encoding='utf8'))
    generated=json.loads((ROOT/'assets/sample_report.json').read_text(encoding='utf8'))
    assert not generated['fail'],generated['fail']
    assert len(catalog['charts'])==42 and len(generated['ok'])==42
    levels=collections.Counter()
    for chart in catalog['charts']:
        cid=chart['chart_id'];dna=json.loads((ROOT/'charts'/cid/'chart-dna.json').read_text(encoding='utf8'))
        jsonschema.validate(dna,schema)
        level=chart['render_targets']['xlsx'];levels[level]+=1
        assert dna['render_targets']['xlsx']['support']==level,cid
        folder=ROOT/'assets/samples'/cid
        with Image.open(folder/(cid+'.png')) as im:im.verify()
        page=(folder/(cid+'.html')).read_text(encoding='utf8')
        assert '<svg' in page and '<script src=' not in page,cid
        path=folder/(cid+'.xlsx');wb=load_workbook(path);assert wb.sheetnames;wb.close()
        with ZipFile(path) as z:
            parts=[n for n in z.namelist() if n.startswith('xl/charts/chart') and n.endswith('.xml')]
            if level=='native':assert parts,(cid,'native claim without chart parts')
    print('PASS: 42 DNA schemas and 126 freshly generated files; XLSX levels:',dict(levels))

if __name__=='__main__':main()
