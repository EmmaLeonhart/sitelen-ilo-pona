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

1. **Extension: Sitelen Kalama Pona for linja pona.** Group A geometric monoline; measure stroke width and corner rounding from `Linja pona - *.svg` on Commons; mono pen. Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `linja-pona`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-linja-pona.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for linja pona" (no Reserved Font Name use); credit the original font and author.
2. **Extension: Sitelen Kalama Pona for nasin nanpa.** Group A; heavier monoline with round caps (see `Nasin nanpa - akesi.svg`); mono pen at its weight. Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `nasin-nanpa`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-nasin-nanpa.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for nasin nanpa" (no Reserved Font Name use); credit the original font and author.
3. **Extension: Sitelen Kalama Pona for sitelen seli kiwen.** Group B as uploaded / monoline in the real font; match the clean font (KreativeKorp repo) rather than the traced Commons SVGs; partner of the Wikidata SVG pipeline. Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `sitelen-seli-kiwen`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-sitelen-seli-kiwen.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for sitelen seli kiwen" (no Reserved Font Name use); credit the original font and author.
4. **Extension: Sitelen Kalama Pona for linja lipamanka.** Group B: bold, rounded, slightly irregular; mono pen plus a small seeded wobble on the skeleton. Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `linja-lipamanka`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-linja-lipamanka.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for linja lipamanka" (no Reserved Font Name use); credit the original font and author.
5. **Extension: Sitelen Kalama Pona for linja suwi.** Group A: soft rounded monoline; check the font licence upstream before any merged build. Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `linja-suwi`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-linja-suwi.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for linja suwi" (no Reserved Font Name use); credit the original font and author.
6. **Extension: Sitelen Kalama Pona for linja sike.** Group A: rounded monoline, slightly heavier; check the licence upstream. Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `linja-sike`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-linja-sike.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for linja sike" (no Reserved Font Name use); credit the original font and author.
7. **Extension: Sitelen Kalama Pona for linja luka.** Group C: brush contrast with tapered ends; a new brush pen (width by direction, taper tag at free ends). Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `linja-luka`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-linja-luka.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for linja luka" (no Reserved Font Name use); credit the original font and author.
8. **Extension: Sitelen Kalama Pona for Nishiki-teki.** Group D: low-poly; the square pen with faceted curves (public domain). Look at 3+ of its glyphs on Commons, set pen parameters (and skeleton tweaks if needed) in a new style `nishiki-teki`, run `make_style.py`, compare our specimen beside its glyphs, then add `fonts/sitelen-kalama-pona-nishiki-teki.otf/.woff2` to README and the landing page. Name it "Sitelen Kalama Pona for Nishiki-teki" (no Reserved Font Name use); credit the original font and author.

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
