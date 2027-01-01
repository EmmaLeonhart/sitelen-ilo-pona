# Handoff (session f47e3e22, ended 2027-01-01 ~10:50 BCDT, worker finished: queue empty)

## What this session did
- Renamed the hand-drawn set to `sitelen ilo pona handwritten - <label>.svg` and dropped `#` from
  names in all three sets, ahead of Emma's Commons upload. Generator, gallery, QuickStatements and
  indexes follow the new names.
- Updated to cleanvibe 2.0.39. The role question got no answer in an hour, so `.claude/ROLE` is `worker`.

## Running or half done
Nothing is running. The queue is empty.

## Next session first
Run `python .claude/scripts/needs.py ask`: what waits on Emma is there, the upload first.

## Firm things learned
- Styled glyphs: skeletons in `styles/skeletons.py`, pens in `scripts/skeleton.py`.
  - Build a style: `python scripts/make_style.py <style> "<Family>" <stem>`.
  - Compare against the originals: `python scripts/render_compare.py <style> out.png <rows> [--all]`.
  - Square glyphs for the generator: `python scripts/make_square_syllables.py <style>`.
- GitHub evaluates path filters against only the first 300 changed files. A push that changes
  thousands of files will not trigger the SVG workflow even when the generator changed.
- On Windows, one very long label goes past the path-length limit in the serif and sans sets.
  CI on Linux has no such problem. This clone has `git config core.longpaths true` so it can pull them.
- `scratch/` and `__pycache__/` are gitignored.
- The output folders also hold SVGs from older labels. The current files are the ones listed in
  `data/output_index.json`, `data/output_index_serif.json` and `data/output_index_sans.json`.
- Don't regenerate `data/quickstatements.txt` on Windows: file checks ignore case there and add 14
  wrong lines. The workflow (Linux) gets it right.
- Commits that touch the generator scripts start the SVG workflow unless they carry `[skip ci]`.
