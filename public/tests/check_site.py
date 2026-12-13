from pathlib import Path
from bs4 import BeautifulSoup as B
from urllib.parse import urlsplit, unquote
import json, collections, subprocess
p=Path(__file__).resolve().parents[1]/'public'; pages=sorted(p.glob('*.html')); errors=[]; inbound=collections.Counter(); titles=[]; descriptions=[]
for f in pages:
 s=B(f.read_text(),'html.parser');check=lambda cond,msg:None if cond else errors.append(f'{f.name}: {msg}')
 for sel in ['head > title','meta[name=description]','link[rel=canonical]','meta[property="og:url"]','meta[name="twitter:title"]','meta[name="twitter:description"]','meta[name="robots"]']:
  check(len(s.select(sel))==1,'missing/duplicate '+sel)
 titles.append(s.title.get_text());descriptions.append(s.select_one('meta[name=description]')['content']);check(('noindex' in s.select_one('meta[name=robots]')['content'])==(f.name in ('404.html','feedback-thanks.html')),'robots directive');check(len(s.select('h1'))==1,'H1 count');check(not s.select('[style],style,footer [aria-current]'),'inline CSS/footer current');check(all(el.name=='a' and el.find_parent('header') and el.find_parent('nav') for el in s.select('[aria-current]')),'aria-current outside header nav');check(not any(k.startswith('on') for el in s.find_all(True) for k in el.attrs),'inline handler')
 for t in s.select('script'):
  if t.get('type')=='application/ld+json':
   try:json.loads(t.string)
   except Exception as e:errors.append(f'{f.name}: JSON-LD {e}')
  else:check(t.get('src') in ['app.js','data.js','theme.js'],'unexpected script')
 for a in s.select('a[href],link[href],script[src],img[src]'):
  u=urlsplit(a.get('href',a.get('src','')))
  if u.scheme or u.netloc:continue
  dest=(p/unquote(u.path)) if u.path else f
  if dest.is_dir():dest=dest/'index.html'
  check(dest.exists(),'missing local file '+str(u.path))
  if dest.suffix=='.html' and dest!=f:inbound[dest.name]+=1
  if dest.exists() and dest.suffix=='.html' and u.fragment:check(B(dest.read_text(),'html.parser').find(id=unquote(u.fragment)) is not None,'missing fragment '+u.path+'#'+u.fragment)
print('HTML pages:',len(pages));print('Duplicate titles:',[x for x,n in collections.Counter(titles).items() if n>1]);print('Duplicate descriptions:',[x for x,n in collections.Counter(descriptions).items() if n>1]);print('No inbound links (utility pages may be intentional):',[f.name for f in pages if not inbound[f.name]]);print('Static errors:',len(errors));print('\n'.join(errors));
for f in ('app.js','data.js','theme.js'):subprocess.run(['node','--check',str(p/f)],check=True)
assert len(titles)==len(set(titles)), 'Duplicate titles'
assert len(descriptions)==len(set(descriptions)), 'Duplicate descriptions'
assert not errors
