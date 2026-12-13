"""Preview package invariants and candidate sitemap validation."""
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
import json, zipfile, sys
root=Path(__file__).resolve().parents[1]; public=root/'public'
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
actual=[e.text for e in ET.parse(root/'sitemap.xml').findall('s:url/s:loc',ns)]
expected=[]
for f in sorted(public.glob('*.html')):
 s=BeautifulSoup(f.read_text(),'html.parser')
 assert s.html.get('lang')=='en-AU',f.name
 assert s.select_one('meta[name="viewport"]'),f.name
 assert s.select_one('meta[name="robots"]')['content'].startswith('noindex')==(f.name in ('404.html','feedback-thanks.html')),f.name
 assert s.select_one('link[rel="canonical"]')['href']==s.select_one('meta[property="og:url"]')['content'],f.name
 assert not any(x.get('src','').startswith(('https:','http:','//')) for x in s.select('script[src]')),f.name
 assert 'TODO' not in s.main.get_text(' ',strip=True),f.name
 if f.name not in ('404.html','feedback-thanks.html'):expected.append(s.select_one('link[rel="canonical"]')['href'])
assert actual==expected and len(actual)==len(set(actual))
assert all(urlsplit(x).scheme=='https' for x in actual)
assert (public/'sitemap.xml').read_text()==(root/'sitemap.xml').read_text() and not (public/'ads.txt').exists()
assert 'Sitemap:' in (public/'robots.txt').read_text()
headers=(public/'_headers').read_text()
assert "script-src 'self'; style-src 'self';" in headers
assert not any(x in headers for x in ["'unsafe-inline'","'unsafe-eval'"])
assert all(not s for s in [json.loads((root/'docs/historical-data.json').read_text())['scalingPoints'],json.loads((root/'docs/historical-data.json').read_text())['aggregateThresholds']])
print(f'Published sitemap: {len(actual)} unique canonical URLs; valid XML.')
print('Strict CSP, indexing rules, no ads.txt, no remote scripts, historical data restrictions: PASS')
if len(sys.argv)>1:
 with zipfile.ZipFile(sys.argv[1]) as z:
  names=[n for n in z.namelist() if n.endswith('.html') and '/public/' in n]
  orig={n.split('/public/',1)[1] for n in names}
  assert orig<={f.name for f in public.glob('*.html')}
  for filename in ['_headers','data.js','_redirects']:
   old=next(n for n in z.namelist() if n.endswith('/public/'+filename))
   assert z.read(old)==(public/filename).read_bytes(),filename
  print(f'All {len(orig)} original HTML URLs preserved; CSP, data.js and redirects byte-identical.')
