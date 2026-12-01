"""Input boundaries: explicit field mapping, no guessing display strings."""
import copy
import csv
import json
import math
from pathlib import Path


def _records(source, sheet=None):
    if hasattr(source, 'to_dict') and hasattr(source, 'columns'):
        return source.to_dict(orient='records')
    path = Path(source)
    if path.suffix.lower() == '.csv':
        with path.open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream)
            if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
                raise ValueError('CSV requires unique nonempty column headers')
            return list(reader)
    if path.suffix.lower() != '.xlsx':
        raise ValueError('Table inputs must be DataFrame, .csv or .xlsx')
    from openpyxl import load_workbook
    formulas = load_workbook(path, read_only=True, data_only=False)
    cached = load_workbook(path, read_only=True, data_only=True)
    try:
        name = sheet or formulas.sheetnames[0]
        if name not in formulas.sheetnames:
            raise ValueError(f'Unknown worksheet {name!r}')
        raw_rows = formulas[name].iter_rows()
        value_rows = cached[name].iter_rows()
        first = next(raw_rows, ())
        next(value_rows, ())
        headers = [str(c.value) if c.value is not None else '' for c in first]
        while headers and not headers[-1]:
            headers.pop()
        if not headers or not all(headers) or len(set(headers)) != len(headers):
            raise ValueError(f'{name}: headers must be nonblank and unique')
        result = []
        for raw, values in zip(raw_rows, value_rows):
            record = {}
            for i, key in enumerate(headers):
                cell = raw[i]
                if cell.data_type == 'f':
                    value = values[i].value
                    if value is None:
                        raise ValueError(f'{name}!{cell.coordinate}: formula has no saved cache; recalculate and save in Excel/WPS first')
                else:
                    value = cell.value
                record[key] = value
            if any(v is not None for v in record.values()):
                result.append(record)
        return result
    finally:
        formulas.close()
        cached.close()


def _field(record, column):
    if column not in record:
        raise ValueError(f'Mapped source column {column!r} does not exist')
    return record[column]


def _map_rows(rows, fields):
    return [{key: _field(row, column) for key, column in fields.items()} for row in rows]


def _group(rows, recipe):
    """Recursive long-table grouping, e.g. panels → segments → value records."""
    groups = {}
    group_by = recipe.get('group_by', {})
    if not group_by:
        return _map_rows(rows, recipe.get('fields', {}))
    for row in rows:
        key = tuple(_field(row, col) for col in group_by.values())
        groups.setdefault(key, []).append(row)
    output = []
    for key, records in groups.items():
        item = dict(zip(group_by, key))
        for field, column in recipe.get('fields', {}).items():
            values = [_field(row, column) for row in records]
            if any(value != values[0] for value in values):
                raise ValueError(f'Group field {field!r} has inconsistent values')
            item[field] = values[0]
        for root, child in recipe.get('children', {}).items():
            item[root] = _group(records, child)
        output.append(item)
    return output


def _map_table(rows, mapping, spec):
    if 'group_by' in mapping:
        if not mapping.get('root'):
            raise ValueError('Grouped input mapping requires root')
        return {mapping['root']: _group(rows, mapping)}
    control = {'sheet', 'root', 'fields', 'constants', 'tables', 'group_by', 'children'}
    nested = {k: v for k, v in mapping.items() if k not in control and isinstance(v, dict)}
    if nested:
        return {root: _map_rows(rows, fields) for root, fields in nested.items()}
    fields = mapping.get('fields') or {k: v for k, v in mapping.items() if k not in control}
    props = (spec or {}).get('data_schema', {}).get('properties', {})
    arrays = [k for k, value in props.items() if value.get('type') == 'array']
    root = mapping.get('root')
    if root is None:
        if len(arrays) != 1:
            raise ValueError('This chart has multiple/nested tables; provide an explicit root or tables mapping')
        root = arrays[0]
    if not fields:
        raise ValueError('Spreadsheet/CSV input requires an explicit column mapping')
    return {root: _map_rows(rows, fields)}


def _coerce(value, schema, path='$'):
    types = schema.get('type', [])
    if isinstance(types, str):
        types = [types]
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return None
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f'{path}: values must be finite')
    if isinstance(value, dict):
        props = schema.get('properties', {})
        additional = schema.get('additionalProperties', {})
        return {k: _coerce(v, props.get(k, additional if isinstance(additional, dict) else {}), f'{path}.{k}') for k, v in value.items()}
    if isinstance(value, list):
        return [_coerce(v, schema.get('items', {}), f'{path}[{i}]') for i, v in enumerate(value)]
    if isinstance(value, str) and ('number' in types or 'integer' in types) and 'string' not in types:
        if value.strip() == '' and 'null' in types:
            return None
        try:
            number = float(value)
        except ValueError:
            return value
        if not math.isfinite(number):
            raise ValueError(f'{path}: values must be finite')
        return int(number) if 'integer' in types and number.is_integer() else number
    if 'string' in types and isinstance(value, (int, float)) and not isinstance(value, bool):
        return str(value)
    return value


def load_input(data, mapping=None, spec=None):
    mapping = copy.deepcopy(mapping or {})
    if isinstance(data, dict):
        value = copy.deepcopy(data)
    elif isinstance(data, (str, Path)) and str(data).lstrip().startswith(('{', '[')):
        value = json.loads(str(data))
    elif isinstance(data, (str, Path)) and Path(data).suffix.lower() == '.json':
        value = json.loads(Path(data).read_text(encoding='utf-8-sig'))
    else:
        if 'tables' in mapping:
            value = {}
            for root, table in mapping['tables'].items():
                records = _records(data, table.get('sheet', mapping.get('sheet')))
                value[root] = _group(records, table) if table.get('group_by') else _map_rows(records, table['fields'])
        else:
            value = _map_table(_records(data, mapping.get('sheet')), mapping, spec)
        value.update(mapping.get('constants', {}))
    if not isinstance(value, dict):
        raise ValueError('Chart data must resolve to an object; wrap records using a mapped chart root')
    return _coerce(value, (spec or {}).get('data_schema', {}))
