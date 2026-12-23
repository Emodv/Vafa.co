"""Regression check: dedicated industry links must navigate, not filter."""
import json, threading, functools, http.server
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8776),functools.partial(Quiet,directory=str(ROOT/'public')))
threading.Thread(target=server.serve_forever,daemon=True).start()
chrome=json.load(open('/tmp/vafa-qa/chrome.json'))
axe=Path('/tmp/vafa-qa/node_modules/axe-core/axe.min.js').read_text()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=chrome['path'],args=chrome['args'],headless=True)
 page=browser.new_page()
 for theme in ['night','light']:
  page.add_init_script("localStorage.setItem('vafa-theme','"+theme+"')")
  for width in [320,390,1440]:
   page.set_viewport_size({'width':width,'height':844})
   for name,path in [('Automotive','automotive'),('Real Estate','real-estate')]:
    page.goto('http://127.0.0.1:8776/experience/')
    assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
    page.get_by_role('link',name=name,exact=True).click()
    page.wait_for_url('**/'+path+'/')
   page.goto('http://127.0.0.1:8776/experience/')
  page.add_script_tag(content=axe)
  assert not page.evaluate("async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>v.id)")
 page.goto('http://127.0.0.1:8776/experience/?industry=Automotive#collection-title')
 page.wait_for_url('**/automotive/')
 page.goto('http://127.0.0.1:8776/experience/?industry=Legal')
 assert all(x=='Legal' for x in page.locator('.brand-card:visible').evaluate_all('(els)=>els.map(x=>x.dataset.industry)'))
 nojs=browser.new_context(java_script_enabled=False).new_page()
 nojs.goto('http://127.0.0.1:8776/experience/')
 nojs.get_by_role('link',name='Automotive',exact=True).click()
 nojs.wait_for_url('**/automotive/')
 browser.close()
server.shutdown()
print('PASS: industry navigation at 3 widths in both themes; legacy Automotive URL; Legal filter; no-JS Automotive link; two axe scans.')
