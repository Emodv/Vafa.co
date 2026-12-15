"""Regression checks for draft isolation and approved article publishing."""
import importlib.util,json,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('editorial',ROOT/'editorial.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
with tempfile.TemporaryDirectory() as td:
 root=Path(td);(root/'editorial').mkdir();(root/'public').mkdir();calls=[]
 def run(items):
  calls.clear();(root/'editorial/articles.json').write_text(json.dumps(items));return m.render_published(root,lambda *args:calls.append(args),{'@id':'https://vafa.co/#emod','name':'Emod Vafa'})
 assert run([{'title':'Do not publish this','status':'draft'}])==[] and not calls
 item={'slug':'sample-approved-note','title':'Sample note','status':'published','approved':True,'body_html':'<p>Approved test content.</p>','published_on':'2026-01-01','updated_on':'2026-01-02','category':'Growth','description':'Approved test summary','image':None}
 assert len(run([item]))==1
 schema=calls[0][-1];assert schema['@type']=='Article' and schema['datePublished']=='2026-01-01' and schema['author']['@id']=='https://vafa.co/#emod'
 for invalid in [dict(item,approved=False),dict(item,body_html=''),dict(item,updated_on='2025-01-01')]:
  try:run([invalid]);raise RuntimeError('Invalid publication accepted')
  except AssertionError:pass
for f in (ROOT/'public').rglob('*'):
 if f.is_file() and f.suffix in ['.html','.txt','.xml']:
  text=f.read_text()
  assert '1-draft' not in text and 'Why I Built CityVerified' not in text, f
print('PASS: drafts stay unpublished; approved article metadata renders; incomplete/unapproved articles are rejected')
