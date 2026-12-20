# Needs you

## NE-1: Cartouche template missing: 2,090 of 2,994 Wikidata SVGs fail
- **kind:** decision
- **do:** Say how the generator should get its cartouche shapes
- **blocks:** Every name label in the weekly Wikidata SVG run (since 2026-02-21), and the serif/sans Wikidata sets
- **where:** scripts/generate_sitelen_kalama_pona.py (CARTOUCHE_SVG); you deleted Jan_Sinpo_We_(Jimbo_Wales_in_Sitelen_Pona).svg from the repo on 2026-02-20 and 02-21
- **raised:** 2026-12-20
- **status:** open
- **needs:** attention
- **question:** You deleted the Jan Sinpo We cartouche file from the repo in February, and since then the weekly run fails on every name (2,090 of 2,994 this morning). Should the generator download that cartouche from Commons each run without storing it in the repo, or should I draw our own cartouche brackets instead?
- **default:** Draw our own cartouche brackets (nothing of anyone else's stored or fetched)
