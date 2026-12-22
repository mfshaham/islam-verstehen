import os
import sys,re
cid,src=sys.argv[1],sys.argv[2]
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app','inhalt.js');s=open(P).read()
i=s.find("{id:'%s'"%cid); assert i>=0
a=s.find('\ns:[',i)+4; e=s.find('`],\n',a)+1; n=s.find("{id:'",i+5); assert a>4 and e>a and (n<0 or n>e)
old=s[a:e]; items=re.findall(r'`((?:[^`\\]|\\.)*)`',old,flags=re.S)
used=set();new=[];blocks=[b.strip() for b in open(src).read().split('\n\n') if b.strip()]
for b in blocks:
    if b.startswith('@@'): k=int(b[2:]);used.add(k);new.append(items[k]);continue
    if b.startswith('## '): new.append('<h3>%s</h3>'%b[3:].strip());continue
    t=' '.join(l.strip() for l in b.split('\n'));assert '`' not in t and '${' not in t, b;new.append(t)
s=s[:a]+',\n'.join('`%s`'%x for x in new)+s[e:]
open(P,'w').write(s);print(cid,'alt',len(items),'neu',len(new),'nicht übernommen:',[k for k in range(len(items)) if k not in used])
