#  — Devlog

**This file is where "done" lives.** `queue.md` is delete-only: when a queue
item is finished, the item is **deleted from `queue.md`** and a dated entry
is **appended here**, in the same commit as the work, then pushed. Never
tick a box in place — a checked box left in `queue.md` is the failure mode
this file exists to prevent.

Also record releases (tag + a one-line note), notable milestones, and
anything else worth a chronological trail. Newest entries at the bottom.

This is the **same convention as the cleanvibe repo's own `devlog.md`** —
every cleanvibe-scaffolded project gets one for the same reason.

See the `queue-driven-workflow` skill (`.claude/skills/queue-driven-workflow/SKILL.md`) and `queue.md`'s preamble.

---

## History before cleanvibe (backfilled from git log)

- **2026-01-07 to 01-08** — Syllable glyphs extracted from "Sitelen Pona Sound Symbols.svg" into one SVG per syllable; nasal (-n) variants and consonant series vectorized (`uniform_syllables/`).
- **2026-01-08 to 01-11** — Toki Pona Wikipedia / Wikidata coverage work: QuickStatements for Unicode code points, new Wikidata items (14 words, 11 orphan articles, 616 rare words and ligatures), P18 images, P1268, P11250 and en.wiktionary sitelinks.
- **2026-02-07** — The font drawn in FontForge (`..sfdir/`), all 100 glyphs; repo cleanup; 540 Sitelen Seli Kiwen word SVGs extracted; composite SVG generator with cartouches; batch SVGs for Wikidata labels and tok.wikipedia articles; first downloadable OTF/WOFF2.
- **2026-02-20 to 02-21** — Reorganized as a font-first repo (README, OFL license); weekly GitHub Actions pipeline from Wikidata; landing page, gallery and GitHub Pages; Sitelen Seli Kiwen credited and linked instead of shipped; output prefix renamed to "sitelen ilo pona".
- **2026-06-06** — CI opted into Node 24. **2026-06-25** — styled 404 page.
- Since then the weekly bot has regenerated `output/` each week.

## 2026-12-20 — cleanvibe onboarding started

Onboarded with `cleanvibe clone` (cleanvibe v2.0.36). This is an
**existing repository**, so the very first onboarding task is to **backfill
the rest of this devlog from `git log`** (tagged releases, milestone
commits, merged feature branches). After that, every finished queue item
appends a new dated entry here.

## 2026-12-20 — Project recorded; font-styles plan

Committed the cleanvibe scaffold. Emma set the goal: a serif ("Times New Roman"-like) version
of Sitelen Kalama Pona and extensions matching each Toki Pona font on Wikimedia Commons; planned
into `queue.md`. Filled CLAUDE.md's description and architecture, backfilled this devlog, and
added the goal to README.

## 2026-12-20 — Commons font survey

Wrote `research/commons-fonts.md`: 9 sitelen pona fonts on Commons in 4 style groups (geometric
monoline 4, hand-drawn 3 incl. ours, brush contrast 1, low-poly 1), none serif. Licences recorded
(4 OFL, 1 PD, 3 unstated). Extensions will be style-matched drawings, not copied outlines.

## 2026-12-20 — Serif style spec

Wrote `research/serif-style.md`: the glyphs are a featural abugida (consonant shape x vowel
treatment: a full, e flat bar, i dot, o ring, u cup, -n tilde). Decided to build the serif face
from stroke skeletons expanded with a broad-nib pen (W 88, t 26, nib 10 degrees), so the same
skeletons serve every later style. Proportional widths. Added `scripts/render_glyph_sheet.py`
and `research/current-glyph-sheet.png`.

## 2026-12-20 — Skeleton + pen pipeline

`scripts/skeleton.py` (serif broad-nib, mono, square pens; stroke expansion merged with
skia-pathops), `scripts/build_style_font.py` (SVGs to OTF/WOFF2, PUA U+E100, proportional widths),
`scripts/make_style.py` (one command per style), `styles/skeletons.py` (empty, to be drawn).
Tested: four sample glyphs in all three pens; a test OTF renders correctly with FreeType.

## 2026-12-20 — Serif vowel row

Skeletons for xa/xe/xi/xo/xu (+ -n forms) in `styles/skeletons.py`, rendered with the serif pen.
Added bevel joins, horizontal serifs on slanted stems, lighter ring; set weight to Times regular
(stem ~85, hairline ~33). Partial font: `fonts/sitelen-kalama-pona-serif.otf` (10 glyphs).

## 2026-12-20 — All 100 serif glyphs

The consonant rows are built from 9 cores (the i forms, 400 high) plus the shared vowel parts read
off the current glyphs: a = arch on the left, e = top bar, i = dot, o = ring, u = cup on the left,
-n = tilde. `styles/skeletons.py` now covers all 100; `fonts/sitelen-kalama-pona-serif.otf` has
100 glyphs. Fixed k so its feet take flat serifs.

## 2026-12-20 — Sitelen Kalama Pona Serif published

`fonts/sitelen-kalama-pona-serif.otf` / `.woff2` (100 glyphs, PUA U+E100-E163) added to the README
download table and build notes, and as a card with the specimen on the landing page. Checked by
typing all 100 code points with the OTF (`styles/serif/otf-test.png`).

## 2026-12-20 — Per-font extensions planned

Queued 8 extensions from `research/commons-fonts.md`, in its suggested order: linja pona, nasin
nanpa, sitelen seli kiwen, linja lipamanka, linja suwi, linja sike, linja luka, Nishiki-teki.

## 2026-12-20 — Extension: Sitelen Kalama Pona for linja pona

Measured linja pona from its Commons SVGs (`Linja pona - ku.svg`, logo): monoline, flat ends,
sharp corners, stroke ~7% of glyph height. Added `MonoPen` and the `linja-pona` style (width 60,
flat caps); built `fonts/sitelen-kalama-pona-linja-pona.otf/.woff2`; README and landing page,
credited to jan Same & David A. Roberts.

## 2026-12-20 — Extension: Sitelen Kalama Pona for nasin nanpa

Measured from `Nasin nanpa - akesi.svg`: monoline ~11% of glyph height, round caps and dots. Style `nasin-nanpa` (MonoPen width 80, round caps); built `fonts/sitelen-kalama-pona-nasin-nanpa.otf/.woff2`; README and landing page, credited to jan Itan.

## 2026-12-20 — Extension: Sitelen Kalama Pona for sitelen seli kiwen

Measured from the font's own glyphs in `sitelen_seli_kiwen_svgs/` (not the traced Commons SVGs): monoline ~10.5% of glyph height, round ends, slight irregularity. Added a smooth, repeatable wobble option to MonoPen; style `sitelen-seli-kiwen` (width 74, wobble 9, width jitter 14%); built the OTF/WOFF2; README and landing page, credited to Rebecca Bettencourt (KreativeKorp).

## 2026-12-20 — Extension: Sitelen Kalama Pona for linja lipamanka

From `Linja lipamanka - akesi.svg` on Commons: bold rounded strokes, round ends, soft irregularity. Style `linja-lipamanka` (MonoPen width 100, wobble 4); first try at width 84 looked too close to the seli kiwen version, so made heavier. Built the OTF/WOFF2; README and landing page, credited to lipamanka.

## 2026-12-20 — Extension: Sitelen Kalama Pona for linja suwi

From `Linja suwi specimen.svg` and the glyph repertoire on Commons: soft rounded monoline. Style `linja-suwi` (MonoPen width 58). Added round joins for round-ended pens and rebuilt nasin nanpa, seli kiwen and lipamanka with them. The font's own licence is not stated on Commons; this is a style-matched drawing with no copied outlines, so it does not depend on it. Credited to ijo ana.

## 2026-12-20 — Extension: Sitelen Kalama Pona for linja sike

From `Linja sike specimen.svg` on Commons: rounded geometric monoline. Style `linja-sike` (MonoPen width 68, round ends and joins). The font's author and licence are not stated on Commons (only the specimen's maker, JnpoJuwan, CC0); the page says so rather than guessing.

## 2026-12-20 — Extension: Sitelen Kalama Pona for linja luka

From `Linja luka specimen.svg` on Commons: brush contrast. Added `BrushPen` (broad nib W 92, t 12, angle 35 degrees, round ends, wobble 6, width jitter 18%); first try was too even, so strengthened. Author and licence not stated on Commons; style-matched drawing.

## 2026-12-20 — Extension: Sitelen Kalama Pona for Nishiki-teki

From `Nishiki-teki - telo sitelen.svg` on Commons (public domain): heavy low-poly strokes. Style `nishiki-teki` (SquarePen width 105, facets every 90 units; 55 was too fine to see). Built the OTF/WOFF2; README and landing page, credited to Umihotaru.

## 2026-12-20 — CI: SVG pipeline no longer runs on every push

Every "Generate Sitelen SVGs" run from 09:28 UTC on failed with Wikidata HTTP 429: each push
starts a ~10,000-label fetch, and this session pushed a dozen times in minutes. The push trigger
now has a paths filter (only the pipeline's scripts, glyph folders and the workflow) and a
concurrency group that cancels a superseded run. The weekly schedule is unchanged (Saturday
17:00 BCDT).

## 2026-12-20 — p-t-k redrawn as a featural series

Emma: p, t, k are one series on a C-like frame (t bare frame, p frame + tick, k = round c with a
chevron on its back, "a C combined with a K", not an X); j-w is a series too. Redrew `ptk()` in
`styles/skeletons.py`: arch flows into the top bar in pa/ta, one curled bar in pe/te, the arch /
bar / cup replace a chevron arm in ka/ke/ku. Rebuilt the serif font and all 8 extensions (they
share the skeletons). Added `scripts/render_compare.py` (original vs style, side by side).
Decision recorded in CLAUDE.md: Wikidata SVGs stay hand-drawn.

## 2026-12-20 — j-w redrawn as a series

`jw()` in `styles/skeletons.py`: ja/wa arch flows into the first cup's arm; je/we one curled bar
with the cups below and the stem from the bar; ju/wu one big U whose right arm is the stem, with
a short inner hook at the top (wu wider and flatter). All styles rebuilt; comparison in
`styles/serif/compare-jw.png`.

## 2026-12-20 — m, n, l, s checked against the originals

Two structural misses fixed: in ma/na the tall arch now reaches over and comes down onto the core
(onto m's middle stem, onto the top of n's arch), and every e form now has the curled bar (the e
feature, as in pe/te). la, sa and the u forms already matched. All styles rebuilt; comparison in
`styles/serif/compare-mnls.png`.

## 2026-12-20 — Sitelen Kalama Pona Sans

Emma asked for serif, sans serif and handwritten. Her question on whether the linja pona version
could be the sans went unanswered, so I made the call: a dedicated sans, kept separate so each can
change on its own. `SansPen` (slight contrast W 26 / t 62, flat ends, no serifs); built
`fonts/sitelen-kalama-pona-sans.otf/.woff2`; README and landing page.

## 2026-12-20 — Style option for the Wikidata SVG generator; cartouche bug found

Added `make_square_syllables.py` and a `--style` option to the generator and batch script
(default output verified byte-identical). Found that `Jan_Sinpo_We_(Jimbo_Wales_in_Sitelen_Pona).svg`,
the cartouche template, was deleted from the repo on 2026-02-20/21; since then every label with a
name fails (this morning: 904 succeeded, 2,090 failed). Not restored, since Emma deleted it
herself; recorded as NE-1.

## 2026-12-20 — Our own cartouche; serif and sans Wikidata sets

NE-1 went unanswered, so I took its default: `assets/cartouche.svg`, drawn for this project (rounded
ends, one top/bottom bar section per syllable, same proportions as the removed template). Nothing
of the deleted Jan Sinpo We file was restored or fetched. With it every label generates again
(2,994 of 2,994 locally, against 904 in this morning's CI run). Generated `output_serif/` (47 MB)
and `output_sans/` (44 MB); `styles/wikidata-styles-sample.png` shows all three. The weekly
workflow doesn't build the styled sets yet: that edit waits on Emma's yes (needs file).

## 2026-12-20 — All three Wikidata sets regenerated from the current list

The push with the cartouche fix didn't start the SVG workflow: it changed about 6,000 files, and
GitHub checks path filters against only the first 300. So I ran the pipeline's own local steps
(batch, QuickStatements, gallery) on the committed 9,989-label list: hand-drawn 9,989 of 9,989;
serif and sans 9,988 each (one very long label goes past Windows' path limit with the longer file
name). The serif and sans sets made earlier had used a stale 2,994-label list. Repo pack is now
138 MB. Untracked `scripts/__pycache__`.

## 2026-12-20 — Weekly workflow builds all three Wikidata sets

With Emma's yes (NE-2), `generate-svgs.yml` also runs `batch_generate_svgs.py --style serif` and
`--style sans` and commits `output_serif/` and `output_sans/`. First run: success, 9,990 of 9,990
labels in each set. Rename of the existing output asked as NE-4 (which naming she means).

## 2027-01-01 — Hand-drawn set renamed to "handwritten"

NE-4 went unanswered, so I took its default: `output/` files are now `sitelen ilo pona handwritten -
<label>.svg`, to match the serif and sans names. All 19,570 files (SVGs and sidecars) are pure renames.
Generator, gallery, QuickStatements and index updated to the new name. QuickStatements was rewritten
from the workflow's version, not regenerated on Windows, where case-insensitive file checks add 14
wrong lines. The commit carries [skip ci], so it starts no workflow run.

## 2027-01-01 — No '#' in the SVG names

Commons titles can't contain '#'. The generator and QuickStatements script now drop it, and the
8 affected SVGs in each set (with sidecars) are renamed, as pure renames with no collisions.
