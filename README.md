# Sitelen Kalama Pona

A phonetic syllable font for [Toki Pona](https://tokipona.org), the constructed minimalist language.
Each of the 100 Toki Pona syllables has a distinct glyph.

![Sitelen Pona Sound Symbols](Sitelen%20Pona%20Sound%20Symbols.svg)

This repository also contains scripts that use
[Sitelen Seli Kiwen](https://github.com/kreativekorp/sitelen-seli-kiwen)
(by KreativeKorp) to generate composite SVG images for Wikidata/Wikimedia Commons.
That font is not part of this project.

**Styles:** the original hand-drawn font, **Sitelen Kalama Pona Serif** (below) and **Sitelen
Kalama Pona Sans**. In progress: versions drawn to match the Toki Pona fonts on Wikimedia Commons
(see `research/commons-fonts.md`).

![Sitelen Kalama Pona Serif: all 100 syllables](styles/serif/specimen.png)

---

## Download

The font files are in the [`fonts/`](fonts/) directory:

| File | Format | Description |
|------|--------|-------------|
| [`sitelen-kalama-pona.otf`](fonts/sitelen-kalama-pona.otf) | OTF | Sitelen Kalama Pona — desktop use |
| [`sitelen-kalama-pona.woff2`](fonts/sitelen-kalama-pona.woff2) | WOFF2 | Sitelen Kalama Pona — web use |
| [`sitelen-kalama-pona-serif.otf`](fonts/sitelen-kalama-pona-serif.otf) | OTF | Sitelen Kalama Pona Serif — desktop use |
| [`sitelen-kalama-pona-serif.woff2`](fonts/sitelen-kalama-pona-serif.woff2) | WOFF2 | Sitelen Kalama Pona Serif — web use |
| [`sitelen-kalama-pona-sans.otf`](fonts/sitelen-kalama-pona-sans.otf) / [`.woff2`](fonts/sitelen-kalama-pona-sans.woff2) | OTF / WOFF2 | Sitelen Kalama Pona Sans — text sans serif |
| [`sitelen-kalama-pona-linja-pona.otf`](fonts/sitelen-kalama-pona-linja-pona.otf) / [`.woff2`](fonts/sitelen-kalama-pona-linja-pona.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for linja pona — our syllables in the style of [linja pona](https://github.com/janSame/linja-pona) by jan Same & David A. Roberts (not part of that font) |
| [`sitelen-kalama-pona-nasin-nanpa.otf`](fonts/sitelen-kalama-pona-nasin-nanpa.otf) / [`.woff2`](fonts/sitelen-kalama-pona-nasin-nanpa.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for nasin nanpa — our syllables in the style of [nasin nanpa](https://github.com/ETBCOR/nasin-nanpa) by jan Itan (not part of that font) |
| [`sitelen-kalama-pona-sitelen-seli-kiwen.otf`](fonts/sitelen-kalama-pona-sitelen-seli-kiwen.otf) / [`.woff2`](fonts/sitelen-kalama-pona-sitelen-seli-kiwen.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for sitelen seli kiwen — our syllables in the style of [sitelen seli kiwen](https://github.com/kreativekorp/sitelen-seli-kiwen) by Rebecca Bettencourt (KreativeKorp) (not part of that font) |
| [`sitelen-kalama-pona-linja-lipamanka.otf`](fonts/sitelen-kalama-pona-linja-lipamanka.otf) / [`.woff2`](fonts/sitelen-kalama-pona-linja-lipamanka.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for linja lipamanka — our syllables in the style of [linja lipamanka](https://commons.wikimedia.org/wiki/File:Linja_lipamanka_-_akesi.svg) by lipamanka (not part of that font) |
| [`sitelen-kalama-pona-linja-suwi.otf`](fonts/sitelen-kalama-pona-linja-suwi.otf) / [`.woff2`](fonts/sitelen-kalama-pona-linja-suwi.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for linja suwi — our syllables in the style of [linja suwi](https://commons.wikimedia.org/wiki/File:Linja_suwi_specimen.svg) by ijo ana (not part of that font) |
| [`sitelen-kalama-pona-linja-sike.otf`](fonts/sitelen-kalama-pona-linja-sike.otf) / [`.woff2`](fonts/sitelen-kalama-pona-linja-sike.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for linja sike — our syllables in the style of [linja sike](https://commons.wikimedia.org/wiki/File:Linja_sike_specimen.svg) by an author not named on Commons; specimen by JnpoJuwan (not part of that font) |
| [`sitelen-kalama-pona-linja-luka.otf`](fonts/sitelen-kalama-pona-linja-luka.otf) / [`.woff2`](fonts/sitelen-kalama-pona-linja-luka.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for linja luka — our syllables in the style of [linja luka](https://commons.wikimedia.org/wiki/File:Linja_luka_specimen.svg) by author not named on Commons; specimen by JnpoJuwan (not part of that font) |
| [`sitelen-kalama-pona-nishiki-teki.otf`](fonts/sitelen-kalama-pona-nishiki-teki.otf) / [`.woff2`](fonts/sitelen-kalama-pona-nishiki-teki.woff2) | OTF / WOFF2 | Sitelen Kalama Pona for Nishiki-teki — our syllables in the style of [Nishiki-teki](https://commons.wikimedia.org/wiki/File:Nishiki-teki_-_telo_sitelen.svg) by Umihotaru (not part of that font) |
| (original repo) | - | [Sitelen Seli Kiwen](https://github.com/kreativekorp/sitelen-seli-kiwen) |

---

## Installation

### Desktop (OTF)

1. Download [`fonts/sitelen-kalama-pona.otf`](fonts/sitelen-kalama-pona.otf)
2. Double-click the file and choose **Install Font** (macOS/Windows), or copy it to `~/.local/share/fonts/` and run `fc-cache` (Linux)

### Web (WOFF2)

```css
@font-face {
    font-family: 'Sitelen Kalama Pona';
    src: url('sitelen-kalama-pona.woff2') format('woff2');
}
```

---

## Sitelen Kalama Pona

A phonetic abugida covering all 100 Toki Pona syllables. Each glyph is mapped to a Unicode Private Use Area (PUA) codepoint starting at U+E100.

### Codepoint Map

| Codepoint | Syllable | Codepoint | Syllable | Codepoint | Syllable | Codepoint | Syllable | Codepoint | Syllable |
|-----------|----------|-----------|----------|-----------|----------|-----------|----------|-----------|----------|
| U+E100 | a | U+E10A | ma | U+E114 | na | U+E11E | pa | U+E128 | ta |
| U+E101 | an | U+E10B | man | U+E115 | nan | U+E11F | pan | U+E129 | tan |
| U+E102 | e | U+E10C | me | U+E116 | ne | U+E120 | pe | U+E12A | te |
| U+E103 | en | U+E10D | men | U+E117 | nen | U+E121 | pen | U+E12B | ten |
| U+E104 | i | U+E10E | mi | U+E118 | ni | U+E122 | pi | U+E12C | ti |
| U+E105 | in | U+E10F | min | U+E119 | nin | U+E123 | pin | U+E12D | tin |
| U+E106 | o | U+E110 | mo | U+E11A | no | U+E124 | po | U+E12E | to |
| U+E107 | on | U+E111 | mon | U+E11B | non | U+E125 | pon | U+E12F | ton |
| U+E108 | u | U+E112 | mu | U+E11C | nu | U+E126 | pu | U+E130 | tu |
| U+E109 | un | U+E113 | mun | U+E11D | nun | U+E127 | pun | U+E131 | tun |

| Codepoint | Syllable | Codepoint | Syllable | Codepoint | Syllable | Codepoint | Syllable | Codepoint | Syllable |
|-----------|----------|-----------|----------|-----------|----------|-----------|----------|-----------|----------|
| U+E132 | ka | U+E13C | wa | U+E146 | ja | U+E150 | la | U+E15A | sa |
| U+E133 | kan | U+E13D | wan | U+E147 | jan | U+E151 | lan | U+E15B | san |
| U+E134 | ke | U+E13E | we | U+E148 | je | U+E152 | le | U+E15C | se |
| U+E135 | ken | U+E13F | wen | U+E149 | jen | U+E153 | len | U+E15D | sen |
| U+E136 | ki | U+E140 | wi | U+E14A | ji | U+E154 | li | U+E15E | si |
| U+E137 | kin | U+E141 | win | U+E14B | jin | U+E155 | lin | U+E15F | sin |
| U+E138 | ko | U+E142 | wo | U+E14C | jo | U+E156 | lo | U+E160 | so |
| U+E139 | kon | U+E143 | won | U+E14D | jon | U+E157 | lon | U+E161 | son |
| U+E13A | ku | U+E144 | wu | U+E14E | ju | U+E158 | lu | U+E162 | su |
| U+E13B | kun | U+E145 | wun | U+E14F | jun | U+E159 | lun | U+E163 | sun |

---

## Sitelen Seli Kiwen

A logographic font containing word symbols for Toki Pona vocabulary. Created by [KreativeKorp](https://github.com/kreativekorp).

- [Original Repository & Downloads](https://github.com/kreativekorp/sitelen-seli-kiwen)

Individual word glyphs are in [`sitelen_seli_kiwen_svgs/`](sitelen_seli_kiwen_svgs/) as standalone SVG files for use in generating composite SVGs.

---

## Repository Structure

```
fonts/                        Font files (OTF and WOFF2) — Sitelen Kalama Pona only
docs/                         GitHub Pages site
scripts/                      Build and generation scripts
  build_font.py               Rebuild sitelen-kalama-pona.otf from source glyphs
  generate_sitelen_kalama_pona.py  Generate composed SVG images
  batch_generate_svgs.py      Batch-generate SVGs for Wikipedia titles
  extract_sitelen_seli_kiwen.py   Extract word-glyph SVGs from Sitelen Seli Kiwen font
  fetch_wikidata_sparql.py    Fetch Wikidata items with Toki Pona labels via SPARQL
  generate_quickstatements.py Generate QuickStatements to add P18 image claims
data/                         Wikidata/Wikipedia data (CSV/TXT)
sitelen_seli_kiwen_svgs/      Pre-extracted word glyph SVGs from Sitelen Seli Kiwen
uniform_syllables/            Syllable glyph SVGs (100 files)
output/                       Generated composite SVGs, hand-drawn syllables (~10,000 labels)
output_serif/, output_sans/   The same labels with serif / sans syllables (batch_generate_svgs.py --style serif|sans)
assets/cartouche.svg          The cartouche pieces the generator uses
```

### Building from Source

The sitelen-kalama-pona font is built from FontForge glyph files in `..sfdir/`:

```bash
pip install fonttools
python scripts/build_font.py
```

This outputs `fonts/sitelen-kalama-pona.otf` and `fonts/sitelen-kalama-pona.woff2`.

The other styles are built from the stroke skeletons in `styles/skeletons.py` with a "pen" per
style (`scripts/skeleton.py`; method in `research/serif-style.md`):

```bash
pip install -r requirements.txt
python scripts/make_style.py serif "Sitelen Kalama Pona Serif" sitelen-kalama-pona-serif
```

This writes `styles/serif/glyphs/`, `styles/serif/specimen.png` and `fonts/sitelen-kalama-pona-serif.otf/.woff2`.

To re-extract the Sitelen Seli Kiwen word glyphs into `sitelen_seli_kiwen_svgs/`, download
the font from [kreativekorp/sitelen-seli-kiwen](https://github.com/kreativekorp/sitelen-seli-kiwen)
and run:

```bash
pip install fonttools uharfbuzz
python scripts/extract_sitelen_seli_kiwen.py
```

---

## License

The Sitelen Kalama Pona font is released under the
[SIL Open Font License 1.1](LICENSE) (OFL-1.1).
You are free to use, study, modify, and redistribute it, including
embedding it in documents or software, as long as the font is not sold
standalone. See [LICENSE](LICENSE) for full terms.

The word-glyph SVGs in `sitelen_seli_kiwen_svgs/` are derived from
[Sitelen Seli Kiwen](https://github.com/kreativekorp/sitelen-seli-kiwen)
by KreativeKorp and are subject to that project's license.

