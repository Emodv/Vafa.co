from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import json,re
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.h1=0;self.ids=[];self.links=[];self.ld=[];self.inld=False;self.canonical=[];self.desc=[];self.title=[];self.og={};self.twitter={};self.robots=[];self.in_title=False;self.current='';self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='h1':self.h1+=1
  if tag=='title':self.in_title=True
  if 'id' in a:self.ids.append(a['id'])
  if tag in ('a','link') and 'href' in a:self.links.append(a['href'])
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a['href'])
  if tag=='meta' and a.get('name')=='description':self.desc.append(a.get('content',''))
  if tag=='meta' and a.get('name')=='robots':self.robots.append(a.get('content',''))
  if tag=='meta' and a.get('property','').startswith('og:'):self.og[a['property']]=a.get('content','')
  if tag=='meta' and a.get('name','').startswith('twitter:'):self.twitter[a['name']]=a.get('content','')
  if tag=='script' and a.get('type')=='application/ld+json':self.inld=True;self.current=''
 def handle_data(self,d):
  if self.inld:self.current+=d
  if self.in_title:self.title.append(d)
 def handle_endtag(self,t):
  if t=='title':self.in_title=False
  if t=='script' and self.inld:self.ld.append(json.loads(self.current));self.inld=False
files=list(Path('public').rglob('index.html'));pages={p:Page(p.read_text()) for p in files};issues=[]
for path,p in pages.items():
 if p.h1!=1:issues.append((str(path),'h1',p.h1))
 if len(p.ids)!=len(set(p.ids)):issues.append((str(path),'duplicate ids'))
 is404=str(path)=='public/404/index.html'
 if len(p.desc)!=1 or not p.desc[0]:issues.append((str(path),'description'))
 if not ''.join(p.title).strip():issues.append((str(path),'title'))
 if is404:
  if p.canonical:issues.append((str(path),'404 canonical'))
  if not any('noindex' in r for r in p.robots):issues.append((str(path),'404 noindex'))
 elif len(p.canonical)!=1:issues.append((str(path),'canonical'))
 for k in ('og:title','og:description','og:type','og:image','og:url'):
  if not p.og.get(k):issues.append((str(path),'missing '+k))
 for k in ('twitter:card','twitter:title','twitter:description','twitter:image'):
  if not p.twitter.get(k):issues.append((str(path),'missing '+k))
 for href in p.links:
  u=urlsplit(href)
  if u.scheme or u.netloc or not u.path and not u.fragment:continue
  if u.path:
   target=Path('public')/unquote(u.path).lstrip('/')
   if not target.suffix:target=target/'index.html'
  else:target=path
  if not target.exists():issues.append((str(path),'missing target',href));continue
  if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:issues.append((str(path),'missing anchor',href))
descs={}
for path,p in pages.items():
 if str(path)!='public/404/index.html' and p.desc:descs.setdefault(p.desc[0],[]).append(str(path))
for d,o in descs.items():
 if len(o)>1:issues.append(('duplicate description',o))
sitemap=Path('public/sitemap.xml').read_text()
locs=re.findall(r'<loc>https://vafa\.co([^<]*)</loc><lastmod>(\d{4}-\d{2}-\d{2})</lastmod>',sitemap)
expected=set()
for p in files:
 if str(p)=='public/404/index.html':continue
 rel=str(p.parent.relative_to('public'));expected.add('/' if rel=='.' else '/'+rel+'/')
if {u for u,_ in locs}!=expected:issues.append(('sitemap coverage',sorted(expected-{u for u,_ in locs}),sorted({u for u,_ in locs}-expected)))
robots=Path('public/robots.txt').read_text()
for bot in ('GPTBot','OAI-SearchBot','ClaudeBot','PerplexityBot','Bingbot'):
 if bot not in robots:issues.append(('robots missing',bot))
for name in ('llms.txt','llms-full.txt','feed.xml','site.webmanifest','identity.json'):
 if not (Path('public')/name).exists():issues.append(('missing discovery file',name))
key=re.search(r"INDEXNOW_KEY='([0-9a-f]+)'",Path('build.py').read_text()).group(1)
if (Path('public')/(key+'.txt')).read_text().strip()!=key:issues.append(('indexnow key mismatch',))
llms_full=Path('public/llms-full.txt').read_text()
for salary in ('140,000','250,000','$85'):
 if salary in llms_full:issues.append(('salary in llms-full',salary))
if not any(b.get('@type')=='FAQPage' or any(x.get('@type')=='FAQPage' for x in b.get('@graph',[])) for b in pages[Path('public/about/index.html')].ld):issues.append(('About FAQPage missing',))
print('Pages checked',len(files));print('Issues',json.dumps(issues,indent=2))

assert not issues, "Site audit failed"
