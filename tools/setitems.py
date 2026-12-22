import os
import sys,re,json
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app','inhalt.js');s=open(P).read()
for cid,idx,txt in json.load(open(sys.argv[1])):
    i=s.find("{id:'%s'"%cid); a=s.find('\ns:[',i)+4; e=s.find('`],\n',a)+1
    items=re.findall(r'`((?:[^`\\]|\\.)*)`',s[a:e],flags=re.S)
    assert '`' not in txt and '${' not in txt
    if txt is None or txt=='': items.pop(idx); print(cid,idx,'gelöscht')
    else: print(cid,idx,'ALT:',re.sub('<[^>]+>','',items[idx])[:60]); items[idx]=txt
    s=s[:a]+',\n'.join('`%s`'%x for x in items)+s[e:]
open(P,'w').write(s)
