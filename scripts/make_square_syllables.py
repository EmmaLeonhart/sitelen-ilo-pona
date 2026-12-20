"""
Make square syllable SVGs for the Wikidata SVG generator from a style's glyphs.

Reads styles/<style>/glyphs/<syl>.svg (made by make_style.py) and writes
styles/<style>/square/sitelen kalama pona - <syl>.svg: a 1000 x 1000 box like uniform_syllables/,
glyph centred horizontally and raised so its body sits where the hand-drawn glyphs' bodies sit
(top near y 50). Glyphs wider than the box are scaled down to fit.

Usage:
    python scripts/make_square_syllables.py serif
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAISE = 150          # font body top (y 600) is at SVG y 200; the hand-drawn bodies start near y 50


def convert(src, dst):
    text = src.read_text(encoding='utf-8')
    advance = int(re.search(r'data-advance="(\d+)"', text).group(1))
    d = re.search(r'<path[^>]*\sd="([^"]+)"', text).group(1)
    k = min(1.0, 940 / advance)
    dx = (1000 - advance * k) / 2

    def move(m):
        x, y = float(m.group(1)), float(m.group(2))
        return f'{x * k + dx:.1f},{(y - RAISE - 500) * k + 500:.1f}'

    d = re.sub(r'(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)', move, d)
    dst.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                   '<svg version="1.1" width="1000" height="1000" viewBox="0 0 1000 1000" '
                   'xmlns="http://www.w3.org/2000/svg">\n'
                   f'  <path d="{d}" style="fill:#000000;stroke:none" id="glyph"/>\n</svg>\n',
                   encoding='utf-8')


def main(style):
    src_dir = ROOT / 'styles' / style / 'glyphs'
    out_dir = ROOT / 'styles' / style / 'square'
    out_dir.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in sorted(src_dir.glob('*.svg')):
        convert(f, out_dir / f'sitelen kalama pona - {f.stem}.svg')
        n += 1
    print(f'{style}: wrote {n} square syllables to {out_dir}')


if __name__ == '__main__':
    main(sys.argv[1])
