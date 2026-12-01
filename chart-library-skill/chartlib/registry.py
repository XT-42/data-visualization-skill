"""Specifications are the sole new registry."""
import json
from pathlib import Path

def list_specs():
    return [json.loads(p.read_text(encoding='utf8')) for p in sorted((Path(__file__).parent/'specs').glob('*.json'))]

def load_spec(chart_id):
    for spec in list_specs():
        if chart_id in (spec['id'], spec['id'].split('_')[0], *spec.get('aliases', [])):
            return spec
    raise KeyError('Unknown chart: '+str(chart_id))

def list_charts():
    return [s['id'] for s in list_specs()]
