global.window={};require(require('path').join(__dirname,'..','app','inhalt.js'));const I=window.INHALT;
const t=h=>h.replace(/<[^>]+>/g,'').toLowerCase();const W=x=>new Set(t(x).match(/[a-zäöüß]{6,}/g)||[]);
for(const id of process.argv.slice(2)){const c=I.CH.find(x=>x.id===id);
 let hookEnd=c.s.findIndex((x,i)=>i>0&&x.startsWith('<h3>'));const hw=new Set();for(let i=1;i<hookEnd;i++)W(c.s[i]).forEach(w=>hw.add(w));
 const sc=c.s.map((x,i)=>{if(i<=hookEnd||x.startsWith('<h3>'))return[i,0];const w=W(x);let n=0;w.forEach(k=>{if(hw.has(k))n++});return[i,n]}).sort((a,b)=>b[1]-a[1]).slice(0,2);
 console.log(id,'hook bis',hookEnd,'->',sc.map(([i,n])=>i+'('+n+'): '+t(c.s[i]).slice(0,160)).join(' || '));}
