"""Command line frontend to the same public render API."""
import argparse
import json
from pathlib import Path
from .api import render, refresh_workbook


def main(argv=None):
    parser = argparse.ArgumentParser(prog='python -m chartlib')
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('render', help='Render a chart; output format comes from --out')
    p.add_argument('--chart', required=True)
    p.add_argument('--data', required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--mapping', help='JSON file describing worksheet/field mappings')
    p.add_argument('--style', help='JSON style file')
    p.add_argument('--offline', action='store_true', default=True)
    p.add_argument('--cdn', action='store_true', help='Compatibility option; v2 output remains self-contained')
    p.add_argument('--capacity', type=int, default=10000)
    p = sub.add_parser('refresh', help='Read edited generated workbook and regenerate to a new path')
    p.add_argument('--data', required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--capacity', type=int, default=10000)
    args = parser.parse_args(argv)
    try:
        if args.command == 'refresh':
            result = refresh_workbook(args.data, args.out, capacity=args.capacity)
        else:
            def read_config(path):
                return json.loads(Path(path).read_text(encoding='utf-8')) if path else None
            result = render(args.chart, args.data, path=args.out,
                            mapping=read_config(args.mapping), style=read_config(args.style),
                            offline=not args.cdn, capacity=args.capacity)
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    except (ValueError, TypeError, KeyError, ImportError, OSError) as exc:
        parser.exit(2, f'chartlib: {exc}\n')


if __name__ == '__main__':
    main()
