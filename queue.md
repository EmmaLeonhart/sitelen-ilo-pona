#  — Work Queue

**This file is a queue of *concrete, executable steps*, not a state snapshot.** It lists what is being worked on right now. Finished work lives in `devlog.md` (a dated entry) and `git log`; longer-horizon, *abstract* work lives in `todo.md` and gets decomposed into items here when it's ready to execute. **When an item is done, delete it from this file AND append a dated entry to `devlog.md` in the same commit, then push.** Do not add checkmarks, "done" markers, or status indicators in place. If an item is still here, it is not done.

**Why this file exists:** when a planning step (formal planning mode or just "think before doing") produces a plan, that plan is written here BEFORE execution starts. That way an interrupted session can pick up from the queue rather than from chat context that may be gone.

The purpose of this file is also to bound scope. If a task is not in this queue, it is not in scope for the current session. New ideas go at the bottom of the queue (or to `todo.md` if they are longer-term / architectural), not silently into whatever is being worked on.

See the `queue-driven-workflow` skill (`.claude/skills/queue-driven-workflow/SKILL.md`) for how this file, planning mode, and the task tool stay in sync.

**Three-cron playbook.** Extensive work runs under three local `CronCreate` jobs — **work-loop at :03** (the engine that drains `queue.md` and refills it from `todo.md`), **auto-flush at :15** (commit/push backstop), and **status-report at :42** (heartbeat). On a fresh session they are **started** as the opening step (bootstrap step 1 below); on a mid-session **large-scale re-fill** of this queue the FIRST item worked is instead to **kill** the already-running crons. Either way the **last two items are always pinned at the tail** — ensure the three crons are running, then run an end-of-session summary (see the `## Always last` section below and the `autonomous-loop` skill (`.claude/skills/autonomous-loop/SKILL.md`)). Entering planning mode also disables the crons; their restart lives at the end of the queue.

---

## Always last` section below and the `autonomous-loop` skill (`.claude/skills/autonomous-loop/SKILL.md`)). Entering planning mode also disables the crons; their restart lives at the end of the queue.

---

## Active — Sitelen Kalama Pona in more font styles

Goal (Emma, 2026-12-20): new versions of the 100-syllable Sitelen Kalama Pona font. (1) A typeset, serif version, "more like Times New Roman", less handwritten. (2) An extension for each Toki Pona font on Wikimedia Commons: our syllable glyphs drawn in that font's style, so they work alongside it.

1. **Build the skeleton + pen pipeline** (see `research/serif-style.md`). `scripts/skeleton.py`: a skeleton format (strokes as lines/cubics in the 1000 em, end tags serif/ball/taper/join, shared parts dot/ring/tilde/cup/bar); pens (broad-nib serif, constant round, polyline square); stroke expansion + union (skia-pathops) to SVG glyphs in `styles/<style>/glyphs/<syl>.svg`. `scripts/build_style_font.py`: folder of 100 SVGs to OTF + WOFF2, same PUA mapping, proportional widths, plus a specimen sheet via `scripts/render_glyph_sheet.py`. Test on 2 or 3 sample skeletons.
2. **Draw the serif glyphs, vowels first.** Write skeletons for the 10 vowel-only syllables (a, an, e, en, i, in, o, on, u, un) and render them with the serif pen into `styles/serif/glyphs/`. Render a specimen and check it against the spec.
3. **Draw the remaining 90 serif glyphs.** One consonant row at a time (m, n, p, t, k, w, j, l, s); render the specimen after each row.
4. **Build and publish the serif font.** Run the pipeline, put `sitelen-kalama-pona-serif.otf/.woff2` in `fonts/`, add it to README's download table and the landing page (`index.html`).
5. **Plan the per-font extensions.** From the survey, take every extendable font and add one queue item per font here: "Draw the 100 syllables in <font>'s style and build `<font>` extension", ordered by how widely used the font is.

---

## Always last — restart the three crons and summarize

**These two items stay pinned to the tail of the queue at all times** — below every bootstrap step and below every real work item. They are the closing half of the three-cron lifecycle described in the `autonomous-loop` skill (`.claude/skills/autonomous-loop/SKILL.md`): the crons are **started** at the beginning of extensive work (a fresh session starts them as the opening item; a mid-session large-scale re-fill instead kills the already-running crons as its first item, and planning mode disables them), and these are always the LAST two, after everything else — they bring them back and sign off:

A. **Ensure the three crons are running** — start them if this session never did, restart them if a planning burst / queue re-fill killed them: work-loop (`3 * * * *`), auto-flush (`15 * * * *`), status-report (`42 * * * *`).
B. **Run the status-report action once more, independently** — an end-of-session summary of everything that happened this session.

(During first-session bootstrap these simply sit here at the bottom; they become load-bearing the moment the queue is filled with a large batch of created tasks.)

---

## Pointers

- Long-horizon backlog (abstract goals, source of future queue items): `todo.md`.
- Completed work (chronological, with releases): `devlog.md`.
- Narrative history: `git log`.
