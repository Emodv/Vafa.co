from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import json,collections
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.h1=0;self.ids=[];self.links=[];self.ld=[];self.inld=False;self.canonical=[];self.desc=[];self.title=[];self.current='';self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='h1':self.h1+=1
  if 'id' in a:self.ids.append(a['id'])
  if tag in ('a','link') and 'href' in a:self.links.append(a['href'])
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a['href'])
  if tag=='meta' and a.get('name')=='description':self.desc.append(a.get('content',''))
  if tag=='script' and a.get('type')=='application/ld+json':self.inld=True;self.current=''
 def handle_data(self,d):
  if self.inld:self.current+=d
 def handle_endtag(self,t):
  if t=='script' and self.inld:self.ld.append(json.loads(self.current));self.inld=False
files=list(Path('public').rglob('index.html'));pages={p:Page(p.read_text()) for p in files};issues=[]
for path,p in pages.items():
 if p.h1!=1:issues.append((str(path),'h1',p.h1))
 if len(p.ids)!=len(set(p.ids)):issues.append((str(path),'duplicate ids'))
 if len(p.canonical)!=1 or len(p.desc)!=1:issues.append((str(path),'metadata'))
 for href in p.links:
  u=urlsplit(href)
  if u.scheme or u.netloc or not u.path and not u.fragment:continue
  if u.path:
   target=Path('public')/unquote(u.path).lstrip('/')
   if not target.suffix:target=target/'index.html'
  else:target=path
  if not target.exists():issues.append((str(path),'missing target',href));continue
  if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:issues.append((str(path),'missing anchor',href))
print('Pages checked',len(files));print('Issues',json.dumps(issues,indent=2))

assert not issues, "Site audit failed"
