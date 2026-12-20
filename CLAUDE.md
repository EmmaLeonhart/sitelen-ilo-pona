# sitelen-ilo-pona (Sitelen Kalama Pona)

## Project Description
Emma Leonhart's **Sitelen Kalama Pona**: a phonetic syllable font for Toki Pona. Each of the
100 syllables (consonants '', m, n, p, t, k, w, j, l, s × vowels a, an, e, en, i, in, o, on,
u, un) has its own glyph. The repo also generates "sitelen ilo pona" SVGs for Wikidata /
Wikimedia Commons: Toki Pona labels written with word glyphs from Sitelen Seli Kiwen (by
KreativeKorp, not part of this project: always link and credit it, never present it as ours)
plus our syllable glyphs for names inside cartouches.

**Current goal (Emma, 2026-12-20):** more styles of the syllable font. The existing glyphs are
handwritten-looking. Make (1) a typeset serif version, "more like Times New Roman", and (2) for
each Toki Pona font on Wikimedia Commons, an extension: our 100 syllables drawn in that font's
style. See `queue.md`.

The Wikidata / Commons SVGs keep the original hand-drawn style in `output/`; serif and sans
versions are generated beside them in `output_serif/` and `output_sans/` (Emma, 2026-12-20: "all
of the stuff that we've made so far stays, but we'll be generating a serif and a sans serif and a
handwritten"). The cartouche is our own drawing, `assets/cartouche.svg`.

## Architecture and Conventions
- `..sfdir/` — the font's FontForge glyph sources (`<syllable>.sitelen_kalama_pona.glyph`,
  1000-unit em, ascent 800 / descent 200). This is the master for the current style.
- `scripts/build_font.py` — builds `fonts/sitelen-kalama-pona.otf` and `.woff2` with fontTools;
  syllables map to the Private Use Area from U+E100 in consonant-major order.
- `uniform_syllables/` — one square SVG per syllable (`sitelen kalama pona - <syl>.svg`), used by
  the SVG generator; `scripts/overwrite_svgs_from_font.py` refreshes them from the font.
- `sitelen_seli_kiwen_svgs/` — word glyphs extracted from Sitelen Seli Kiwen.
- `scripts/generate_sitelen_kalama_pona.py` composes one phrase; `batch_generate_svgs.py` and
  `.github/workflows/generate-svgs.yml` regenerate `output/` weekly from Wikidata tok labels
  (bot commits "Auto-generate sitelen SVGs from Wikidata [skip ci]").
- `index.html`, `gallery.html`, `404.html` — the GitHub Pages site.
- New font styles go under `styles/<style>/glyphs/` (100 SVGs named like `uniform_syllables/`).

## Repository name
Create the GitHub repository as *Publishing* says, named `sitelen-ilo-pona`:
the folder name, which the user chose. Keep it; do not replace it with a
longer descriptive name.

## This project's own rules
_Rules, conventions and constraints for this project only go here, not in
`.claude/cleanvibe/RULES.md`: cleanvibe replaces that file whole when it updates._

## The rules cleanvibe ships
How every cleanvibe project works, from chat mode to the work loop. Kept in
their own file so updates never overwrite this one:

@.claude/cleanvibe/RULES.md

## Skills
- **Last cleanvibe update check:** `2026-12-20`
- **Updates source:** <https://cleanvibe.emmaleonhart.com/updates.md>

# currentDate
Today's date is 2026-12-20.
