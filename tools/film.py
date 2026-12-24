#!/usr/bin/env python3
"""Filme sprachunabhängig speichern. Aufrufe im Projektordner:
  python3 tools/film.py bau <ordner>             drehbuch.de.txt -> szenen.json (ohne Sprache) + text/de.json
  python3 tools/film.py saetze <ordner>          Sätze mit Nummern zeigen (z. B. für den Clip)
  python3 tools/film.py pruef [<ordner>]         prüft alle Sprachen gegen szenen.json
  python3 tools/film.py srt <ordner> <sprache>   Untertitel aus zeiten.json + text/<sprache>.json (Film und Clip)
  python3 tools/film.py doc <ordner>             Drehbuch als Markdown ausgeben"""
import sys,re,json,os,glob
B='arbeit/film/';WPM=90
def J(p): return json.load(open(p,encoding='utf-8'))
def S(p,x):
    os.makedirs(os.path.dirname(p),exist_ok=True);json.dump(x,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def lies(d):
    t=open(f'{B}{d}/drehbuch.de.txt',encoding='utf-8').read();titel=t.split('\n',1)[0][2:].strip();out=[]
    for n,b in enumerate(re.split(r'^## ',t,flags=re.M)[1:],1):
        h,*r=b.strip().split('\n');f={'text':''}
        for z in r:
            m=re.match(r'(Bild|Ton|Quelle): (.*)',z)
            if m: f[m[1].lower()]=m[2]
            else: f['text']+=(' ' if f['text'] else '')+z.strip()
        assert all(k in f for k in('bild','ton','quelle')),h
        s=[x for x in re.split(r'(?<=[.!?:…])\s+',f['text']) if x]
        out.append(dict(id=str(n),titel=h.strip(),saetze={f'{n}.{i:02}':x for i,x in enumerate(s,1)},**f))
    return titel,out
def mmss(s): return f'{int(s//60)}:{int(s%60):02}'
def zeiten(sz):
    t=0
    for s in sz: d=len(s['text'].split())/WPM*60;yield t,t+d;t+=d
def bau(d):
    titel,sz=lies(d);p=f'{B}{d}/szenen.json';alt=J(p) if os.path.exists(p) else {}
    neu={**{k:v for k,v in alt.items() if k not in('szenen',)},'ordner':d,'szenen':[]};old={s['id']:s for s in alt.get('szenen',[])}
    for s,(a,b) in zip(sz,zeiten(sz)):
        neu['szenen'].append({**{k:v for k,v in old.get(s['id'],{}).items() if k in('start','ende')},'id':s['id'],'plan_start':round(a,1),'plan_ende':round(b,1),'bild':s['bild'],'ton':s['ton'],'quelle':s['quelle'],'saetze':list(s['saetze'])})
    S(p,neu);q=f'{B}{d}/text/de.json';at=J(q) if os.path.exists(q) else {}
    S(q,{**at,'sprache':'de','titel':titel,'szenentitel':{s['id']:s['titel'] for s in sz},'saetze':{k:v for s in sz for k,v in s['saetze'].items()}})
    w=sum(len(s['text'].split()) for s in sz);print(d,len(sz),'Szenen',w,'Wörter, etwa',mmss(w/WPM*60),'Minuten')
def pruef(ds):
    ok=True
    for d in ds:
        z=J(f'{B}{d}/szenen.json');soll=[i for s in z['szenen'] for i in s['saetze']];clip=z.get('clip',{}).get('saetze',[])
        f=[i for i in clip if i not in soll]
        if f: ok=False;print(d,'Clip-Satz unbekannt',f)
        for q in sorted(glob.glob(f'{B}{d}/text/*.json')):
            t=J(q);fehlt=[i for i in soll if not t['saetze'].get(i,'').strip()];zu=[i for i in t['saetze'] if i not in soll]
            if clip and not t.get('clip_haken'): fehlt.append('clip_haken')
            if fehlt or zu: ok=False
            print(d,os.path.basename(q),'OK' if not(fehlt or zu) else f'FEHLT {fehlt} ZUVIEL {zu}',len(soll),'Sätze, Clip',len(clip))
        if os.path.exists(f'{B}{d}/zeiten.json'):
            f=[i for i in soll if i not in J(f'{B}{d}/zeiten.json')['film']]
            if f: ok=False;print(d,'ohne Zeit',f)
    print('Alles in Ordnung' if ok else 'FEHLER');sys.exit(0 if ok else 1)
def umbruch(s,n=42):
    if len(s)<=n: return s
    w=s.split(' ');i=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(' '.join(w[i:]))));return ' '.join(w[:i])+'\n'+' '.join(w[i:])
def srt(d,l):
    """Untertitel. Kurze Sätze bleiben etwas länger stehen (mind. 1,2 s, 15 Zeichen pro Sekunde), nie bis in den nächsten Satz.
    Andere Sprachen übersetzen auch die deutsche Schrift im Bild (zeiten.json: schrift_film)."""
    f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000);q=J(f'{B}{d}/text/{l}.json');t=q['saetze'];z=J(f'{B}{d}/zeiten.json')
    for w in('film','clip'):
        if w not in z: continue
        r=[(a,b,umbruch(t[i])) for i,(a,b) in z[w].items()]
        if l!='de': r+=[(x['von'],x['bis'],'\n'.join(re.sub(r'(\w+):(\d+)',lambda m:q[m[1]][int(m[2])],y) for y in x['text'])) for x in z.get('schrift_'+w,[])]
        r.sort();o=f'{B}{d}/untertitel/{w}.{l}.srt';os.makedirs(os.path.dirname(o),exist_ok=True)
        e=[max(b,min(max(b,a+max(1.2,len(s)/15)),(r[n+1][0]-.08) if n+1<len(r) else z.get('laenge_'+w,1e9))) for n,(a,b,s) in enumerate(r)]
        open(o,'w',encoding='utf-8').write(''.join(f'{n}\n{f(a)} --> {f(x)}\n{s}\n\n' for n,((a,b,s),x) in enumerate(zip(r,e),1)))
        v=[(round(len(s)/(x-a)),s) for (a,b,s),x in zip(r,e) if len(s)/(x-a)>20];print(o,len(r),'Einträge, schnellste:',sorted(v,reverse=True)[:4] or 'alle gut lesbar')
def doc(d):
    titel,sz=lies(d)
    for s,(a,b) in zip(sz,zeiten(sz)): print(f"## {s['id']}. {s['titel']} ({mmss(a)}–{mmss(b)})\n\n{s['text']}\n\n**Bild:** {s['bild']}\n\n**Ton:** {s['ton']}\n\n**Quelle:** {s['quelle']}\n")
a=sys.argv[1:]
if not a: print(__doc__)
elif a[0]=='bau': bau(a[1])
elif a[0]=='saetze':
    for k,v in J(f'{B}{a[1]}/text/de.json')['saetze'].items(): print(k,v)
elif a[0]=='pruef': pruef(a[1:] or sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(B+'*/szenen.json')))
elif a[0]=='srt': srt(a[1],a[2])
elif a[0]=='doc': doc(a[1])
