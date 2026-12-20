"""
Skeleton + pen: turn stroke skeletons into glyph outlines in a chosen style.

A skeleton is a list of items in font units (em 1000, baseline y=0, y up):

    ('stroke', 'M x y L x y C x1 y1 x2 y2 x y ...', start_tag, end_tag)
    ('dot', cx, cy)            filled round dot
    ('ring', cx, cy)           small open ring
    ('tilde', cx, cy)          the nasal tilde

End tags: 'flat', 'round', 'serif' (both sides), 'serifL' / 'serifR' (one side, left/right as seen
walking out of the stroke end), 'beak+' / 'beak-' (small perpendicular serif to the left/right
of the end direction), 'ball' (ball terminal), 'join' (meets another stroke: plain end).

A pen decides widths and how tags are drawn: see PENS. The result is merged with skia-pathops
and written as an SVG (y flipped, 1000 x 1000 viewBox, top = y 800) with data-advance giving
the proportional advance width. See research/serif-style.md.
"""
import math
import re
from pathlib import Path

import pathops

ASCENT = 800
SIDE_BEARING = 60


# ---------------------------------------------------------------- path parsing / sampling

def parse(d):
    toks = re.findall(r'[MLC]|-?\d+(?:\.\d+)?', d)
    segs, cur, i = [], None, 0
    while i < len(toks):
        op = toks[i]; i += 1
        if op == 'M':
            cur = (float(toks[i]), float(toks[i + 1])); i += 2
        elif op == 'L':
            p = (float(toks[i]), float(toks[i + 1])); i += 2
            segs.append(('L', cur, p)); cur = p
        elif op == 'C':
            a = [float(t) for t in toks[i:i + 6]]; i += 6
            segs.append(('C', cur, (a[0], a[1]), (a[2], a[3]), (a[4], a[5]))); cur = (a[4], a[5])
    return segs


def sample(segs, step=3.0):
    """Points along the path with unit tangents: [(x, y, tx, ty)]."""
    out = []
    for s in segs:
        if s[0] == 'L':
            (x0, y0), (x1, y1) = s[1], s[2]
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / step))
            tx, ty = x1 - x0, y1 - y0
            L = math.hypot(tx, ty) or 1
            for k in range(n + 1):
                u = k / n
                out.append((x0 + tx * u, y0 + ty * u, tx / L, ty / L))
        else:
            p0, p1, p2, p3 = s[1:]
            approx = (math.dist(p0, p1) + math.dist(p1, p2) + math.dist(p2, p3))
            n = max(4, int(approx / step))
            for k in range(n + 1):
                u = k / n; v = 1 - u
                x = v**3*p0[0] + 3*v*v*u*p1[0] + 3*v*u*u*p2[0] + u**3*p3[0]
                y = v**3*p0[1] + 3*v*v*u*p1[1] + 3*v*u*u*p2[1] + u**3*p3[1]
                dx = 3*v*v*(p1[0]-p0[0]) + 6*v*u*(p2[0]-p1[0]) + 3*u*u*(p3[0]-p2[0])
                dy = 3*v*v*(p1[1]-p0[1]) + 6*v*u*(p2[1]-p1[1]) + 3*u*u*(p3[1]-p2[1])
                L = math.hypot(dx, dy)
                if L < 1e-9:
                    dx, dy = (p3[0]-p0[0]), (p3[1]-p0[1]); L = math.hypot(dx, dy) or 1
                out.append((x, y, dx / L, dy / L))
    # drop duplicates where segments meet
    clean = [out[0]]
    for p in out[1:]:
        if math.hypot(p[0] - clean[-1][0], p[1] - clean[-1][1]) > 0.01:
            clean.append(p)
    return clean


def circle(cx, cy, r, n=48):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


# ---------------------------------------------------------------- pens

class Pen:
    """Constant-width pen with round ends (geometric monoline)."""
    name = 'mono'

    def __init__(self, width=80):
        self.w = width

    def width(self, tx, ty):
        return self.w

    def end(self, tag, x, y, dx, dy, w):
        """Shapes added at a stroke end. (dx, dy) points out of the stroke."""
        if tag in ('flat', 'join'):
            return []
        return [circle(x, y, w / 2)]

    def dot(self, cx, cy):
        return [circle(cx, cy, self.w * 0.75)]

    def ring_path(self, cx, cy):
        r = 60
        k = 0.5523 * r
        return (f'M {cx} {cy - r} C {cx + k} {cy - r} {cx + r} {cy - k} {cx + r} {cy} '
                f'C {cx + r} {cy + k} {cx + k} {cy + r} {cx} {cy + r} '
                f'C {cx - k} {cy + r} {cx - r} {cy + k} {cx - r} {cy} '
                f'C {cx - r} {cy - k} {cx - k} {cy - r} {cx} {cy - r}')

    def tilde_path(self, cx, cy):
        return (f'M {cx - 130} {cy - 20} C {cx - 100} {cy + 45} {cx - 50} {cy + 40} {cx} {cy} '
                f'C {cx + 50} {cy - 40} {cx + 100} {cy - 45} {cx + 130} {cy + 20}')

    ring_scale = 0.34
    tilde_scale = 0.6


class SerifPen(Pen):
    """Broad-nib pen with bracketed serifs and ball terminals (Times-like)."""
    name = 'serif'

    def __init__(self, W=64, t=22, angle=10):
        self.W, self.t, self.a = W, t, math.radians(angle)
        self.w = W + t

    def width(self, tx, ty):
        th = math.atan2(ty, tx)
        return self.t + self.W * abs(math.sin(th - self.a))

    def end(self, tag, x, y, dx, dy, w):
        nx, ny = -dy, dx            # left normal of the outward direction
        t = self.t
        shapes = []
        if tag.startswith('serif') and abs(dy) > abs(dx):
            # a mostly vertical stem: the serif lies flat (horizontal), as on a Times A.
            # Move the serif out to the stem's outermost corner, so the slab covers the slant cut.
            sgn = 1 if dy > 0 else -1
            dip = abs(ny) * w / 2  # ny equals the stem's original dx
            y = y + sgn * dip
            w = w / abs(dy)          # horizontal width of a slanted stem
            dx, dy = 0.0, float(sgn)
            nx, ny = -dy, dx
        if tag.startswith('serif'):
            L = 1.9 * w
            sides = {'serif': (1, -1), 'serifL': (1,), 'serifR': (-1,)}[tag]
            for s in sides:
                # slab from the stem edge out to L/2 on this side
                far = L / 2
                p1 = (x + nx * s * far, y + ny * s * far)
                p2 = (p1[0] - dx * t, p1[1] - dy * t)
                p0 = (x - nx * s * w / 2, y - ny * s * w / 2)
                p3 = (p0[0] - dx * t, p0[1] - dy * t)
                shapes.append([p0, p1, p2, p3])
                # bracket: curve from the stem side down to the slab
                B = 30
                e = (x + nx * s * w / 2, y + ny * s * w / 2)
                A = (e[0] - dx * (t + B), e[1] - dy * (t + B))
                C = (e[0] - dx * t + nx * s * B, e[1] - dy * t + ny * s * B)
                K = (e[0] - dx * t, e[1] - dy * t)
                curve = [((1-u)**2*A[0] + 2*(1-u)*u*K[0] + u*u*C[0],
                          (1-u)**2*A[1] + 2*(1-u)*u*K[1] + u*u*C[1]) for u in [k / 10 for k in range(11)]]
                inner = (x - nx * s * 0 - dx * (t + B), y - ny * s * 0 - dy * (t + B))
                shapes.append([inner, *curve, (x, y)])
            # square off the stem end
            shapes.append([(x + nx * w / 2, y + ny * w / 2), (x - nx * w / 2, y - ny * w / 2),
                           (x - nx * w / 2 - dx * t, y - ny * w / 2 - dy * t),
                           (x + nx * w / 2 - dx * t, y + ny * w / 2 - dy * t)])
        elif tag.startswith('beak'):
            s = 1 if tag == 'beak+' else -1
            h, th = 70, self.t + self.W * 0.55
            q0 = (x - nx * s * w / 2, y - ny * s * w / 2)
            q1 = (x + nx * s * h, y + ny * s * h)
            shapes.append([q0, q1, (q1[0] - dx * th, q1[1] - dy * th), (q0[0] - dx * th, q0[1] - dy * th)])
        elif tag == 'ball':
            r = max(w, self.W * 0.95) * 0.55
            cx, cy = x - dx * (r - w / 2) * 0.5, y - dy * (r - w / 2) * 0.5
            shapes.append(circle(cx, cy, r))
        return shapes

    def dot(self, cx, cy):
        return [circle(cx, cy, 60)]


class SquarePen(Pen):
    """Wide constant pen, flat ends, curves cut into straight facets (low-poly)."""
    name = 'square'

    def __init__(self, width=110, facet=60):
        self.w, self.facet = width, facet

    def end(self, tag, x, y, dx, dy, w):
        return []

    def dot(self, cx, cy):
        return [circle(cx, cy, 62, n=9)]


class BrushPen(SerifPen):
    """Slanted broad nib with soft round ends and no serifs (brush / calligraphic contrast)."""
    name = 'brush'
    caps = 'round'

    wobble, width_jitter = 6, 0.18

    def __init__(self, W=92, t=12, angle=35):
        super().__init__(W, t, angle)

    def end(self, tag, x, y, dx, dy, w):
        if tag == 'join':
            return []
        return [circle(x, y, w / 2)]

    ring_scale = 0.45
    tilde_scale = 0.7


class SansPen(SerifPen):
    """Text sans serif (Helvetica-like): slight thick/thin contrast, flat ends, no serifs or balls."""
    name = 'sans'

    def __init__(self, W=26, t=62, angle=0):
        super().__init__(W, t, angle)

    def end(self, tag, x, y, dx, dy, w):
        return []

    def dot(self, cx, cy):
        return [circle(cx, cy, 52)]

    ring_scale = 0.62
    tilde_scale = 0.75


class MonoPen(Pen):
    """Constant-width pen with a chosen end style, for matching geometric monoline fonts."""

    def __init__(self, width=60, caps='round', dot_k=0.75, ring_k=0.55, tilde_k=0.6,
                 wobble=0, width_jitter=0):
        self.w, self.caps, self.dot_k = width, caps, dot_k
        self.wobble, self.width_jitter = wobble, width_jitter
        self.ring_scale, self.tilde_scale = ring_k, tilde_k

    def end(self, tag, x, y, dx, dy, w):
        if self.caps == 'flat' or tag in ('flat', 'join'):
            return []
        return [circle(x, y, w / 2)]

    def dot(self, cx, cy):
        return [circle(cx, cy, self.w * self.dot_k)]


PENS = {
    'serif': SerifPen,
    'sans': SansPen,
    'mono': Pen,
    'square': SquarePen,
    # Per-font extensions (research/commons-fonts.md): measured from each font's glyphs on Commons.
    # linja pona: monoline, flat ends, sharp corners, stroke ~7% of glyph height, dot ~2x stroke.
    'linja-pona': lambda: MonoPen(width=60, caps='flat', dot_k=1.0, ring_k=0.8, tilde_k=0.8),
    # nasin nanpa: heavier monoline (~11% of glyph height), round ends, round dots.
    'nasin-nanpa': lambda: MonoPen(width=80, caps='round', dot_k=0.8, ring_k=0.6, tilde_k=0.7),
    # sitelen seli kiwen (the font, not the traced Commons SVGs): marker-like monoline ~10.5% of
    # glyph height, round ends, slight wobble.
    'sitelen-seli-kiwen': lambda: MonoPen(width=74, caps='round', dot_k=0.7, ring_k=0.7, tilde_k=0.75,
                                          wobble=9, width_jitter=0.14),
    # linja lipamanka: bold rounded strokes (~9-10% of glyph height), round ends, soft irregularity
    # like cut paper (from `Linja lipamanka - akesi.svg`).
    'linja-lipamanka': lambda: MonoPen(width=100, caps='round', dot_k=0.68, ring_k=0.55, tilde_k=0.62,
                                       wobble=4, width_jitter=0.06),
    # linja suwi: soft rounded monoline, medium-light (~7%), round ends and corners, big round dots.
    'linja-suwi': lambda: MonoPen(width=58, caps='round', dot_k=0.95, ring_k=0.8, tilde_k=0.85),
    # linja sike: rounded monoline, a little heavier than linja suwi.
    'linja-sike': lambda: MonoPen(width=68, caps='round', dot_k=0.85, ring_k=0.72, tilde_k=0.8),
    # linja luka: brush strokes, thick and thin by direction (nib ~35 degrees), blunt round ends.
    'linja-luka': BrushPen,
    # Nishiki-teki: heavy strokes cut into straight facets, flat ends, polygonal dots.
    'nishiki-teki': lambda: SquarePen(width=105, facet=90),
}


# ---------------------------------------------------------------- outline building

def stroke_outline(d, pen, start_tag, end_tag, step=3.0):
    step = step if not isinstance(pen, SquarePen) else pen.facet
    polys, prev, first, last = [], None, None, None
    for seg in parse(d):
        pts = sample([seg], step)
        left, right = [], []
        for (x, y, tx, ty) in pts:
            w = pen.width(tx, ty)
            nx, ny = -ty, tx
            wob = getattr(pen, 'wobble', 0)
            if wob:
                # smooth, repeatable hand-drawn irregularity: offset across the stroke + width jitter
                n1 = math.sin(x / 150 + 1.3) * math.cos(y / 130 + 0.7) + 0.5 * math.sin((x + y) / 90 + 2.1)
                n2 = math.sin(x / 110 + 0.4) * math.sin(y / 170 + 1.9)
                x, y = x + nx * wob * n1, y + ny * wob * n1
                w = w * (1 + pen.width_jitter * n2)
            left.append((x + nx * w / 2, y + ny * w / 2))
            right.append((x - nx * w / 2, y - ny * w / 2))
        # quads between consecutive samples keep tight curves filled after the union
        for i in range(len(pts) - 1):
            polys.append([left[i], left[i + 1], right[i + 1], right[i]])
        if prev:
            # bevel join where two segments meet at an angle
            P = (pts[0][0], pts[0][1])
            polys.append([P, prev[0], left[0]])
            polys.append([P, prev[1], right[0]])
            if getattr(pen, 'caps', None) == 'round':
                polys.append(circle(P[0], P[1], pen.width(pts[0][2], pts[0][3]) / 2))
        prev = (left[-1], right[-1])
        first = first or pts[0]
        last = pts[-1]
    x0, y0, tx0, ty0 = first
    x1, y1, tx1, ty1 = last
    polys += pen.end(start_tag, x0, y0, -tx0, -ty0, pen.width(tx0, ty0))
    polys += pen.end(end_tag, x1, y1, tx1, ty1, pen.width(tx1, ty1))
    return polys


def outline(skel, pen):
    polys = []
    for item in skel:
        kind = item[0]
        if kind == 'stroke':
            polys += stroke_outline(item[1], pen, item[2], item[3])
        elif kind == 'dot':
            polys += pen.dot(item[1], item[2])
        elif kind == 'ring':
            polys += stroke_outline(pen.ring_path(item[1], item[2]), _Scaled(pen, pen.ring_scale), 'join', 'join')
        elif kind == 'tilde':
            polys += stroke_outline(pen.tilde_path(item[1], item[2]), _Scaled(pen, pen.tilde_scale), 'flat', 'flat')
    path = pathops.Path()
    for poly in polys:
        if len(poly) < 3:
            continue
        # one winding direction for every polygon, so the union fills all of them
        area = sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
                   for i in range(len(poly)))
        if area < 0:
            poly = poly[::-1]
        path.moveTo(*poly[0])
        for p in poly[1:]:
            path.lineTo(*p)
        path.close()
    path.fillType = pathops.FillType.WINDING
    return pathops.simplify(path, fix_winding=True)


class _Scaled(Pen):
    """A pen at a fraction of another pen's width (for the small ring and tilde)."""
    def __init__(self, base, k):
        self.base, self.k = base, k
        self.facet = getattr(base, 'facet', 3)

    def width(self, tx, ty):
        return self.base.width(tx, ty) * self.k

    def end(self, *a):
        return []


def contours(path):
    """Polygons of a pathops path, as lists of (x, y)."""
    out, cur = [], []
    for verb, pts in path.segments:
        if verb == 'moveTo':
            cur = [pts[0]]
        elif verb in ('lineTo', 'qCurveTo', 'curveTo'):
            cur.extend(pts)
        elif verb in ('closePath', 'endPath'):
            if len(cur) > 2:
                out.append(cur)
            cur = []
    return out


def simplify_poly(poly, tol=0.6):
    """Douglas-Peucker on a closed polygon."""
    if len(poly) < 8:
        return poly

    def dp(pts):
        if len(pts) < 3:
            return pts
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        L = math.hypot(x1 - x0, y1 - y0) or 1e-9
        best, idx = 0, 0
        for i in range(1, len(pts) - 1):
            x, y = pts[i]
            dist = abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / L
            if dist > best:
                best, idx = dist, i
        if best <= tol:
            return [pts[0], pts[-1]]
        return dp(pts[:idx + 1])[:-1] + dp(pts[idx:])

    half = len(poly) // 2
    return dp(poly[:half + 1])[:-1] + dp(poly[half:] + [poly[0]])[:-1]


def to_svg(path, title=''):
    polys = [simplify_poly(p) for p in contours(path)]
    xs = [x for p in polys for x, _ in p] or [0]
    shift = SIDE_BEARING - min(xs)
    advance = round(max(xs) - min(xs) + 2 * SIDE_BEARING)
    d = ' '.join('M ' + ' L '.join(f'{x + shift:.1f},{ASCENT - y:.1f}' for x, y in p) + ' Z' for p in polys)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {max(1000, advance)} 1000" '
            f'width="{max(1000, advance)}" height="1000" data-advance="{advance}">\n'
            f'  <title>{title}</title>\n  <path d="{d}" fill="#000"/>\n</svg>\n')


def render_style(skeletons, style, out_dir):
    pen = PENS[style]()
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for syl, skel in skeletons.items():
        (out_dir / f'{syl}.svg').write_text(to_svg(outline(skel, pen), syl), encoding='utf-8')
    return out_dir
