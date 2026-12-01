"""Public file API. Renderers operate on the same prepared facts."""
from dataclasses import dataclass, field
import json
import os
from pathlib import Path
import tempfile


@dataclass
class ChartRequest:
    chart_id: str
    data: object
    style: dict = field(default_factory=dict)
    mapping: dict | None = None


@dataclass
class RenderResult:
    paths: list[Path]
    charts: list[dict]
    warnings: list[str] = field(default_factory=list)

    @property
    def path(self):
        return self.paths[0]

    def to_dict(self):
        return {'paths': [str(p) for p in self.paths],
                'charts': self.charts, 'warnings': self.warnings}


def _prepare(request):
    from .prepare import prepare
    return prepare(request.chart_id, request.data, style=request.style,
                   mapping=request.mapping)


def _destination(path, output):
    path = Path(path)
    if path.suffix.lower() != '.' + output:
        raise ValueError(f'output={output!r} requires a .{output} destination')
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def _write(destination, writer, fallback):
    if fallback not in {'warn', 'error'}:
        raise ValueError("fallback must be 'warn' or 'error'")
    fd, temporary = tempfile.mkstemp(prefix='.chartlib-', suffix=destination.suffix,
                                     dir=destination.parent)
    os.close(fd)
    try:
        outcomes = writer(Path(temporary))
        if isinstance(outcomes, dict):
            outcomes = [outcomes]
        if fallback == 'error' and any(x['level'] != 'native' for x in outcomes):
            raise ValueError('This output requires approximation; use fallback="warn" to accept the documented differences')
        for outcome in outcomes:
            if 'path' in outcome.get('details', {}):
                outcome['details']['path'] = str(destination)
        os.replace(temporary, destination)
        return outcomes
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def _protect_source(data, path):
    if isinstance(data, (str, Path)):
        try:
            is_same = Path(data).resolve() == path.resolve()
        except (OSError, ValueError):
            is_same = False
        if is_same:
            raise ValueError('Destination must differ from the source data file')


def render(chart_id, data, output=None, style=None, path=None, mapping=None,
           *, fallback='warn', offline=True, capacity=10000):
    """Export one chart; omitted format defaults to XLSX or the path suffix.

    ``fallback='error'`` rejects approximated exports before replacing any file.
    ``charts.render_chart`` remains the Figure-returning interface.
    """
    output = (output or (Path(path).suffix.lstrip('.') if path else 'xlsx')).lower()
    if output not in {'xlsx', 'png', 'svg', 'html'}:
        raise ValueError('output must be xlsx, png, svg or html')
    path = _destination(path or f'{chart_id}.{output}', output)
    _protect_source(data, path)
    chart = _prepare(ChartRequest(chart_id, data, style or {}, mapping))
    if output == 'xlsx':
        from .renderers.excel_renderer import render_workbook as backend
        writer = lambda p: backend([chart], p, capacity=capacity)
    elif output == 'html':
        from .renderers.html_renderer import render_html
        writer = lambda p: render_html(chart, p, offline=offline)
    else:
        from .renderers.mpl_renderer import render_file
        writer = lambda p: render_file(chart, p, output)
    outcomes = _write(path, writer, fallback)
    warnings = list(chart.warnings)
    for item in outcomes:
        warnings.extend(item.get('warnings', []))
    return RenderResult([path], outcomes, list(dict.fromkeys(warnings)))


def render_workbook(charts, path, *, capacity=10000, fallback='warn'):
    from .renderers.excel_renderer import render_workbook as backend
    requests = [x if isinstance(x, ChartRequest) else ChartRequest(**x) for x in charts]
    if not requests:
        raise ValueError('A workbook requires at least one chart')
    path = _destination(path, 'xlsx')
    for request in requests:
        _protect_source(request.data, path)
    prepared = [_prepare(x) for x in requests]
    outcomes = _write(path, lambda p: backend(prepared, p, capacity=capacity), fallback)
    warnings = [w for c in prepared for w in c.warnings]
    warnings += [w for x in outcomes for w in x.get('warnings', [])]
    return RenderResult([path], outcomes, list(dict.fromkeys(warnings)))


def refresh_workbook(source, path, *, capacity=10000):
    """Regenerate from edited raw tables/parameters without overwriting source.

    The Excel renderer owns the workbook's importable metadata contract.
    """
    from .renderers.excel_renderer import read_requests
    _protect_source(source, Path(path))
    return render_workbook(read_requests(source), path, capacity=capacity)
