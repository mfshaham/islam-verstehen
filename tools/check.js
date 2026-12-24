global.window={};require(require('path').join(__dirname,'..','app','inhalt.js'));const I=window.INHALT;const err=[];
const ids=new Set(I.CH.map(c=>c.id));
I.CH.forEach(c=>{['id','t','s','f','kg','cq'].forEach(k=>{if(!c[k])err.push(c.id+' fehlt '+k)});
 c.s.forEach((x,i)=>{if(typeof x!=='string'||!x.trim())err.push(c.id+' s'+i+' leer')});
 for(let i=0;i<c.f.length;i++){const f=c.f[i];if(!f||f.length!==3||!'gyr'.includes(f[0]))err.push(c.id+' f'+i+' kaputt')}
 if(!Array.isArray(c.cq[1])||c.cq[2]>=c.cq[1].length)err.push(c.id+' cq kaputt');
 const open=(c.s.join('').match(/<b[ >]/g)||[]).length,close=(c.s.join('').match(/<\/b>/g)||[]).length;if(open!==close)err.push(c.id+' <b> ungleich');
});
I.PERS.forEach(p=>(p[5]||[]).forEach(r=>{if(!ids.has(r))err.push('Person '+p[0]+' verweist auf '+r)}));
I.SERIE.folgen.forEach(f=>{const n='Folge '+f.nr;if(!ids.has(f.ch))err.push(n+' verweist auf '+f.ch);if(!/^\d{4}-\d\d-\d\d$/.test(f.datum))err.push(n+' Datum');
 [f.film,f.clip].filter(Boolean).forEach(v=>{if(v.yt&&!/^[\w-]{11}$/.test(v.yt))err.push(n+' YouTube-Kennung');if(!/^\d{4}-\d\d-\d\d$/.test(v.stand)||!v.dauer)err.push(n+' Fassung ohne Datum oder Dauer');['klein','hd','bild'].forEach(k=>{if(!/^https:\/\//.test(v[k]||''))err.push(n+' '+k+' fehlt')})});if(f.film&&!f.q)err.push(n+' ohne Quellen')});
I.STIMMT.forEach(m=>{const n='Stimmt das „'+m.t+'“';if(!ids.has(m.ch))err.push(n+' verweist auf '+m.ch);if(!['ja','halb','bibel','schwach','volk'].includes(m.u))err.push(n+' Urteil');if(!m.a||!m.q)err.push(n+' ohne Text oder Quelle')});
console.log('Kapitel',I.CH.length,'Personen',I.PERS.length,'Begriffe',I.LEX.length,'Quiz',I.QZ.length,'Stimmt das',I.STIMMT.length);
console.log(err.length?err.join('\n'):'Keine Datenfehler');
