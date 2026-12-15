"""Draft-aware editorial publishing. No draft output is generated."""
import json,re
from datetime import date
from html import escape
from pathlib import Path

def render_published(root,write,person):
 articles=json.loads((root/'editorial/articles.json').read_text())
 published=[]
 for article in articles:
  if article.get('status')!='published': continue
  slug=article['slug']
  assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',slug), 'Invalid article slug'
  body=article.get('body_html','').strip()
  assert body and article.get('approved') is True, 'Only approved complete articles may publish'
  created=date.fromisoformat(article['published_on']);updated=date.fromisoformat(article.get('updated_on') or article['published_on'])
  assert created<=updated<=date.today(), 'Check article dates'
  image=article.get('image')
  if image: assert (root/'public'/image.lstrip('/')).is_file(), 'Article image missing'
  words=len(re.sub('<[^>]+>',' ',body).split());minutes=max(1,round(words/220))
  url='https://vafa.co/insights/'+slug+'/'
  related=''.join('<li><a href="'+escape(x['url'],quote=True)+'">'+escape(x['title'])+'</a></li>' for x in article.get('related',[]) if x['url'].startswith('/'))
  content='<article class="wrap detail field-note"><p class="eyebrow">'+escape(article['category'])+'</p><h1>'+escape(article['title'])+'</h1><p class="article-byline">By <a href="/about/">'+person['name']+'</a> · <time datetime="'+str(created)+'">'+str(created)+'</time> · Updated <time datetime="'+str(updated)+'">'+str(updated)+'</time> · '+str(minutes)+' min read</p>'
  if image:content+='<figure><img src="'+escape(image)+'" alt="'+escape(article.get('image_alt',''))+'" width="'+str(article['image_width'])+'" height="'+str(article['image_height'])+'"></figure>'
  content+=body+'<div class="article-share"><button class="share-note" type="button" hidden>Share this article</button><a href="https://www.linkedin.com/sharing/share-offsite/?url='+__import__('urllib.parse',fromlist=['quote']).quote(url,safe='')+'">Share on LinkedIn</a></div>'+('<aside><h2>Related reading</h2><ul>'+related+'</ul></aside>' if related else '')+'</article>'
  schema={'@context':'https://schema.org','@type':'Article','@id':url+'#article','headline':article['title'],'description':article['description'],'author':{'@id':person['@id']},'publisher':{'@id':person['@id']},'datePublished':str(created),'dateModified':str(updated),'mainEntityOfPage':{'@id':url+'#webpage'},'articleSection':article['category'],'wordCount':words,'inLanguage':'en-CA'}
  if image:schema['image']='https://vafa.co'+image
  write(Path('insights')/slug,article['title']+' — Emod Vafa',content,article['description'],schema)
  published.append({'title':article['title'],'url':'/insights/'+slug+'/'})
 return published
