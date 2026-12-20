"""
Render a 10x10 sheet of all 100 syllable glyphs (rows: '', m, n, p, t, k, w, j, l, s;
columns: a, an, e, en, i, in, o, on, u, un) from a folder of SVGs.

Vowel-only syllables use the prefix "x" in file names (xa, xan, ...), as in uniform_syllables/.

Usage:
    python scripts/render_glyph_sheet.py uniform_syllables out.png "sitelen kalama pona - {}.svg"
    python scripts/render_glyph_sheet.py styles/serif/glyphs out.png "{}.svg"

Needs: pip install resvg-py pillow
"""
import io
import sys
from pathlib import Path

import resvg_py
from PIL import Image

CONSONANTS = ['', 'm', 'n', 'p', 't', 'k', 'w', 'j', 'l', 's']
VOWELS = ['a', 'an', 'e', 'en', 'i', 'in', 'o', 'on', 'u', 'un']


def render(folder, out, pattern, cell=90):
    folder = Path(folder)
    img = Image.new('RGB', (cell * 10, cell * 10), 'white')
    for r, c in enumerate(CONSONANTS):
        for k, v in enumerate(VOWELS):
            f = folder / pattern.format((c or 'x') + v)
            if not f.exists():
                continue
            png = bytes(resvg_py.svg_to_bytes(svg_path=str(f), width=cell - 10, height=cell - 10))
            im = Image.open(io.BytesIO(png)).convert('RGBA')
            bg = Image.new('RGBA', im.size, 'white')
            bg.alpha_composite(im)
            img.paste(bg.convert('RGB'), (k * cell + 5, r * cell + 5))
    img.save(out)
    return out


if __name__ == '__main__':
    print(render(sys.argv[1], sys.argv[2], sys.argv[3]))
