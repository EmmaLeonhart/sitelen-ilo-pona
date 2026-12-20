# sitelen-ilo-pona (Sitelen Kalama Pona)

## Skills

Workflow behaviors live as skills in `.claude/skills/` (auto-discovered by Claude Code):
`emergency-stop`, `cron-is-local`, `autonomous-loop`, `queue-driven-workflow`,
`research-practice`, `writing-style`, `cleanvibe-update-check`, `browser-persistence`, `needs-user`, `session-procedures`. They are vendored into this repo and kept
current by the `cleanvibe-update-check` skill.

**Web pages:** when a fetch fails or a task needs a website, follow `browser-persistence`: open
it in Claude in Chrome before giving up, try different approaches before stopping, and hand a
step to the user by leaving its tab open (say which window) instead of closing it.

- **Last cleanvibe update check:** `never`
- **Updates source:** <https://cleanvibe.emmaleonhart.com/updates.md>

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

## Long command series run in strict order
When the user gives a long series of commands, treat it as a long series of commands to be
executed in relatively STRICT ORDER, one after another, EVEN IF the order seems not to make
sense or seems inefficient. The sequencing is intentional — the user organizes the steps so
states change in the order they want. Do not reorder, merge, or skip steps.

## Not-done taxonomy (never "deliberately deferred")
When work is NOT done, tag it with exactly ONE of: **NEEDS-DECISION** (name the decision +
who decides), **BLOCKED-ON-USER-ACTION** (a real-world action only the user can take — name
it), **BLOCKED-ON-EXTERNAL** (CI / a remote / a third party / another session's unpushed
commit — name it + the unblock signal), **NEEDS-INVESTIGATION** (not understood yet — a
to-do for the next tick, never a resting place), **UNSAFE-TO-GUESS** (could cause damage —
name the risk + what makes it safe), or **OUT-OF-SCOPE** (another repo's job — name it).
LOAD-BEARING DEFAULT: if it fits none of these with a specifically-named blocker, it is NOT
deferred — DO IT NOW. Bare "deliberately not done" / "blocked on <person>" is banned.

# currentDate
Today's date is 2026-12-20.
