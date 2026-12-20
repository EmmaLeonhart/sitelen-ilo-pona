# Needs you

## NE-1: Cartouche template missing: 2,090 of 2,994 Wikidata SVGs fail
- **kind:** decision
- **do:** Say how the generator should get its cartouche shapes
- **blocks:** Every name label in the weekly Wikidata SVG run (since 2026-02-21), and the serif/sans Wikidata sets
- **where:** scripts/generate_sitelen_kalama_pona.py (CARTOUCHE_SVG); you deleted Jan_Sinpo_We_(Jimbo_Wales_in_Sitelen_Pona).svg from the repo on 2026-02-20 and 02-21
- **raised:** 2026-12-20
- **status:** done 2026-12-20
- **needs:** attention
- **question:** You deleted the Jan Sinpo We cartouche file from the repo in February, and since then the weekly run fails on every name (2,090 of 2,994 this morning). Should the generator download that cartouche from Commons each run without storing it in the repo, or should I draw our own cartouche brackets instead?
- **default:** Draw our own cartouche brackets (nothing of anyone else's stored or fetched)

## NE-2: Add serif/sans runs to the weekly Wikidata workflow
- **kind:** decision
- **do:** Say yes (or no) to this workflow edit
- **blocks:** Weekly regeneration of output_serif/ and output_sans/ (they are generated once, locally, for now)
- **where:** .github/workflows/generate-svgs.yml
- **raised:** 2026-12-20
- **status:** open
- **needs:** attention
- **question:** May I add two steps to the weekly Wikidata workflow, 'python scripts/batch_generate_svgs.py --style serif' and the same with '--style sans', and have the bot commit output_serif/ and output_sans/ along with output/?
- **default:** Leave the workflow as it is until you say yes
