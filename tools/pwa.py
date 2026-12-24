# Baut den Ordner für Netlify/GitHub Pages: installierbare Web-App (PWA), läuft danach offline
import os,shutil,json,datetime,zipfile,subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');D=os.path.join(R,'docs')+'/';os.makedirs(D,exist_ok=True)
h=open(D+'Zakiya.html').read()
ver=datetime.datetime.now().strftime('%Y%m%d%H%M')
# Teilen-Knopf wieder an, mit der echten Web-Adresse
h=h.replace('<style>#shareChap{display:none!important}</style>','')
a='https://claude.ai/artifact/TngTVDgpf9SGpUJpHKSzKu#k-${c.id}';assert h.count(a)==1
h=h.replace(a,"${location.href.split('#')[0]}#k-${c.id}")
a='<meta name="theme-color" content="#0f3a2a">';assert h.count(a)==1
h=h.replace(a,a+'\n<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Zakiya">\n<meta property="og:title" content="Zakiya">\n<meta property="og:description" content="Die ganze Geschichte des Islams: Propheten, Mohammed, Sunniten und Schiiten, Alltag und Ende der Zeit. Mit Filmen und Quellen.">\n<meta property="og:type" content="website">\n<meta property="og:image" content="https://mfshaham.github.io/islam-verstehen/vorschau.jpg">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">')
reg="<script>if('serviceWorker' in navigator&&location.protocol.startsWith('http')){const sw=navigator.serviceWorker,alt=!!sw.controller;let neu=false;sw.addEventListener('controllerchange',()=>{if(alt&&!neu&&scrollY<200&&![...document.querySelectorAll('video')].some(v=>!v.paused)){neu=true;location.reload()}})}\nif('serviceWorker' in navigator&&location.protocol.startsWith('http'))addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n</body>"
assert h.count('</body>')==1;h=h.replace('</body>',reg)
open(D+'index.html','w').write(h)
json.dump({"name":"Zakiya","short_name":"Zakiya","description":"Die ganze Geschichte des Islams: Propheten, Mohammed, Sunniten und Schiiten, Alltag und Ende der Zeit. Mit Filmen und Quellen.","lang":"de","start_url":"./","scope":"./","display":"standalone","background_color":"#f1f3ef","theme_color":"#0f3a2a",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png","purpose":"any maskable"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},open(D+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(D+'sw.js','w').write("""const C='iv-%s';
const A=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(A.map(u=>new Request(u,{cache:'reload'})))));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 const same=u.origin===location.origin,font=/fonts\\.(googleapis|gstatic)\\.com$/.test(u.hostname);if(!same&&!font)return;
 const key=same&&r.mode==='navigate'?'./index.html':r;
 e.respondWith(caches.open(C).then(c=>c.match(key).then(hit=>{const net=fetch(r).then(res=>{if(res&&(res.ok||res.type==='opaque'))c.put(key,res.clone());return res}).catch(()=>hit);return hit||net})))});
"""%ver)
open(D+'.nojekyll','w').write('')
shutil.copy(os.path.join(R,'app','thumb.jpg'),D+'vorschau.jpg')
for f in os.listdir(os.path.join(R,'app')):
    if f.startswith(('film-','clip-')) and f.endswith('.jpg'): shutil.copy(os.path.join(R,'app',f),D+f)
# Symbol
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="#0f3a2a"/>
<g transform="translate(256 256)" fill="#cfa548"><rect x="-118" y="-118" width="236" height="236"/><rect x="-118" y="-118" width="236" height="236" transform="rotate(45)"/></g>
<circle cx="256" cy="256" r="92" fill="#0f3a2a"/><circle cx="256" cy="256" r="74" fill="none" stroke="#cfa548" stroke-width="10"/>
<path d="M276 206a52 52 0 1 0 0 100 42 42 0 1 1 0-100z" fill="#cfa548"/></svg>'''
open('/tmp/icon.html','w').write('<html><body style="margin:0">'+svg.replace('<svg ','<svg width="512" height="512" ')+'</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':512,'height':512});pg.goto('file:///tmp/icon.html');pg.screenshot(path=D+'icon-512.png');b.close()
from PIL import Image
im=Image.open(D+'icon-512.png').convert('RGB');im.save(D+'icon-512.png')
im.resize((192,192),Image.LANCZOS).save(D+'icon-192.png');im.resize((180,180),Image.LANCZOS).save(D+'apple-touch-icon.png')
print('ok',sorted(os.listdir(D)))
