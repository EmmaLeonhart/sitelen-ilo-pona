"""
Make one style end to end: skeletons -> glyph SVGs -> OTF/WOFF2 -> specimen sheet.

Usage:
    python scripts/make_style.py serif "Sitelen Kalama Pona Serif" sitelen-kalama-pona-serif
Writes styles/<style>/glyphs/*.svg, styles/<style>/specimen.png and fonts/<stem>.otf/.woff2.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
sys.path.insert(0, str(ROOT / 'styles'))

from skeleton import render_style            # noqa: E402
from build_style_font import build           # noqa: E402
from render_glyph_sheet import render        # noqa: E402
from skeletons import SKELETONS              # noqa: E402


def main(style, family, stem):
    glyphs = render_style(SKELETONS, style, ROOT / 'styles' / style / 'glyphs')
    render(glyphs, ROOT / 'styles' / style / 'specimen.png', '{}.svg')
    n = build(glyphs, family, ROOT / 'fonts' / stem)
    print(f'{style}: {len(SKELETONS)} skeletons, {n} glyphs in fonts/{stem}.otf')


if __name__ == '__main__':
    main(*sys.argv[1:4])
