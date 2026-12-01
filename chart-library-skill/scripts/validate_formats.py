"""Rerunnable export matrix. Records differences instead of silently skipping."""
import argparse
import csv
import json
from pathlib import Path
import sys
import traceback
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from chartlib import render
from chartlib.registry import list_specs


def validate(path, fmt):
    if fmt == 'xlsx':
        from openpyxl import load_workbook
        wb = load_workbook(path)
        assert all(x in wb.sheetnames for x in ['数据', '图表', '说明', '参数'])
        for ws in wb:
            for chart in ws._charts:
                assert chart.series, 'A native chart must have data series'
                for series in chart.series:
                    ref = series.val or series.yVal
                    assert '!' in ref.numRef.f, 'Excel requires a qualified named reference'
        wb.close()
    elif fmt == 'svg':
        assert any(x.tag.endswith('}text') for x in ET.parse(path).iter())
    elif fmt == 'png':
        from PIL import Image
        with Image.open(path) as im:
            assert im.width > 0 and im.height > 0
            assert im.width * im.height < 40_000_000
            im.verify()
    else:
        import re
        text = path.read_text(encoding='utf8')
        assert not re.search(r'<script\b[^>]*\bsrc\s*=', text, re.I)
        assert 'data-plot=' in text or '<table' in text
        assert not re.search(r'<img\b', text, re.I), 'Static images do not satisfy interactive output'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', required=True)
    parser.add_argument('--charts', nargs='*')
    args = parser.parse_args()
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    results = []
    for spec in list_specs():
        cid = spec['id']
        if args.charts and cid.split('_')[0] not in args.charts:
            continue
        data = json.loads((ROOT / spec['example']).read_text(encoding='utf8'))
        for fmt in ['xlsx', 'png', 'svg', 'html']:
            path = out / (cid + '.' + fmt)
            try:
                result = render(cid, data, output=fmt, path=path,
                                style={'dpi': 60}, capacity=128)
                validate(path, fmt)
                status = 'PASS'
                level = result.charts[0]['level']
                notes = '; '.join(result.warnings)
            except Exception as exc:
                status = 'FAIL'; level = ''
                notes = f'{type(exc).__name__}: {exc}'
                traceback.print_exc()
            results.append({'chart_id': cid, 'case': 'original', 'format': fmt,
                            'status': status, 'level': level, 'notes': notes})
            print(cid, fmt, status, flush=True)
        with (out / 'consistency_matrix.csv').open('w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader(); writer.writerows(results)
    failures = [r for r in results if r['status'] == 'FAIL']
    print(json.dumps({'cases': len(results), 'failures': failures}, ensure_ascii=False))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
