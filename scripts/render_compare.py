"""
Side-by-side chart: original glyph (left) and a style's glyph (right) for chosen syllables.

Usage:
    python scripts/render_compare.py serif out.png p t k          # rows p, t, k; vowels a e i o u
    python scripts/render_compare.py serif out.png - m n --all    # '-' = vowel-only row; all 10 vowels
"""
import io
import sys

import resvg_py
from PIL import Image, ImageDraw, ImageFont


def glyph(path, g):
    png = bytes(resvg_py.svg_to_bytes(svg_path=path, width=g - 10, height=g - 10))
    im = Image.open(io.BytesIO(png)).convert('RGBA')
    bg = Image.new('RGBA', im.size, 'white')
    bg.alpha_composite(im)
    return bg.convert('RGB')


def main(style, out, rows, vowels, g=150):
    cw, ch, pad = 2 * g + 20, g + 34, 40
    lab = ImageFont.truetype('arial.ttf', 18)
    hd = ImageFont.truetype('arialbd.ttf', 20)
    img = Image.new('RGB', (pad + cw * len(vowels), pad + ch * len(rows)), 'white')
    d = ImageDraw.Draw(img)
    for k, v in enumerate(vowels):
        d.text((pad + k * cw + cw // 2, 14), v, font=hd, fill='#555', anchor='mm')
    for r, c in enumerate(rows):
        d.text((16, pad + r * ch + g // 2), c or '–', font=hd, fill='#555', anchor='mm')
        for k, v in enumerate(vowels):
            s, x, y = (c or 'x') + v, pad + k * cw, pad + r * ch
            d.rectangle([x + 2, y, x + cw - 4, y + ch - 6], outline='#ddd')
            img.paste(glyph(f'uniform_syllables/sitelen kalama pona - {s}.svg', g), (x + 8, y + 4))
            img.paste(glyph(f'styles/{style}/glyphs/{s}.svg', g), (x + g + 10, y + 4))
            d.text((x + cw // 2, y + ch - 18), c + v, font=lab, fill='#888', anchor='mm')
    img.save(out)


if __name__ == '__main__':
    args = [a for a in sys.argv[3:] if a != '--all']
    vowels = ['a', 'an', 'e', 'en', 'i', 'in', 'o', 'on', 'u', 'un'] if '--all' in sys.argv else list('aeiou')
    main(sys.argv[1], sys.argv[2], ['' if a == '-' else a for a in args], vowels)
