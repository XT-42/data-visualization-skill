"""Legacy Figure API derived from the v2 JSON specification registry."""
import importlib
from chartlib.registry import list_specs

CHARTS = {}
ALIASES = {}
for _spec in list_specs():
    _id = _spec['id']
    _module = importlib.import_module('.' + _spec.get('module', _id), __name__)
    CHARTS[_id] = _module
    globals()[_id] = _module
    for _alias in _spec.get('aliases', [_id.split('_')[0]]):
        if _alias in ALIASES and ALIASES[_alias] != _id:
            raise ValueError('Duplicate chart alias: ' + _alias)
        ALIASES[_alias] = _id


def list_charts():
    return list(CHARTS)


def get_module(chart_id):
    cid = ALIASES.get(chart_id, chart_id)
    if cid not in CHARTS:
        raise KeyError(f'unknown chart {chart_id!r}. Available: {list(CHARTS)}')
    return CHARTS[cid]


def render_chart(chart_id, data, **kwargs):
    return get_module(chart_id).render(data, **kwargs)
