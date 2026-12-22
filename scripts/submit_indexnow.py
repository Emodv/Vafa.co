"""Submit sitemap URLs to IndexNow (Bing/Yandex) after a publish. No account needed.
Usage: python3 scripts/submit_indexnow.py  (run only once the key file is live on vafa.co)"""
import json, re, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
key = re.search(r"INDEXNOW_KEY='([0-9a-f]+)'", (ROOT / 'build.py').read_text()).group(1)
urls = re.findall(r'<loc>(https://vafa\.co[^<]+)</loc>', (ROOT / 'public/sitemap.xml').read_text())
payload = json.dumps({'host': 'vafa.co', 'key': key, 'keyLocation': f'https://vafa.co/{key}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=payload, headers={'Content-Type': 'application/json; charset=utf-8'})
with urllib.request.urlopen(req, timeout=30) as r:
    print('IndexNow', r.status, len(urls), 'URLs submitted')
