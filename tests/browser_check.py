from pathlib import Path
import mimetypes
from urllib.parse import urlsplit
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):
  self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self' mailto:")
  super().end_headers()
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(root)));Thread(target=server.serve_forever,daemon=True).start();base='http://studyscore.test/';errors=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=browser.new_page(viewport={'width':1280,'height':800});page.on('pageerror',lambda e:errors.append(str(e)))
 def serve(route):
  path=root/urlsplit(route.request.url).path.lstrip('/')
  if not path.is_file():route.fulfill(status=404,body='Not found');return
  route.fulfill(status=200,content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream',body=path.read_bytes(),headers={'Content-Security-Policy':"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self' mailto:"})
 page.route('**/*',serve)
 for width in [1280,375]:
  page.set_viewport_size({'width':width,'height':800})
  for f in sorted(root.glob('*.html')):
   page.goto(base+f.name);assert page.locator('main').count()==1,f.name
   if page.evaluate('document.documentElement.scrollWidth > innerWidth+2'):errors.append(f'{width}px horizontal overflow: {f.name}')
  print(f'Loaded all 48 pages at {width}px')
 def go(name):page.goto(base+name+'.html')
 def fill(form,vals):
  for k,v in vals.items():page.locator(f'#{form} [name="{k}"]').fill(str(v))
 def submit(form,result,expected):
  page.locator(f'#{form} button[data-enable-on-js]').click();actual=page.locator('#'+result).inner_text();assert expected in actual,(form,actual);print(form,':',expected,'PASS')
 go('index');page.locator('.nav-toggle').click();assert page.locator('#navigation-links').is_visible();page.locator('.nav-toggle').click();assert not page.locator('#navigation-links').is_visible()
 page.locator('#subject-form select').select_option('Biology');fill('subject-form',{'m0':75,'m1':80,'m2':85});submit('subject-form','subject-result','81.50%');fill('score',{'percentile':50,'spread':0});submit('score','score-result','30 / 50')
 go('exam-mark-calculator');fill('exam-form',{'course':75,'weight':60,'goal':80});submit('exam-form','exam-result','83.33%');fill('marks-form',{'earned':45,'total':60});submit('marks-form','marks-result','75.00%')
 go('target-study-score-calculator');fill('target-form',{'target':30});submit('target-form','target-result','50.0 percentile')
 go('percentile-calculator');fill('rank-form',{'rank':1,'count':100});submit('rank-form','rank-result','99.50%')
 go('study-score-scaling-calculator');fill('manual-scale',{'raw':35,'lo':30,'ls':32,'hi':40,'hs':42});submit('manual-scale','manual-scale-result','37.00')
 go('atar-aggregate-calculator');fill('aggregate-form',{'english':35,'s1':40,'s2':38,'s3':37,'s4':30,'s5':25});submit('aggregate-form','aggregate-result','155.50')
 go('atar-calculator');
 for i,(n,v) in enumerate([('English',35),('Mathematical Methods',50),('Specialist Mathematics',49),('General Mathematics',48),('Biology',30),('Chemistry',25)]):
  page.locator(f'[name=subject{i}]').select_option(n);page.locator(f'[name=scaled{i}]').fill(str(v))
 submit('planner','planner-result','171.30');page.locator('#save-plan').click();page.reload();assert page.locator('[name=scaled0]').input_value()=='35';page.locator('#clear-plan').click();assert page.locator('[name=scaled0]').input_value()==''
 print('Local save/clear PASS');print('Browser errors:',errors);assert not errors;browser.close()
server.shutdown()
