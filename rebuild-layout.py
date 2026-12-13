from pathlib import Path
from bs4 import BeautifulSoup as B

r = Path(__file__).parent

def clean_links(node):
    for link in node.select('nav a[aria-current], footer a[aria-current]'):
        del link['aria-current']

for f in sorted((r / 'public').glob('*.html')):
    original = f.read_text(encoding='utf-8')
    s = B(original, 'html.parser')
    clean_links(s)
    for name in ('header', 'footer'):
        old = s.find(name)
        if old is None:
            print(f'Skipping missing {name} in {f.name}')
            continue
        new = B((r / 'templates' / f'{name}.html').read_text(encoding='utf-8'), 'html.parser').find(name)
        if new is None:
            print(f'Skipping invalid {name} template in {f.name}')
            continue
        old.replace_with(new)
    clean_links(s)
    matches = s.select('header nav a[href]')
    matches = [a for a in matches if a['href'] == f.name]
    # The homepage has both a brand link and a menu link; mark only the menu item.
    if matches:
        next((a for a in matches if 'brand' not in a.get('class', [])), matches[0])['aria-current'] = 'page'
    updated = str(s)
    if updated != original:
        f.write_text(updated, encoding='utf-8')
