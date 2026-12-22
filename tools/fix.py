import os
import sys,json
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app','inhalt.js');s=open(P).read()
for o,n in json.load(open(sys.argv[1])):
    c=s.count(o)
    if c!=1: print('NICHT GEFUNDEN' if c==0 else 'MEHRFACH x%d'%c,o[:70]);continue
    s=s.replace(o,n);print('ok:',o[:60])
open(P,'w').write(s)
