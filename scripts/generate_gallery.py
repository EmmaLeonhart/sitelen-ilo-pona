"""
Generate a gallery HTML page for the Wikidata-generated sitelen ilo pona SVGs.

Produces gallery.html with a searchable grid of all output/ SVGs.
"""

import json
from pathlib import Path
from urllib.parse import quote

ROOT_DIR = Path(__file__).parent.parent
OUTPUT_DIR = ROOT_DIR / 'output'
OUTPUT_FILE = ROOT_DIR / 'gallery.html'
INDEX_FILE = ROOT_DIR / 'data' / 'output_index.json'

PREFIX = 'sitelen ilo pona handwritten - '


def display_label(raw_label):
    """Strip the leading ', ' from bare proper nouns for display."""
    if raw_label.startswith(', '):
        return raw_label[2:]
    return raw_label


def main():
    index = {}
    if INDEX_FILE.exists():
        with open(INDEX_FILE, encoding='utf-8') as f:
            index = json.load(f)

    svgs = sorted(
        f for f in OUTPUT_DIR.glob(f'{PREFIX}*.svg')
        if not f.name.endswith('.wiki.txt')
    )

    cards = []
    for svg_file in svgs:
        raw_label = svg_file.stem[len(PREFIX):]
        label = display_label(raw_label)
        rel_path = 'output/' + quote(svg_file.name, safe=' ,()-')
        entry = index.get(svg_file.name, {})
        # Support old format (string) and new format (dict with qid + tok_title)
        if isinstance(entry, str):
            qid, tok_title = entry, ''
        else:
            qid = entry.get('qid', '')
            tok_title = entry.get('tok_title', '')
        cards.append((label, rel_path, qid, tok_title))

    def card_html_for(label, rel_path, qid, tok_title):
        links = []
        if tok_title:
            encoded = quote(tok_title.replace(' ', '_'))
            links.append(
                f'<a class="wd tok" href="https://tok.wikipedia.org/wiki/{encoded}"'
                f' target="_blank" rel="noopener">tok.wikipedia</a>'
            )
        if qid:
            links.append(
                f'<a class="wd" href="https://www.wikidata.org/wiki/{qid}"'
                f' target="_blank" rel="noopener">{qid}</a>'
            )
        link_html = ''.join(links)
        return (
            f'    <div class="card">'
            f'<img loading="lazy" src="{rel_path}" alt="{label}">'
            f'<span>{label}</span>'
            f'{link_html}'
            f'</div>'
        )

    card_html = '\n'.join(card_html_for(l, p, q, t) for l, p, q, t in cards)

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sitelen Ilo Pona — Wikidata SVG Gallery</title>
  <style>
    body {{ font-family: system-ui, sans-serif; margin: 0; background: #f8f9fa; color: #1a1a1b; }}
    header {{ padding: 1.5rem 2rem; border-bottom: 1px solid #ddd; display: flex; align-items: center; gap: 2rem; flex-wrap: wrap; }}
    header h1 {{ margin: 0; font-size: 1.4rem; }}
    nav a {{ color: #0066cc; text-decoration: none; font-weight: bold; margin-right: 1rem; }}
    nav a:hover {{ text-decoration: underline; }}
    #search {{ padding: 0.4rem 0.8rem; border: 1px solid #ccc; border-radius: 6px; font-size: 1rem; width: 240px; }}
    #count {{ color: #666; font-size: 0.9rem; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(120px, 1fr)); gap: 0.75rem; padding: 1.5rem 2rem; }}
    .card {{ background: white; padding: 0.75rem; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); text-align: center; }}
    .card img {{ width: 100%; height: 80px; object-fit: contain; margin-bottom: 0.4rem; }}
    .card span {{ font-size: 0.72rem; color: #555; display: block; word-break: break-word; }}
    .card a.wd {{ font-size: 0.65rem; color: #0066cc; display: block; margin-top: 0.2rem; }}
    .card a.wd.tok {{ color: #006633; }}
    .card a.wd:hover {{ text-decoration: underline; }}
    .hidden {{ display: none !important; }}
  </style>
</head>
<body>
  <header>
    <div>
      <nav><a href="index.html">← Home</a> <a href="docs/">Font Docs</a></nav>
      <h1>Wikidata SVG Gallery</h1>
    </div>
    <input id="search" type="search" placeholder="Filter…" oninput="filter(this.value)">
    <span id="count">{len(cards)} items</span>
  </header>
  <div class="grid" id="grid">
{card_html}
  </div>
  <script>
    const cards = document.querySelectorAll('.card');
    function filter(q) {{
      q = q.toLowerCase();
      let n = 0;
      cards.forEach(c => {{
        const show = !q || c.querySelector('span').textContent.toLowerCase().includes(q);
        c.classList.toggle('hidden', !show);
        if (show) n++;
      }});
      document.getElementById('count').textContent = n + ' items';
    }}
  </script>
</body>
</html>'''

    OUTPUT_FILE.write_text(html, encoding='utf-8')
    print(f'Wrote gallery ({len(cards)} items) to {OUTPUT_FILE}')


if __name__ == '__main__':
    main()
