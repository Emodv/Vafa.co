import json,threading,functools,http.server,subprocess,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8773),functools.partial(Quiet,directory=str(ROOT/'public')));threading.Thread(target=server.serve_forever,daemon=True).start()
c=json.load(open('/tmp/vafa-qa/chrome.json'));env=dict(os.environ,CHROME_PATH=c['path']);flags=' '.join(c['args']+['--headless'])
reports=[]
for mode in ['mobile','desktop']:
 cmd=['node','/tmp/vafa-qa/node_modules/lighthouse/cli/index.js','http://127.0.0.1:8773/','--chrome-flags='+flags,'--output=json','--output=html','--output-path='+str(ROOT/'review-v3'/('lighthouse-'+mode)),'--only-categories=performance,accessibility,best-practices,seo','--quiet']
 if mode=='desktop':cmd.append('--preset=desktop')
 result=subprocess.run(cmd,env=env,capture_output=True,text=True)
 if result.returncode:print(mode,result.stderr[-3000:],flush=True);continue
 report=json.loads((ROOT/'review-v3'/('lighthouse-'+mode+'.report.json')).read_text())
 item={'mode':mode,'scores':{k:round(v['score']*100) for k,v in report['categories'].items()},'metrics':{k:report['audits'][k].get('displayValue') for k in ['largest-contentful-paint','cumulative-layout-shift','total-blocking-time']},'failed_audits':[{ 'id':k,'title':v['title'],'display':v.get('displayValue')} for k,v in report['audits'].items() if v.get('score') is not None and v['score']<1 and v.get('scoreDisplayMode') not in ['informative','notApplicable']]};reports.append(item);print(json.dumps(item),flush=True)
(ROOT/'review-v3/lighthouse-summary.json').write_text(json.dumps(reports,indent=2));server.shutdown()
