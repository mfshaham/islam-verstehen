import os
import sys,json,subprocess
from playwright.sync_api import sync_playwright
ids=json.loads(subprocess.run(['node','-e',"global.window={};require("+json.dumps(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app','inhalt.js')))+");console.log(JSON.stringify(window.INHALT.CH.map(c=>c.id)))"],capture_output=True,text=True).stdout)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(390,844),(1280,800)]:
        pg=b.new_page(viewport={'width':w,'height':h})
        pg.on('pageerror',lambda e:errs.append('JS '+str(e)[:150]))
        pg.on('console',lambda m:errs.append('console '+m.text[:150]) if m.type=='error' and 'ERR_' not in m.text and 'Failed to load' not in m.text else None)
        pg.goto('file://'+os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app','index.html')));pg.wait_for_timeout(800)
        for r in ['start','pfad','personen','quiz','filme','lexikon','quellen','stimmt']+['k-'+i for i in ids]:
            pg.evaluate("h=>location.hash=h",r);pg.wait_for_timeout(60)
            if r.startswith('k-'):
                n=pg.evaluate("()=>document.querySelector('#v-kap')?document.querySelector('#v-kap').innerText.length:0")
                if n<1500: errs.append('kurz '+r+' '+str(n))
        pg.close()
    b.close()
print(len(ids),'Kapitel geprüft;', 'Fehler:',errs[:20] if errs else 'keine')
