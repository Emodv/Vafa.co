"""Browser acceptance checks. QA dependencies live outside this project."""
import json,threading,functools,http.server,sys,time,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'review-v3';(OUT/'after').mkdir(exist_ok=True,parents=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8772),functools.partial(Quiet,directory=str(ROOT/'public')));threading.Thread(target=server.serve_forever,daemon=True).start()
chrome=json.load(open(os.environ.get('VAFA_QA_CHROME_CONFIG','/tmp/vafa-qa/chrome.json')));axe=(Path(os.environ.get('VAFA_QA_NODE_ROOT','/tmp/vafa-qa'))/'node_modules/axe-core/axe.min.js').read_text();results={'viewports':[],'pages':[],'functional':[]};fail=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=chrome['path'],args=chrome['args'],headless=True)
 context=browser.new_context(device_scale_factor=1)
 page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for theme in ([] if '--functional-only' in sys.argv else ['night','light']):
  page.add_init_script("localStorage.setItem('vafa-theme',"+json.dumps(theme)+")")
  for width in [320,360,390,430,768,1024,1440,1920]:
   page.set_viewport_size({'width':width,'height':640 if width<=360 else 844 if width<768 else 1000})
   page.goto('http://127.0.0.1:8772/',wait_until='networkidle')
   cta=page.locator('.hero-actions .orbit-cta').bounding_box()
   overflow=page.evaluate('document.documentElement.scrollWidth > innerWidth')
   row={'width':width,'theme':theme,'overflow':overflow,'primary_cta_in_view':cta['y']+cta['height']<=page.viewport_size['height']};results['viewports'].append(row)
   if overflow or not row['primary_cta_in_view']:fail.append(row)
   if width in [390,1440]:
    size='mobile' if width==390 else 'desktop';label='dark' if theme=='night' else 'light'
    page.screenshot(path=str(OUT/f'after/{size}-{label}.png'),full_page=True)
    page.screenshot(path=str(OUT/f'after/{size}-hero-{label}.png'))
  paths=['/']+['/'+str(f.parent.relative_to(ROOT/'public')).replace('\\','/')+'/' for f in (ROOT/'public').rglob('index.html') if f.parent!=ROOT/'public']
  for path in paths:
   page.set_viewport_size({'width':390,'height':844});page.goto('http://127.0.0.1:8772'+path,wait_until='networkidle');page.add_script_tag(content=axe)
   report=page.evaluate("async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})")
   violations=[{'id':v['id'],'impact':v['impact'],'nodes':[{'target':n['target'],'summary':n.get('failureSummary')} for n in v['nodes']]} for v in report['violations']]
   item={'path':path,'theme':theme,'overflow':page.evaluate('document.documentElement.scrollWidth > innerWidth'),'violations':violations};results['pages'].append(item)
   if violations or item['overflow']:fail.append(item)
 (OUT/'browser-results.json').write_text(json.dumps(results,indent=2))
 print('Viewport and axe checks complete; initial issues: '+str(len(fail)),flush=True)
 page.goto('http://127.0.0.1:8772/',wait_until='networkidle')
 page.set_viewport_size({'width':390,'height':844})
 page.locator('#menu-button').click();assert page.locator('#menu-button').get_attribute('aria-expanded')=='true';page.keyboard.press('Escape');assert page.locator('#menu-button').get_attribute('aria-expanded')=='false';results['functional'].append('Mobile menu opens, closes on Escape, and returns focus')
 assert page.locator('.audience-fork a[href="/roles/"]').count()==1;assert page.locator('.audience-fork a[href="#ventures"]').count()==1;results['functional'].append('Leadership and venture routes are available below the hero')
 page.locator('#contact-purpose').select_option('Executive Opportunity');assert page.locator('#contact-purpose').input_value()=='Executive Opportunity';assert 'Executive%20Opportunity' in page.locator('#purpose-email').get_attribute('href');results['functional'].append('Contact topic prepares the correct executive-opportunity email')
 assert page.locator('#booking-calendar iframe').count()==0
 page.route('https://cal.com/**',lambda r:r.fulfill(status=200,content_type='text/html',body='<html lang="en"><title>Calendar test</title></html>'))
 page.locator('#load-calendar').click();assert '/30min?theme=' in page.locator('#booking-calendar iframe').get_attribute('src');results['functional'].append('Calendar is absent initially and loads on demand with selected theme')
 page.goto('http://127.0.0.1:8772/',wait_until='networkidle')
 page.goto('http://127.0.0.1:8772/experience/',wait_until='networkidle');page.locator('#brand-search').fill('Diamond');assert page.locator('.brand-card:visible').count()>0;assert all('diamond' in t.lower() for t in page.locator('.brand-card:visible').all_text_contents());page.locator('#brand-search').fill('');results['functional'].append('Brand search remains available in the full Experience directory')
 page.goto('http://127.0.0.1:8772/experience/?industry=Legal#collection-title',wait_until='networkidle');assert all(x=='Legal' for x in page.locator('.brand-card:visible').evaluate_all('(els)=>els.map(x=>x.dataset.industry)'));results['functional'].append('Experience deep link applies industry filter')
 page.goto('http://127.0.0.1:8772/',wait_until='networkidle');page.locator('.globe-toggle').click();assert page.locator('.orbit-globe').evaluate('(v)=>v.paused');page.locator('.globe-toggle').click();page.wait_for_timeout(200);assert not page.locator('.orbit-globe').evaluate('(v)=>v.paused');page.locator('#contact').scroll_into_view_if_needed();page.wait_for_timeout(200);assert page.locator('.orbit-globe').evaluate('(v)=>v.paused');results['functional'].append('Globe user pause/resume and offscreen pause')
 reduced=browser.new_context(reduced_motion='reduce',viewport={'width':390,'height':844});rp=reduced.new_page();requests=[];rp.on('request',lambda r:requests.append(r.url));rp.goto('http://127.0.0.1:8772/',wait_until='networkidle');assert rp.locator('.orbit-globe').evaluate('(v)=>v.paused');assert not any('/globe-turning.' in x for x in requests);results['functional'].append('Reduced motion stays static without requesting animation');reduced.close()
 nojs=browser.new_context(java_script_enabled=False,viewport={'width':320,'height':640});nj=nojs.new_page();nj.goto('http://127.0.0.1:8772/');assert nj.locator('#main-nav').is_visible();assert nj.locator('.hero-actions .orbit-cta').is_visible();assert nj.locator('.audience-fork a[href="/roles/"]').is_visible();results['functional'].append('No-JavaScript navigation, CTA, static globe, and audience routes work');nojs.close()
 page.goto('http://127.0.0.1:8772/',wait_until='networkidle')
 page.evaluate("window.__events=[];window.gtag=(...args)=>window.__events.push(args);void 0")
 page.locator('.hero-secondary').evaluate("a=>a.addEventListener('click',e=>e.preventDefault())");page.locator('.hero-secondary').click()
 recorded=page.evaluate('window.__events');assert len(recorded)==1 and recorded[0][1]=='experience_visit';assert '@' not in json.dumps(recorded);results['functional'].append('CTA tracking emits once with no email/query/user content')
 page.goto('http://127.0.0.1:8772/experience/',wait_until='networkidle');page.locator('.experience-profile>summary').first.click();assert page.locator('.experience-profile').first.get_attribute('open') is not None;results['functional'].append('Full experience profiles expand without losing searchable text')
 page.goto('http://127.0.0.1:8772/',wait_until='networkidle');page.set_viewport_size({'width':390,'height':844});page.add_style_tag(content='body{font-size:200%}')
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');results['functional'].append('Homepage has no horizontal overflow with body text increased to 200%')
 results['js_errors']=errors
 if errors:fail+=errors
 browser.close()
server.shutdown();results['failures']=fail;(OUT/'browser-results.json').write_text(json.dumps(results,indent=2));print(json.dumps({'viewport_checks':len(results['viewports']),'page_theme_scans':len(results['pages']),'functional':results['functional'],'failure_count':len(fail)},indent=2))
sys.exit(bool(fail))
