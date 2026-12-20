# Toki Pona fonts on Wikimedia Commons: a taxonomy

Survey made 2026-12-20 (BCDT) with the Commons API: a walk of `Category:Sitelen Pona` (3 levels),
file counts per font-name prefix (`list=allimages`), licence metadata per font, and a look at one
specimen or glyph per font. Purpose: choose which styles to draw Sitelen Kalama Pona in.

## Summary

9 sitelen pona fonts have files on Commons (plus our own). They fall into 4 style groups. **None is
a serif or high-contrast "book" face**, so the planned serif version fills a real gap.

| Group | Count | Fonts |
|---|---|---|
| A. Geometric monoline | 4 | linja pona, nasin nanpa, linja sike, linja suwi |
| B. Hand-drawn / marker | 3 | linja lipamanka, Sitelen Kalama Pona (ours), sitelen seli kiwen (as uploaded) |
| C. Brush / calligraphic contrast | 1 | linja luka |
| D. Low-poly / faceted | 1 | Nishiki-teki |
| E. Serif / book | 0 | (none: our planned serif version) |

## A. Geometric monoline (4)

Even stroke weight, round caps, circles and straight lines built on a grid. The "default" look of
sitelen pona.

- **Example:** nasin nanpa `akesi`: perfect ellipse body, two bars with round ends, round dots.
- **linja pona** (jan Same & David A. Roberts), OFL. 15 files; chart `Linja pona 3.6.png` (CC BY 4.0). The most widely used sitelen pona font.
- **nasin nanpa** (jan Itan), OFL (4.0.0; 3.0.0 chart MIT). 170 files. Full UCSUR coverage.
- **linja sike** (specimen by JnpoJuwan, CC0). 1 file. Rounded monoline, slightly heavier.
- **linja suwi** (ijo ana; chart CC BY-SA 4.0, specimen CC0). 3 files. Rounded, soft monoline.
- **What it means for us:** the easiest to extend. Our syllable strokes become a fixed-width
  stroke with round caps, joined on a grid. One shared "geometric" drawing could be tuned to each
  font's stroke weight and corner radius, so four extensions cost little more than one.

## B. Hand-drawn / marker (3)

Strokes of roughly even weight but with wobble, uneven ends and organic curves.

- **Example:** Sitelen Kalama Pona `ja` (ours): a single marker-like stroke with irregular curves.
- **Sitelen Kalama Pona** (Emma Leonhart), OFL. 104 files. The current font.
- **linja lipamanka** (lipamanka), OFL. 247 files. Bold, rounded, slightly irregular, like cut paper.
- **sitelen seli kiwen** (Rebecca Bettencourt / jan Lepeka), OFL. 1,757 files, the most on Commons
  by far. The font itself is clean, but the Commons SVGs look auto-traced: heavy and lumpy.
- **What it means for us:** our current font already sits here. A linja lipamanka extension means
  a heavier, rounder version of our strokes. Sitelen seli kiwen matters most for the SVG pipeline,
  which already pairs its word glyphs with our syllables.

## C. Brush / calligraphic contrast (1)

Thick and thin strokes, tapered ends, the look of a brush or broad pen.

- **Example and only member:** **linja luka** (specimen by JnpoJuwan, CC0). 1 file.
- **What it means for us:** closest in spirit to a serif face (it has stroke contrast). Useful as a
  reference for where thick and thin parts go in our glyphs.

## D. Low-poly / faceted (1)

Heavy strokes made of straight-edged polygons, with no smooth curves.

- **Example and only member:** **Nishiki-teki** (Umihotaru), public domain. 1 file (`telo sitelen`).
- **What it means for us:** a mechanical style: our strokes can be converted by simplifying
  curves to polylines and widening them. Cheap to produce.

## Licences and extendability

- An "extension" means **our own 100 syllable glyphs drawn to match** a font's style. We copy no
  outlines, so any font can be matched. OFL fonts can also be merged with ours into a combined
  font, but OFL forbids a derivative using a Reserved Font Name: a merged build would need its own
  name (for example "Sitelen Kalama Pona for linja pona").
- OFL (merge possible): linja pona, nasin nanpa, linja lipamanka, sitelen seli kiwen.
- Public domain: Nishiki-teki.
- Font licence not shown on Commons (only the specimen's CC0): linja sike, linja suwi, linja luka.
  Check each upstream before any merged build; style-matched extensions are fine either way.

## Suggested order of extensions

1. linja pona (most used; Group A); 2. nasin nanpa (A, same drawing tuned); 3. sitelen seli kiwen
(pipeline partner); 4. linja lipamanka (B); 5. linja suwi and linja sike (A); 6. linja luka (C);
7. Nishiki-teki (D).

## Other Commons material found

- `Category:Sitelen pona charts` (13 files): word charts, the `Sitelen pona chart proportions.png`
  proportion guide (CC BY 4.0, Echo), useful for the style specs.
- `Category:Toki Pona writing systems` holds only Leko pona (a 3D/block system), not a font.
