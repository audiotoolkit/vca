"""Offline Chromium rendering; does not test HTTP/CSP, deployed forms or storage."""
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parents[1]/'public'
css=(p/'style.css').read_text(); js=(p/'data.js').read_text()+'\n'+(p/'app.js').read_text()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);q=b.new_page();q.set_default_timeout(3500);errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
 def go(name):
  s=BeautifulSoup((p/(name+'.html')).read_text(),'html.parser')
  for el in s.select('script,link'):el.decompose()
  q.set_content(str(s),wait_until='domcontentloaded');q.add_style_tag(content=css);q.evaluate("() => {\n"+js+"\n}")
 def fill(form,vals):
  for k,v in vals.items():q.locator(f'#{form} [name="{k}"]').fill(str(v))
 def submit(form,result,expected):
  q.locator(f'#{form} button[data-enable-on-js]').click();actual=q.locator('#'+result).inner_text();assert expected in actual,(form,actual)
 for width in [1280,768,375]:
  q.set_viewport_size({'width':width,'height':800})
  for f in sorted(p.glob('*.html')):
   go(f.stem);assert q.locator('main').count()==1
   if q.evaluate('document.documentElement.scrollWidth > innerWidth+2'):errors.append(f'{width}px overflow: {f.name}')
  print('Rendered',len(list(p.glob('*.html'))),'pages at',width,flush=True)
 print('Starting interactive checks',flush=True);go('index');q.locator('.nav-toggle').click();assert q.locator('#navigation-links').is_visible();q.locator('.nav-toggle').click();assert not q.locator('#navigation-links').is_visible()
 q.locator('#subject-form select').select_option('Biology');q.locator('#subject-form details summary').click();fill('subject-form',{'m0':75,'m1':80,'m2':85,'percentile':90,'classrank':3,'cohort':30});submit('subject-form','subject-result','81.50%');assert q.locator('#subject-result meter').count()==3
 fill('score',{'percentile':50,'spread':0});submit('score','score-result','30 / 50')
 for f in sorted(p.glob('*-study-score-calculator.html')):
  if f.stem.startswith('target-'):continue
  go(f.stem);fill('subject-form',{'m0':70,'m1':70,'m2':70});submit('subject-form','subject-result','70.00%')
 go('exam-mark-calculator');fill('exam-form',{'course':75,'weight':60,'goal':80});submit('exam-form','exam-result','83.33%');fill('marks-form',{'earned':45,'total':60});submit('marks-form','marks-result','75.00%')
 go('target-study-score-calculator');fill('target-form',{'target':30});submit('target-form','target-result','50.0 percentile')
 go('percentile-calculator');fill('rank-form',{'rank':1,'count':100});submit('rank-form','rank-result','99.50%')
 go('study-score-scaling-calculator');fill('manual-scale',{'raw':35,'lo':30,'ls':32,'hi':40,'hs':42});submit('manual-scale','manual-scale-result','37.00')
 go('atar-aggregate-calculator');fill('aggregate-form',{'english':35,'s1':40,'s2':38,'s3':37,'s4':30,'s5':25});submit('aggregate-form','aggregate-result','155.50')
 go('atar-calculator')
 for i,(n,v) in enumerate([('English',35),('Mathematical Methods',50),('Specialist Mathematics',49),('General Mathematics',48),('Biology',30),('Chemistry',25)]):
  q.locator(f'[name=subject{i}]').select_option(n);q.locator(f'[name=scaled{i}]').fill(str(v))
 submit('planner','planner-result','171.30');assert q.locator('#planner-result meter').count()==6
 go('tools');fill('compare-form',{'course':70,'weight':50,'a':80,'b':90});submit('compare-form','compare-result','75.00% vs 80.00%')
 print('Calculator UI interactions passed; errors:',errors,flush=True);assert not errors;b.close()
