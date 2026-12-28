import os
import sys,json,re
# python3 newch.py <meta.json>  -> fügt neues Kapitel vor meta["before"] ein
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app','inhalt.js');s=open(P).read()
m=json.load(open(sys.argv[1]))
assert "{id:'%s'"%m['id'] not in s, 'gibt es schon'
def js(x): return "'"+x.replace('\\','\\\\').replace("'","\\'")+"'"
items=[]
for b in [b.strip() for b in open(m['story']).read().split('\n\n') if b.strip()]:
    if b.startswith('## '): items.append('<h3>%s</h3>'%b[3:].strip());continue
    t=' '.join(l.strip() for l in b.split('\n'));assert '`' not in t and '${' not in t, b;items.append(t)
o="{id:%s,cq:%s,kg:%s,p:%s,y:%s,e:%s,t:%s,\nmk:%s,\ns:[%s],\n%sf:[%s]}, "%(
 js(m['id']),json.dumps(m['cq'],ensure_ascii=False),json.dumps(m['kg'],ensure_ascii=False),js(m['p']),js(m['y']),js(m['e']),js(m['t']),js(m['mk']),
 ',\n'.join('`%s`'%x for x in items),('diff:true,\n' if m.get('diff') else '')+('beleg:true,\n' if m.get('beleg') else ''),m['f'])
i=s.find("{id:'%s'"%m['before']);assert i>0
s=s[:i]+o+s[i:];open(P,'w').write(s);print(m['id'],'eingefügt vor',m['before'],'Absätze',len(items))
