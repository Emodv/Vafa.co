"""Validate the editorial identity across the generated site and both themes."""
import functools,http.server,json,threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'review-v3';OUT.mkdir(exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8778),functools.partial(Quiet,directory=str(ROOT/'public')))
threading.Thread(target=server.serve_forever,daemon=True).start()
c=json.load(open('/tmp/vafa-qa/chrome.json'));axe=Path('/tmp/vafa-qa/node_modules/axe-core/axe.min.js').read_text();results={'viewports':[],'pages':[],'errors':[]}
paths=['/']+['/'+str(f.parent.relative_to(ROOT/'public'))+'/' for f in (ROOT/'public').rglob('index.html') if f.parent!=ROOT/'public']
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=c['path'],args=c['args'],headless=True)
 for theme in ['night','light']:
  context=browser.new_context(viewport={'width':390,'height':844});context.add_init_script("localStorage.setItem('vafa-theme',"+json.dumps(theme)+")")
  page=context.new_page();page.on('pageerror',lambda e:results['errors'].append(str(e)))
  for path in paths:
   page.goto('http://127.0.0.1:8778'+path,wait_until='domcontentloaded');page.evaluate('document.fonts.ready');page.add_script_tag(content=axe)
   violations=page.evaluate("async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>({id:v.id,targets:v.nodes.map(n=>n.target)}))")
   row={'path':path,'theme':theme,'violations':violations,'overflow':page.evaluate('document.documentElement.scrollWidth>innerWidth')};results['pages'].append(row)
   print(path,theme,'issues',len(violations),flush=True)
  for path in ['/','/automotive/']:
   for width in [320,360,390,430,768,1024,1440,1920]:
    page.set_viewport_size({'width':width,'height':640 if width==320 else 1000 if width>=768 else 844});page.goto('http://127.0.0.1:8778'+path,wait_until='domcontentloaded');page.evaluate('document.fonts.ready')
    cta=page.locator('.hero-actions .orbit-cta').bounding_box();row={'path':path,'width':width,'theme':theme,'overflow':page.evaluate('document.documentElement.scrollWidth>innerWidth'),'cta_visible':cta['y']+cta['height']<=page.viewport_size['height']};results['viewports'].append(row)
    if path=='/' and width in [390,1440]:
     page.screenshot(path=str(OUT/'after'/('editorial-'+theme+'-'+str(width)+'.png')))
  context.close()
 browser.close()
server.shutdown();(OUT/'editorial-results.json').write_text(json.dumps(results,indent=2));fail=[r for r in results['pages'] if r['violations'] or r['overflow']]+[r for r in results['viewports'] if r['overflow'] or not r['cta_visible']]+results['errors'];print(json.dumps({'page_theme_scans':len(results['pages']),'responsive_checks':len(results['viewports']),'failures':fail}));raise SystemExit(bool(fail))
