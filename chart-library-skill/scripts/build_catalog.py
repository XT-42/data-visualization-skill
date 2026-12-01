"""Generate the catalog from checked-in specs and recorded format validation.

Run from the skill root: python scripts/build_catalog.py
"""
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from chartlib.registry import list_specs


def cell(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')


def fields(schema, path='$', required=True):
    kind = schema.get('type', 'anyOf' if 'anyOf' in schema else 'any')
    if isinstance(kind, list):
        kind = ' / '.join(kind)
    sample = schema.get('examples', [])
    yield path, kind, '是' if required else '否', json.dumps(sample[0], ensure_ascii=False)[:110] if sample else '见样例 JSON'
    for key, prop in schema.get('properties', {}).items():
        yield from fields(prop, path+'.'+key, key in schema.get('required', []))
    if 'items' in schema:
        yield from fields(schema['items'], path+'[]', True)


def main():
    evidence = ROOT/'validation'/'consistency_matrix.csv'
    outcomes = {(r['chart_id'], r['format']): r for r in csv.DictReader(evidence.open(encoding='utf-8-sig'))} if evidence.exists() else {}
    specs = list_specs()
    lines = ['# 图表目录 · v2.0.0', '',
             '本目录由 `python scripts/build_catalog.py` 从 spec 与验证记录生成。40 张图保留独立 Python 入口；统一文件入口默认输出 Excel。', '',
             '`native` 表示原生图表；`approximated/chart` 表示原生图表加辅助列或简化布局；`approximated/worksheet` 表示可编辑单元格信息图。当前无必须以图片交付的 Excel 图。HTML 的信息图采用可搜索表格；其余使用内嵌 Plotly。', '',
             '支持等级表示实现方式，不表示与原图像素相同。Excel 客户端、WPS、浏览器及边界验证范围见 [验证报告](validation/REPORT.md)。所有字段的原始说明及单位见各节的旧接口说明。', '',
             '| 图表 | Excel 等级 / 实现 | PNG | SVG | HTML |', '|---|---|---|---|---|']
    for spec in specs:
        cid = spec['id']; caps = spec['capabilities']
        lines.append(f'| [{cid}](#{cid}) | {caps["xlsx"]["level"]}/{caps["xlsx"]["kind"]} | native | native · 可编辑文字 | {caps["html"]["level"]} |')
    for spec in specs:
        cid = spec['id']; short = cid.split('_')[0]
        notes = list(dict.fromkeys(outcomes.get((cid, 'xlsx'), {}).get('notes', '').split('; ') + outcomes.get((cid, 'html'), {}).get('notes', '').split('; ')))
        notes = [n for n in notes if n and 'verification pending' not in n]
        lines.extend(['', f'## {cid}', '', spec['description'], '',
                      f'![{cid} 示例](examples/output/{cid}.png)', '',
                      f'数据：[完整示例]({spec["example"]}) · [JSON spec](chartlib/specs/{cid}.json) · [独立实现](charts/{cid}.py)', '',
                      f'Excel：**{spec["capabilities"]["xlsx"]["level"]}/{spec["capabilities"]["xlsx"]["kind"]}**。HTML：**{spec["capabilities"]["html"]["level"]}**。PNG/SVG 沿用该图的 Matplotlib 布局。', '',
                      '```python', 'from chartlib import render', f'render("{short}", "{spec["example"]}", path="out/{short}.xlsx")', '```', '',
                      '数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：', '',
                      '| 路径 | 类型 | 必填 | 示例 |', '|---|---|---|---|'])
        for row in fields(spec['data_schema']):
            lines.append('| '+' | '.join(cell(x) for x in row)+' |')
        lines.extend(['', '参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：', '',
                      '| 参数 | 默认值 | 说明 |', '|---|---|---|'])
        for key, value in spec['parameters'].items():
            lines.append(f'| `{key}` | `{cell(json.dumps(value["default"], ensure_ascii=False))}` | {cell(value["description"])} |')
        lines.extend(['', '通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。', '',
                      '<details><summary>原接口、字段含义与原图布局说明</summary>', '', '```text', spec['legacy_docstring'], '```', '', '</details>', '', '已知差异：', ''])
        lines += ['- '+n for n in notes] or ['- 无额外图表专属差异；仍适用渲染器的字体和布局限制。']
    (ROOT/'catalog.md').write_text('\n'.join(lines)+'\n', encoding='utf8')
    print(f'Generated catalog for {len(specs)} charts')


if __name__ == '__main__':
    main()
