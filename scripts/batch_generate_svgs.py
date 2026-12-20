"""
Batch generate sitelen ilo pona SVGs for all toki pona Wikipedia titles.

Reads wikidata_tok_labels.csv (qid, label, tok_title) and runs
generate_sitelen_kalama_pona.generate() for each one.

Usage:
    python batch_generate_svgs.py
"""

import csv
import json
import sys
from pathlib import Path

import generate_sitelen_kalama_pona as gen
from generate_sitelen_kalama_pona import generate

SCRIPT_DIR = Path(__file__).parent
ROOT_DIR = SCRIPT_DIR.parent


def main():
    # --style serif|sans: syllables in that style, output to output_<style>/ (default: hand-drawn)
    style = sys.argv[sys.argv.index('--style') + 1] if '--style' in sys.argv else None
    gen.set_style(style)
    csv_file = ROOT_DIR / 'data' / 'wikidata_tok_labels.csv'
    if not csv_file.exists():
        print(f'Missing {csv_file} - run fetch_wikidata_sparql.py first',
              file=sys.stderr)
        sys.exit(1)

    rows = []
    with open(csv_file, encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            rows.append({
                'qid': row['qid'],
                'label': row['label'],
                'tok_title': row.get('tok_title', ''),
            })

    print(f'Generating SVGs for {len(rows)} titles...\n')

    success = 0
    failed = []
    index = {}  # filename -> {qid, tok_title}

    for i, row in enumerate(rows, 1):
        label, qid, tok_title = row['label'], row['qid'], row['tok_title']
        print(f'[{i}/{len(rows)}] {label}')
        try:
            output_path = generate(label)
            if output_path:
                index[output_path.name] = {'qid': qid, 'tok_title': tok_title}
            success += 1
        except Exception as exc:
            print(f'  ERROR: {exc}')
            failed.append((label, str(exc)))
        print()

    index_path = ROOT_DIR / 'data' / (f'output_index_{style}.json' if style else 'output_index.json')
    with open(index_path, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=None)
    print(f'Wrote {index_path} ({len(index)} entries)')

    print(f'\nDone! {success} succeeded, {len(failed)} failed.')
    if failed:
        print('\nFailed titles:')
        for title, err in failed:
            print(f'  {title}: {err}')


if __name__ == '__main__':
    main()
