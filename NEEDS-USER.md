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
- **status:** done 2026-12-20
- **needs:** attention
- **question:** May I add two steps to the weekly Wikidata workflow, 'python scripts/batch_generate_svgs.py --style serif' and the same with '--style sans', and have the bot commit output_serif/ and output_sans/ along with output/?
- **default:** Leave the workflow as it is until you say yes

## NE-3: January 1: Emma's big upload of the generated items
- **kind:** action
- **do:** Upload the items we made, signed into the right account
- **blocks:** Getting the generated SVGs (and fonts) onto Commons
- **where:** output/, output_serif/, output_sans/ (each SVG has a .wiki.txt description sidecar); she is signed into the wrong account until then
- **raised:** 2026-12-20
- **status:** open
- **needs:** body
- **notes:** Emma via pc-manager, 2026-12-20: 'I am planning on doing a massive upload of the items we made. But on January 1, since I am currently signed into the wrong account to do this uploading.'
- **checked 2027-01-01:** Today's labels give 9,523 files per set. Files not listed in data/output_index*.json are leftovers from older labels (262 hand-drawn, 192 serif, 192 sans): leave them out. 8 names per set contain '#', which Commons titles don't allow; those need renaming first. No name is over Commons' 240-byte limit.

## NE-4: Rename the existing Wikidata output files
- **kind:** decision
- **do:** Say which naming you want for the existing output/ files
- **blocks:** Renaming output/ (permission given 2026-12-20)
- **where:** output/ (hand-drawn set, files named 'sitelen ilo pona - <label>.svg')
- **raised:** 2026-12-20
- **status:** done 2027-01-01
- **needs:** attention
- **question:** You gave me permission to rename the existing output files. Do you want the hand-drawn set to say its style in the name (for example 'sitelen ilo pona handwritten - jan sewi, amatelasu.svg', to match the serif and sans sets), or do you want names that spell out what the sentence says (for example 'sitelen ilo pona - jan sewi Amatelasu (deity Amaterasu).svg')?
- **default:** Add 'handwritten' to the hand-drawn names, to match the serif and sans sets
- **notes:** Emma, 2026-12-20: 'for the existing output, I give you the permission to rename all of it to ones that emphasize the serif, or to ones that make it clear what the sentence is, basically.'

## NE-5: Role of this project: servant, worker or manager
- **kind:** decision
- **do:** Say which role this project has
- **blocks:** Nothing; with no answer it becomes a worker within the hour
- **where:** .claude/ROLE
- **raised:** 2027-01-01
- **status:** open
- **needs:** attention
- **question:** Is sitelen-ilo-pona a servant (does nothing until told), a worker (does a job you gave it) or a manager (watches over something)? I think it is a worker, because you gave it the font styles and the Wikidata SVG sets to make.
- **default:** worker

## NE-6: QuickStatements file leaves out every label with a name
- **kind:** decision
- **do:** Say whether names should get image statements too
- **blocks:** Image (P18) statements for up to 7,118 of 9,990 labels
- **where:** scripts/generate_quickstatements.py, data/quickstatements.txt
- **raised:** 2027-01-01
- **status:** open
- **needs:** attention
- **question:** The QuickStatements file only adds images for 2,858 of the 9,990 Toki Pona labels, because the script never finds the files for labels with a name in them (such as 'jan sewi Amatelasu'). Do you want me to fix it so names get image statements too?
- **default:** Leave the file as it is; nothing is submitted either way
