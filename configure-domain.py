"""Configure an owner-approved release; no network operations."""
import argparse,json,hashlib,re
from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape
from bs4 import BeautifulSoup
parser=argparse.ArgumentParser();parser.add_argument('domain');parser.add_argument('--operator',required=True);parser.add_argument('--email',required=True);parser.add_argument('--approve-indexing',action='store_true');a=parser.parse_args();base=a.domain.rstrip('/');u=urlparse(base)
if u.scheme!='https' or not u.hostname or u.path or u.query or u.fragment or u.username:parser.error('Use final HTTPS origin only')
if not re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+',a.email):parser.error('Use a real contact email')
if not a.operator.strip():parser.error('Operator required')
p=Path(__file__).parent/'public';urls=[];hashes=set()
for f in sorted(p.glob('*.html')):
 s=BeautifulSoup(f.read_text(),'html.parser');url=base+'/'+('' if f.name=='index.html' else f.name)
 for node in s.select('link[rel=canonical],meta[property="og:url"],meta[name=robots]'):node.decompose()
 for tag,attrs in [('link',{'rel':'canonical','href':url}),('meta',{'property':'og:url','content':url}),('meta',{'name':'robots','content':'index,follow' if a.approve_indexing and f.name not in ('404.html','feedback-thanks.html','exam-marks-calculator.html') else 'noindex,follow'})]:s.head.append(s.new_tag(tag,attrs=attrs))
 for n in s.select('meta[property="og:image"],meta[name="twitter:image"]'):n['content']=base+'/social.png'
 for n in s.select('.operator-contact'):n.decompose()
 for target in [s.footer.div]+([s.main] if f.name=='about.html' else []):
  n=s.new_tag('p',attrs={'class':'operator-contact'});n.append('Operated by '+a.operator+' · ');l=s.new_tag('a',href='feedback.html' if a.email.endswith('@example.com') else 'mailto:'+a.email);l.string='Contact / feedback' if a.email.endswith('@example.com') else a.email;n.append(l);target.append(n)
 if f.name=='feedback.html':
  n=s.find(id='contact-status');n.clear();n.append('Feedback is submitted to the site operator through Netlify Forms. Do not include personal student information.')
 for tag in s.select('script[type="application/ld+json"]'):
  try:obj=json.loads(tag.string)
  except Exception:continue
  if obj.get('@type') in ('BreadcrumbList','Article'):
   tag.decompose();continue
  if obj.get('@type')=='WebApplication':obj['url']=url
  tag.string=json.dumps(obj,ensure_ascii=True).replace('<','\\u003c')
 if f.name not in ['index.html','404.html']:
  tag=s.new_tag('script',type='application/ld+json');tag.string=json.dumps({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':base+'/'},{'@type':'ListItem','position':2,'name':s.main.h1.get_text(),'item':url}]},ensure_ascii=True);s.head.append(tag)
 if s.main.article:
  tag=s.new_tag('script',type='application/ld+json');tag.string=json.dumps({'@context':'https://schema.org','@type':'Article','headline':s.main.h1.get_text(),'author':{'@type':'Organization','name':'StudyScore AU','url':base+'/'},'dateModified':'2026-12-11','mainEntityOfPage':url},ensure_ascii=True);s.head.append(tag)
 for tag in s.select('script[type="application/ld+json"]'):hashes.add("'sha256-"+__import__('base64').b64encode(hashlib.sha256(tag.string.encode()).digest()).decode()+"'")
 f.write_text(str(s));
 if f.name not in ('404.html','feedback-thanks.html','exam-marks-calculator.html'):urls.append(url)
if a.approve_indexing:
 (p/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(v)+'</loc></url>' for v in urls)+'</urlset>')
else:
 (p/'sitemap.xml').unlink(missing_ok=True)
(p/'robots.txt').write_text('User-agent: *\nAllow: /\n'+('Sitemap: '+base+'/sitemap.xml\n' if a.approve_indexing else ''))
h=p/'_headers';h.write_text(re.sub(r"script-src 'self'[^;]*;","script-src 'self';",h.read_text()))
print('Configured',len(urls),'pages. Indexing:',a.approve_indexing)
