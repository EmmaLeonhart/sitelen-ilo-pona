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
