"""
Build an OTF + WOFF2 from a folder of style glyph SVGs (made by scripts/skeleton.py).

Each SVG is <syllable>.svg (vowel-only syllables as xa, xan, ...), a 1000-high viewBox whose top
is font y = 800, with the advance width in data-advance. Glyphs map to the same Private Use
Area code points as the main font (U+E100 onwards, consonant-major order; see build_font.py).

Usage:
    python scripts/build_style_font.py styles/serif/glyphs "Sitelen Kalama Pona Serif" fonts/sitelen-kalama-pona-serif
"""
import re
import sys
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

ASCENT, DESCENT = 800, 200
CONSONANTS = ['', 'm', 'n', 'p', 't', 'k', 'w', 'j', 'l', 's']
VOWELS = ['a', 'an', 'e', 'en', 'i', 'in', 'o', 'on', 'u', 'un']
SYLLABLES = [c + v for c in CONSONANTS for v in VOWELS]
PUA_BASE = 0xE100


def load(svg_file):
    text = svg_file.read_text(encoding='utf-8')
    advance = int(re.search(r'data-advance="(\d+)"', text).group(1))
    ds = re.findall(r'<path[^>]*\sd="([^"]+)"', text)
    return advance, ds


def charstring(advance, ds):
    pen = T2CharStringPen(advance, None)
    flip = TransformPen(pen, (1, 0, 0, -1, 0, ASCENT))   # SVG y-down -> font y-up
    for d in ds:
        parse_path(d, flip)
    return pen.getCharString()


def left_bearing(ds):
    bp = BoundsPen(None)
    for d in ds:
        parse_path(d, bp)
    return round(bp.bounds[0]) if bp.bounds else 0


def notdef():
    pen = T2CharStringPen(500, None)
    pen.moveTo((50, 0)); pen.lineTo((450, 0)); pen.lineTo((450, 700)); pen.lineTo((50, 700)); pen.closePath()
    return pen.getCharString()


def build(folder, family, out_stem):
    folder = Path(folder)
    charstrings, metrics, cmap = {'.notdef': notdef()}, {'.notdef': (500, 0)}, {}
    for i, syl in enumerate(SYLLABLES):
        f = folder / f'{(syl if syl[0] in "mnptkwjls" else "x" + syl)}.svg'
        if not f.exists():
            continue
        advance, ds = load(f)
        name = f'skp.{syl}'
        charstrings[name] = charstring(advance, ds)
        metrics[name] = (advance, left_bearing(ds))
        cmap[PUA_BASE + i] = name
    if len(charstrings) == 1:
        sys.exit(f'No glyphs in {folder}')

    ps = re.sub(r'[^A-Za-z0-9]', '', family) + '-Regular'
    fb = FontBuilder(ASCENT + DESCENT, isTTF=False)
    fb.setupGlyphOrder(['.notdef'] + sorted(n for n in charstrings if n != '.notdef'))
    fb.setupCharacterMap(cmap)
    fb.setupCFF(ps, {'FullName': family, 'FamilyName': family}, charstrings, {})
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=ASCENT, descent=-DESCENT)
    fb.setupOS2(sTypoAscender=ASCENT, sTypoDescender=-DESCENT, sTypoLineGap=0,
                usWinAscent=ASCENT, usWinDescent=DESCENT, sxHeight=400, sCapHeight=600, fsType=0)
    fb.setupNameTable({'familyName': family, 'styleName': 'Regular'})
    fb.setupPost()

    out_stem = Path(out_stem)
    out_stem.parent.mkdir(parents=True, exist_ok=True)
    fb.font.save(str(out_stem) + '.otf')
    fb.font.flavor = 'woff2'
    fb.font.save(str(out_stem) + '.woff2')
    return len(cmap)


if __name__ == '__main__':
    n = build(sys.argv[1], sys.argv[2], sys.argv[3])
    print(f'Built {sys.argv[3]}.otf and .woff2 with {n} glyphs')
