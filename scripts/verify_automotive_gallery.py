import json,threading,functools,http.server
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8777),functools.partial(Q,directory=str(ROOT/'public')));threading.Thread(target=sv.serve_forever,daemon=True).start();c=json.load(open('/tmp/vafa-qa/chrome.json'));axe=Path('/tmp/vafa-qa/node_modules/axe-core/axe.min.js').read_text()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=c['path'],args=c['args'],headless=True);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for theme in ['night','light']:
  page.add_init_script("localStorage.setItem('vafa-theme','"+theme+"')")
  for w in [320,360,390,430,768,1024,1440,1920]:
   page.set_viewport_size({'width':w,'height':640 if w==320 else 844});page.goto('http://127.0.0.1:8777/automotive/')
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth'),(theme,w)
   assert page.locator('.automotive-hero img').count()==0
   cta=page.locator('.hero-actions .orbit-cta').bounding_box();assert cta['y']+cta['height']<=page.viewport_size['height'],(w,cta)
  page.set_viewport_size({'width':390,'height':844});page.goto('http://127.0.0.1:8777/automotive/')
  page.locator('#dealer-rail').scroll_into_view_if_needed()
  # Scroll each logo into view to exercise lazy loading as well as rail movement.
  for img in page.locator('.dealer-logo-card img').all():
   img.scroll_into_view_if_needed();img.evaluate("el => el.decode()")
   assert img.evaluate('el=>el.complete && el.naturalWidth>0')
  page.locator('#dealer-rail').evaluate('el=>el.scrollLeft=0');page.wait_for_timeout(150)
  page.locator('[data-dealer-next]').click();page.wait_for_timeout(500);assert page.locator('#dealer-rail').evaluate('el=>el.scrollLeft')>0
  page.locator('#dealer-rail').focus();before=page.locator('#dealer-rail').evaluate('el=>el.scrollLeft');page.keyboard.press('ArrowRight');page.wait_for_timeout(500);assert page.locator('#dealer-rail').evaluate('el=>el.scrollLeft')>before
  page.add_script_tag(content=axe);v=page.evaluate("async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>({id:v.id,nodes:v.nodes.map(n=>n.target)}))");assert not v,v

 nj=b.new_context(java_script_enabled=False,viewport={'width':390,'height':844}).new_page();nj.goto('http://127.0.0.1:8777/automotive/');assert nj.locator('.dealer-logo-card').count()==9;assert not nj.locator('.dealer-gallery-controls').is_visible()
 reduced=b.new_context(reduced_motion='reduce').new_page();reduced.goto('http://127.0.0.1:8777/automotive/');assert reduced.locator('.orbit-globe').evaluate('(v)=>v.paused')
 assert not errors,errors
 b.close()
sv.shutdown();print('PASS: 16 viewport/theme checks, CTA visibility, no hero portrait, 9 decoded logos, next/keyboard scrolling, two axe scans, no-JS gallery, reduced motion, no JS errors.')
