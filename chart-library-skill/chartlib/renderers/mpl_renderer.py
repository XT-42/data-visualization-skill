"""Preserve the existing Matplotlib layouts and localize rendering state."""
import inspect
import matplotlib
import matplotlib.pyplot as plt


def render_mpl(chart):
    from charts import get_module
    module = get_module(chart.chart_id)
    accepted = inspect.signature(module.render).parameters
    kwargs = {k: v for k, v in chart.style.items()
              if k in accepted and k not in {'data', 'theme', 'theme_overrides'}}
    with matplotlib.rc_context({'svg.fonttype': 'none'}):
        fig = module.render(chart.data, theme=chart.style, **kwargs)
        from matplotlib.text import Text
        from matplotlib import font_manager
        requested = chart.style['font_family']
        requested = [requested] if isinstance(requested, str) else requested
        available = {f.name for f in font_manager.fontManager.ttflist}
        families = [name for name in requested if name in available] or ['DejaVu Sans']
        for text in fig.findobj(match=Text):
            text.set_fontfamily(families)
        return fig


def render_file(chart, path, output):
    fig = None
    try:
        with matplotlib.rc_context({'svg.fonttype': 'none'}):
            from charts._common import apply_rc
            apply_rc(chart.style)
            fig = render_mpl(chart)
            dpi = chart.style.get('dpi', fig.dpi)
            bbox = fig.get_tightbbox(fig.canvas.get_renderer())
            width, height = bbox.width + .3, bbox.height + .3
            if width <= 0 or height <= 0 or width * height * dpi * dpi > 40_000_000:
                raise ValueError('Chart exceeds the 40 megapixel export limit; use a larger-data Excel/HTML view or split the input')
            fig.savefig(path, format=output, dpi=dpi, bbox_inches='tight', pad_inches=.15)
        return {'chart_id': chart.chart_id, 'level': 'native', 'kind': 'image',
                'warnings': [], 'details': {'format': output, 'svg_text': output == 'svg'}}
    finally:
        if fig is not None:
            plt.close(fig)
