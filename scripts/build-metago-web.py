#!/usr/bin/env python3
"""Prepare the committed static Pages folder; no Cloudflare build command needed."""
from pathlib import Path
import subprocess,shutil,hashlib,json,zipfile
root=Path(__file__).resolve().parents[1];web=root/'android/web';target=root/'cloudflare-metago'
subprocess.run(['npm','run','build:web'],cwd=web,check=True)
out=web/'browser-dist'
if (target/'assets').exists():shutil.rmtree(target/'assets')
for p in out.iterdir():
 if p.is_dir():shutil.copytree(p,target/p.name,dirs_exist_ok=True)
 elif p.name=='browser.html':shutil.copy2(p,target/'index.html')
 else:shutil.copy2(p,target/p.name)
files=['./','./index.html','./logo-symbol.png']+['./'+p.relative_to(target).as_posix() for p in sorted((target/'assets').rglob('*')) if p.is_file()]
version=hashlib.sha256(''.join(files).encode()+(target/'index.html').read_bytes()).hexdigest()[:16]
sw="""const CACHE='metago-web-VERSION',FILES=FILESJSON;
self.addEventListener('install',event=>{event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',event=>{event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(key=>key.startsWith('metago-web-')&&key!==CACHE).map(key=>caches.delete(key)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',event=>{const request=event.request,url=new URL(request.url);if(request.method!=='GET'||url.origin!==self.location.origin||url.pathname.endsWith('.apk'))return;if(request.mode==='navigate'){event.respondWith(fetch(request).then(response=>{if(response.ok){const copy=response.clone();caches.open(CACHE).then(cache=>cache.put('./index.html',copy))}return response}).catch(()=>caches.match('./index.html')));return}if(FILES.some(file=>new URL(file,self.location).href===url.href)){event.respondWith(caches.match(request).then(cached=>cached||fetch(request)))}});
""".replace('VERSION',version).replace('FILESJSON',json.dumps(files));(target/'sw.js').write_text(sw)
headers=target/'_headers';text=headers.read_text();marker='\n# MetaGo Web cache policy';text=text.split(marker)[0]+marker+'\n/\n  Cache-Control: no-cache\n/index.html\n  Cache-Control: no-cache\n/sw.js\n  Cache-Control: no-cache\n  Service-Worker-Allowed: /\n';headers.write_text(text)
with zipfile.ZipFile(root/'MetaGo-Cloudflare.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(target.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(target).as_posix())
print('MetaGo browser mode and APK ready in cloudflare-metago/.')
