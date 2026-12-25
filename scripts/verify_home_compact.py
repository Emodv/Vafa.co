"""Content budget, mobile rendering and proof-link checks for the concise homepage."""
import functools,http.server,threading,json
from pathlib import Path
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'review-v3/clarity';OUT.mkdir(parents=True,exist_ok=True)
class Text(HTMLParser):
 def __init__(self):super().__init__();self.main=False;self.stop=False;self.words=[]
 def handle_starttag(self,t,a):
  if t=='main':self.main=True
  if dict(a).get('id')=='contact':self.stop=True
 def handle_endtag(self,t):
  if t=='main':self.main=False
 def handle_data(self,s):
  if self.main and not self.stop:self.words+=s.split()
p=Text();p.feed((ROOT/'public/index.html').read_text());assert len(p.words)<=350
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
servers=[]
for port,folder in [(8780,ROOT/'public'),(8781,Path('/tmp/vafa-home-before/public'))]:
 server=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(Quiet,directory=str(folder)));threading.Thread(target=server.serve_forever,daemon=True).start();servers.append(server)
c=json.load(open('/tmp/vafa-qa/chrome.json'));results={'words_before_contact':len(p.words),'viewports':[]}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=c['path'],args=c['args'],headless=True)
 for theme in ['night','light']:
  context=b.new_context();context.add_init_script("localStorage.setItem('vafa-theme',"+json.dumps(theme)+")");page=context.new_page()
  for width in [320,375,390,430,768,1440,1920]:
   page.set_viewport_size({'width':width,'height':640 if width==320 else 1000 if width>=768 else 844});page.goto('http://127.0.0.1:8780/',wait_until='networkidle');page.evaluate('document.fonts.ready')
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
   box=page.locator('.hero-actions .orbit-cta').bounding_box();assert box['y']+box['height']<=page.viewport_size['height']
   assert page.locator('.concise-proof article a[href^="/case-studies/"]').count()==3
   assert page.locator('footer>div>a').count()==4
   assert page.locator('.orbit-hero img').count()==0
   height=page.evaluate('document.documentElement.scrollHeight');results['viewports'].append({'theme':theme,'width':width,'height':height})
   if width==1440:assert height<=4000
   if width in [390,1440]:
    device='mobile' if width==390 else 'desktop';page.screenshot(path=str(OUT/('after-'+device+'-'+theme+'.png')));page.screenshot(path=str(OUT/('after-'+device+'-'+theme+'-full.png')),full_page=True)
  for device,width,height in [('mobile',390,844),('desktop',1440,1000)]:
   page.set_viewport_size({'width':width,'height':height});page.goto('http://127.0.0.1:8781/',wait_until='networkidle');page.evaluate('document.fonts.ready');page.screenshot(path=str(OUT/('before-'+device+'-'+theme+'.png')))
  context.close()
 b.close()
for server in servers:server.shutdown()
(OUT/'checks.json').write_text(json.dumps(results,indent=2));print(json.dumps(results))
