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
        # one bar curling down at its left end (the e feature, as in pe/te)
        return core + [('stroke', f'M {width + 40} 600 L -20 600 C -110 600 -150 540 -115 480', 'flat', 'ball'),
                       ('stroke', f'M {entry_x} 600 L {entry_x} {entry_y}', 'join', 'join')]
    if v == 'a' and c in 'mn':
        # the tall arch reaches over and comes down onto the core: onto the middle stem of m,
        # onto the top of n's arch (Emma's originals)
        shift = 200
        land_x, land_y = (180, 250) if c == 'm' else (115, 400)
        L = shift + land_x
        arch = ('stroke', f'M 0 0 L 0 360 C 0 660 {L} 660 {L} {land_y + 110} L {L} {land_y}', 'serif', 'join')
        return [arch] + _shift(core, shift)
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


# ---------------------------------------------------------------- the p-t-k series (redrawn)
#
# Emma, 2026-12-20: p, t, k are one featural series built on a C-like frame.
#   t  the bare frame: top bar crossing the stem, stem curving into a foot on the right
#   p  the frame with a tick hanging from the bar (bar starts at the stem)
#   k  a round c with a small chevron (>) on its back: "a C combined with a K", not an X
# The vowel parts reuse the frame: in pa/ta the arch flows into the top bar; in pe/te there is one
# bar with a curl at its left end; in ka the arch's falling leg is the chevron's upper arm; in ke
# the bar's diagonal is that arm; in ku the cup's rising arm is the chevron's lower arm.

def _stem(x, top):
    return ('stroke', f'M {x} {top} L {x} 110 C {x} 30 {x + 50} 0 {x + 130} 0 L {x + 280} 0', 'join', 'beak+')


def ptk(c, v):
    tall = v in 'aeu'
    H = 600 if tall else 400
    mark = []
    if v == 'i':
        mark = [('dot', 150 if c != 'k' else 160, DOT_Y)]
    elif v == 'o':
        mark = [('ring', 150 if c != 'k' else 160, RING_Y)]

    if c in 'pt':
        tick = [('stroke', f'M 170 {H} L 170 {H - 130}', 'join', 'flat')] if c == 'p' else []
        if v in 'io':
            bar_start = -70 if c == 't' else 0
            return [('stroke', f'M {bar_start} {H} L 300 {H}', 'flat' if c == 't' else 'join', 'flat'),
                    _stem(0, H)] + tick + mark
        if v == 'a':
            # the arch rises on the left and flows into the top bar
            start = 'M -320 0 L -220 0 L -220 430' if c == 't' else 'M -220 0 L -220 430'
            return [('stroke', f'{start} C -220 560 -150 {H} -50 {H} L 300 {H}',
                     'flat' if c == 't' else 'serif', 'flat'),
                    _stem(0, H)] + tick
        if v == 'e':
            # one bar, hooking down past the stem at its left end; the stem drops from the bar
            return [('stroke', f'M 300 {H} L -40 {H} C -100 {H} -120 {H - 50} -90 {H - 80}', 'flat', 'ball'),
                    _stem(0, H)] + tick
        if v == 'u':
            # a cup on the left whose right arm is the stem
            return [('stroke', f'M -220 {H} L -220 170 C -220 -40 0 -40 0 170', 'serif', 'join'),
                    ('stroke', f'M 0 {H} L 300 {H}', 'join', 'flat'),
                    _stem(0, H)] + tick

    # k: round c (open to the right); the chevron's point touches its back low down (B),
    # with a long upper arm and a short lower arm
    s = H / 400
    bx, by = 60, 140 * s
    c_arc = ('stroke', f'M 400 {360 * s:.0f} C 260 {440 * s:.0f} 110 {360 * s:.0f} 110 {200 * s:.0f} '
                       f'C 110 {50 * s:.0f} 250 {-30 * s:.0f} 400 {30 * s:.0f}', 'flat', 'flat')
    upper = ('stroke', f'M -90 {370 * s:.0f} L {bx} {by:.0f}', 'ball', 'join')
    lower = ('stroke', f'M {bx} {by:.0f} L -30 0', 'join', 'serif')
    if v in 'io':
        return [c_arc, upper, lower] + mark
    if v == 'a':
        arch = ('stroke', f'M -300 0 L -300 {H - 180} C -300 {H + 40} -120 {H + 20} -80 {H - 160} '
                          f'L {bx} {by:.0f}', 'serif', 'join')
        return [arch, c_arc, lower]
    if v == 'e':
        return [('stroke', f'M 380 {H} L -160 {H} L {bx} {by:.0f}', 'flat', 'join'), c_arc, lower]
    if v == 'u':
        cup = ('stroke', f'M -260 {H} L -260 160 C -260 -40 -60 -30 {bx} {by:.0f}', 'serif', 'join')
        return [cup, c_arc, upper]


for _c in 'ptk':
    for _v in 'aeiou':
        add(_c + _v, ptk(_c, _v))


# ---------------------------------------------------------------- the j-w series (redrawn)
#
# Emma, 2026-12-20: j and w are a featural series: w is j with one more cup.
#   i/o  cup(s), the last arm running down into a foot on the left
#   a    the arch flows down into the first cup's left arm
#   e    one bar with a curl at its left end; the cups hang below it; the stem drops from the bar
#   u    one big U whose right arm is the stem (no foot); w adds a small cup at its top

def jw(c, v):
    cups = 1 if c == 'j' else 2
    cw = 170 if c == 'j' else 150
    stem_x = cw * cups
    mark = []
    if v == 'i':
        mark = [('dot', stem_x / 2, DOT_Y)]
    elif v == 'o':
        mark = [('ring', stem_x / 2, RING_Y)]

    def cup_row(top, first_start=None):
        """The cups between x = 0 and stem_x, arms up to `top`; returns strokes."""
        out = []
        for i in range(cups):
            x0, x1 = i * cw, (i + 1) * cw
            start = f'M {x0} {top} L {x0} 300' if (i > 0 or first_start is None) else first_start
            tag = 'serif' if (i == 0 and first_start is None) else 'join'
            out.append(('stroke', f'{start} C {x0} 180 {x1} 180 {x1} 300', tag, 'join'))
        return out

    def stem(top, start_tag):
        return ('stroke', f'M {stem_x} {top} L {stem_x} 110 C {stem_x} 30 {stem_x - 50} 0 {stem_x - 120} 0 '
                          f'L {stem_x - 260} 0', start_tag, 'beak-')

    if v in 'io':
        return cup_row(400) + [stem(400, 'serif')] + mark
    if v == 'a':
        arch = 'M -220 0 L -220 400 C -220 640 0 640 0 420 L 0 300'
        return cup_row(420, first_start=arch) + [stem(420, 'serif')]
    if v == 'e':
        bar = ('stroke', f'M {stem_x + 120} 600 L -20 600 C -80 600 -100 550 -70 520', 'flat', 'ball')
        return [bar] + cup_row(470) + [stem(600, 'join')]
    if v == 'u':
        w = 340 if c == 'j' else 400
        deep = -60 if c == 'j' else 20
        u = [('stroke', f'M 0 600 L 0 200 C 0 {deep} {w} {deep} {w} 200 L {w} 600', 'serif', 'serif')]
        # both have a short inner arm hooking into the right arm at the top (as in the originals);
        # w's U is wider and flatter
        u.append(('stroke', f'M {w / 2 - 30} 600 L {w / 2 - 30} 500 C {w / 2 - 30} 390 {w - 10} 390 {w} 470',
                  'serif', 'join'))
        return u


for _c in 'jw':
    for _v in 'aeiou':
        add(_c + _v, jw(_c, _v))
