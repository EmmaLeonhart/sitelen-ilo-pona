"""
Stroke skeletons for all 100 Sitelen Kalama Pona syllables, shared by every style.

Format: see scripts/skeleton.py. Font units, baseline 0, body height 600 (reduced i/o forms 400),
marks just above the body, tilde at y -120. Keys are file names: consonant syllables as-is,
vowel-only syllables prefixed with x (xa, xan, ...). Drawn to match research/current-glyph-sheet.png:
the same strokes in the same places, straightened and regularised for a typeset look.

Vowel treatments (every row): a full shape; e flat top bar; i reduced shape + dot;
o reduced shape + ring; u cup / stem form; -n adds the tilde below.
"""
import re

DOT_Y = 545      # centre of the i dot above a reduced (400-high) body
RING_Y = 560     # centre of the o ring above a reduced body
TILDE_Y = -120


def _xs(skel):
    xs = []
    for item in skel:
        if item[0] == 'stroke':
            nums = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', item[1])]
            xs += nums[0::2]
        else:
            xs.append(item[1])
    return xs


def nasal(skel):
    """The -n form: the same glyph with the tilde centred below it."""
    xs = _xs(skel)
    return list(skel) + [('tilde', (min(xs) + max(xs)) / 2, TILDE_Y)]


SKELETONS = {}


def add(syl, skel):
    SKELETONS[syl] = skel
    SKELETONS[syl[:-1] + syl[-1] + 'n'] = nasal(skel)


# ---------------------------------------------------------------- vowel-only row (triangle)

# a: tall open peak with a small triangle inside its right leg
add('xa', [
    ('stroke', 'M 0 0 L 235 600 L 470 0', 'serif', 'serif'),
    ('stroke', 'M 352 300 L 150 0 L 470 0', 'join', 'join'),
])
# e: top bar, long diagonal down to the right, base, short diagonal back up to the middle
add('xe', [
    ('stroke', 'M 450 600 L 30 600 L 450 0 L 50 0 L 240 300', 'beak-', 'join'),
])
# i: small closed triangle with a dot above
add('xi', [
    ('stroke', 'M 60 0 L 235 400 L 410 0 L 60 0 L 235 400', 'flat', 'flat'),
    ('dot', 235, DOT_Y),
])
# o: small closed triangle with a ring above
add('xo', [
    ('stroke', 'M 60 0 L 235 400 L 410 0 L 60 0 L 235 400', 'flat', 'flat'),
    ('ring', 235, RING_Y),
])
# u: left stem, then a triangle built off its foot
add('xu', [
    ('stroke', 'M 0 600 L 0 0 L 250 600 L 490 0 L 0 0', 'serif', 'join'),
])


# ---------------------------------------------------------------- consonant rows
#
# Each consonant has a CORE: its i-form shape, 400 high, left edge at x = 0. The vowel adds one
# shared part (read off the current glyphs):
#   a  an arch on the left, 600 high, whose right leg runs into the core's top-left entry point
#   e  a bar along the top at 600, joined down to the entry point
#   i  the core with a dot above;  o  the core with a ring above
#   u  a cup on the left, 600 high, whose right arm rises into the core's left side
# CORES[c] = (strokes, width, entry_y, cup_join_y)

CORES = {
    # m: two arches
    'm': ([('stroke', 'M 0 0 L 0 250 C 0 450 180 450 180 250 L 180 0', 'serif', 'serif'),
           ('stroke', 'M 180 250 C 180 450 360 450 360 250 L 360 0', 'join', 'serif')], 360, 250, 180),
    # n: one arch
    'n': ([('stroke', 'M 0 0 L 0 250 C 0 450 230 450 230 250 L 230 0', 'serif', 'serif')], 230, 250, 180),
    # p: a bracket open to the right, with a tick hanging from its top bar
    'p': ([('stroke', 'M 300 400 L 0 400 L 0 0 L 300 0', 'beak-', 'beak+'),
           ('stroke', 'M 190 400 L 190 270', 'join', 'flat')], 300, 400, 200),
    # t: like a lowercase t: crossbar, stem curving into a foot on the right
    't': ([('stroke', 'M -70 400 L 230 400', 'flat', 'flat'),
           ('stroke', 'M 0 470 L 0 120 C 0 30 50 0 130 0 L 250 0', 'flat', 'beak+')], 250, 400, 200),
    # k: two curved strokes crossing
    'k': ([('stroke', 'M 0 400 C 170 330 330 170 350 0', 'ball', 'serif'),
           ('stroke', 'M 360 400 C 190 330 30 170 10 0', 'ball', 'serif')], 360, 400, 60),
    # w: two small cups, the right arm running down into a foot on the left
    'w': ([('stroke', 'M 0 400 L 0 290 C 0 170 150 170 150 290 L 150 400', 'serif', 'serif'),
           ('stroke', 'M 150 290 C 150 170 300 170 300 290', 'join', 'join'),
           ('stroke', 'M 300 400 L 300 110 C 300 30 250 0 180 0 L 40 0', 'serif', 'beak-')], 300, 400, 200),
    # j: one small cup, the right arm running down into a foot on the left
    'j': ([('stroke', 'M 0 400 L 0 290 C 0 170 170 170 170 290', 'serif', 'join'),
           ('stroke', 'M 170 400 L 170 110 C 170 30 120 0 50 0 L -60 0', 'serif', 'beak-')], 170, 400, 200),
    # l: stem and foot (L)
    'l': ([('stroke', 'M 0 400 L 0 0 L 260 0', 'serif', 'beak+')], 260, 400, 200),
    # s: an S curve
    's': ([('stroke', 'M 270 340 C 220 410 50 410 30 320 C 10 240 270 190 270 100 '
                      'C 270 10 80 -20 0 60', 'ball', 'ball')], 270, 330, 200),
}

ARCH_W = 240      # width of the a-arch and the u-cup


def _shift(skel, dx):
    out = []
    for item in skel:
        if item[0] == 'stroke':
            nums = re.split(r'(-?\d+(?:\.\d+)?)', item[1])
            k, parts = 0, []
            for tok in nums:
                if re.fullmatch(r'-?\d+(?:\.\d+)?', tok):
                    parts.append(f'{float(tok) + dx:g}' if k % 2 == 0 else tok)
                    k += 1
                else:
                    parts.append(tok)
            out.append(('stroke', ''.join(parts), item[2], item[3]))
        else:
            out.append((item[0], item[1] + dx, *item[2:]))
    return out


def consonant(c, v):
    core, width, entry_y, cup_y = CORES[c]
    entry_x = 30 if c == 's' else 0
    if v == 'i':
        return core + [('dot', width / 2, DOT_Y)]
    if v == 'o':
        return core + [('ring', width / 2, RING_Y)]
    if v == 'e':
        return core + [('stroke', f'M -50 600 L {width + 40} 600', 'ball', 'beak-'),
                       ('stroke', f'M {entry_x} 600 L {entry_x} {entry_y}', 'join', 'join')]
    if v == 'a':
        ctrl = (600 - 0.25 * entry_y) / 0.75
        arch = ('stroke', f'M 0 0 L 0 {entry_y} C 0 {ctrl:.0f} {ARCH_W + entry_x} {ctrl:.0f} '
                          f'{ARCH_W + entry_x} {entry_y}', 'serif', 'join')
        return [arch] + _shift(core, ARCH_W)
    if v == 'u':
        cup = ('stroke', f'M 0 600 L 0 {cup_y} C 0 -67 {ARCH_W} -67 {ARCH_W} {cup_y}', 'serif', 'join')
        return [cup] + _shift(core, ARCH_W)
    raise ValueError(v)


for _c in CORES:
    for _v in 'aeiou':
        add(_c + _v, consonant(_c, _v))
