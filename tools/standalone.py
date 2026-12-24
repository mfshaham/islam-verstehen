import os
# Baut eine einzelne HTML-Datei, die ohne Claude und ohne Internet läuft
import re,urllib.parse,datetime
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');B=os.path.join(R,'app')+'/'
h=open(B+'index.html').read(); js=open(B+'inhalt.js').read()
assert '</script' not in js and '<!--' not in js
icon='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#0f3a2a"/><path d="M62 22a30 30 0 1 0 0 56 24 24 0 1 1 0-56z" fill="#cfa548"/><path d="M70 38l3 8 8 1-6 5 2 8-7-4-7 4 2-8-6-5 8-1z" fill="#cfa548"/></svg>'
head=('<link rel="icon" href="data:image/svg+xml,%s">\n<meta name="theme-color" content="#0f3a2a">\n'
      '<meta name="description" content="Zakiya: Die ganze Geschichte des Islams: Propheten, Mohammed, Sunniten und Schiiten, Alltag und Ende der Zeit. Mit Filmen und Quellen.">\n'
      '<style>#shareChap{display:none!important}</style>')%urllib.parse.quote(icon)
a='<link rel="artifact-thumbnail" href="thumb.jpg">'; assert h.count(a)==1; h=h.replace(a,head)
a='<script src="inhalt.js"></script>'; assert h.count(a)==1; h=h.replace(a,'<script>\n'+js+'\n</script>')
a='<a href="#ki" data-v="ki"><svg viewBox="0 0 24 24"><path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/></svg>KI-Helfer</a>'; assert h.count(a)==1
h=h.replace(a,'<a href="#quiz" data-v="quiz"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/></svg>Quiz</a>')
a="['ki','ki','KI-Helfer','var(--gold)'],"; assert h.count(a)==1; h=h.replace(a,'')
os.makedirs(os.path.join(R,'docs'),exist_ok=True);out=os.path.join(R,'docs','Zakiya.html'); open(out,'w').write(h); print(out, round(len(h.encode())/1024),'KB')
# alter Link führt zur neuen Datei
open(os.path.join(R,'docs','Islam-verstehen.html'),'w').write('<!DOCTYPE html><html lang="de"><meta charset="utf-8"><title>Zakiya</title><meta http-equiv="refresh" content="0;url=Zakiya.html"><p>Die App heißt jetzt Zakiya: <a href="Zakiya.html">hier öffnen</a></p></html>')
