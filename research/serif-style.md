# Serif style spec: Sitelen Kalama Pona Serif

Goal (Emma, 2026-12-20): a version that "feels like a font", less handwritten, "more like Times
New Roman". This spec turns that into drawing rules. Reference sheet of the current glyphs:
`research/current-glyph-sheet.png`.

## How the current glyphs are built

The script is a featural abugida. Each glyph = a **consonant shape** treated by its **vowel**:

| Vowel | Treatment (all rows follow it) |
|---|---|
| a | full shape, peaked or arched top |
| e | top flattened into a horizontal bar (angular version) |
| i | reduced, lower part only, with a **filled dot** above |
| o | reduced, with a small **open ring** above |
| u | shape turned into a **cup**: open top, rounded bottom |
| -n (an, en, in, on, un) | the same glyph plus a **tilde** below |

Consonant shapes: (none) triangle; m double arch; n single arch; p arch with a long foot;
t stepped stroke with a foot; k crossing curves (X); w cupped double hook; j hooked y;
l arch with a flat foot (L); s S-curve.

Because every glyph is a few strokes plus three marks (dot, ring, tilde), the serif version is
built **from stroke skeletons**, not drawn outline by outline.

## Method: skeleton + pen

1. Each glyph is a **skeleton**: centerline strokes (lines and cubic Béziers) in the 1000-unit em,
   with each stroke end tagged `serif`, `ball`, `taper` or `join`. Shared parts (the dot, ring,
   tilde, the u cup, the e bar) are defined once and reused.
2. A **pen** turns the skeleton into outlines. The serif pen is a broad nib: width at stroke
   direction θ is `t + W·|sin(θ − α)|`, with `W = 64`, `t = 22`, nib angle `α = 10°`. Verticals
   come out thick (~85, Times regular weight), horizontals thin (~33), strokes running down-right thicker than up-right,
   as in Times.
3. Overlapping stroke outlines are merged (union), giving clean font contours.

Why: one set of 100 skeletons then serves every later style. The Commons fonts' Group A
(geometric monoline) is the same skeleton with a constant-width round pen; Nishiki-teki is the
skeleton simplified to polylines with a wide square pen. The per-font extensions become pen
settings plus small skeleton tweaks, not 100 new drawings each.

## Metrics (em 1000, ascent 800, descent 200: same as `build_font.py`)

- Baseline 0. **Body height** (top of the main shape) 600, like a cap height.
- **Mark zone:** dot and ring centred at y = 720; dot diameter 120 (≈ 1.05 × thick stroke), ring
  outer diameter 130 with contrast (thick sides, thin top and bottom).
- **Tilde** below the baseline, centred at y = −120, 260 wide, thin-thick-thin.
- Reduced forms (i, o) have body height 400, so the mark sits close, as Times sets the i dot.
- Overshoot: curves pass 12 units beyond baseline and body height.
- Side bearings 60; **advance widths proportional** (bounding box + bearings), not one fixed width.
  Why: fixed 1000-unit cells are the main thing that makes the current font look set by hand.
  The square SVGs for the Wikidata pipeline are still produced by centring in a 1000 box.

## Serifs and terminals

- **Bracketed serifs** where a vertical or near-vertical stroke ends on the baseline or the body
  top line: total length 1.9 × the stroke width, 22 thick (= the hairline), with a 30-unit curved
  bracket into the stem. Feet are symmetric on free stems, one-sided at corners.
- Horizontal stroke ends (e bar, l and p feet) get a small **vertical beak** serif, 70 tall, like
  the arms of Times E and T.
- Free curve ends (tops of arches, s, j hook, the cup rims of u) get **ball terminals**, diameter
  ~1.1 × the stroke width at that point: the Times a/c/r look.
- Diagonal ends (k, the triangle) are cut flat at the baseline angle, with a serif only where
  they meet the baseline.

## Curves

- Vertical stress: arches are thick at their sides and thin at the top (the pen gives this). Arches
  join stems thin, as in Times n and m.
- The u cup is thin at its lowest point and thick on its sides.

## Checks for each glyph

- Same thick/thin rhythm as the rest of its row; marks at the shared heights.
- Recognisably the same letter as the current glyph (compare with the reference sheet): same
  strokes in the same places, only the drawing style changes.
- Contours closed, no self-overlaps after union, all inside y = −200 … 800.
