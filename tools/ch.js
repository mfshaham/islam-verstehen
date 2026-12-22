global.window={};require(require('path').join(__dirname,'..','app','inhalt.js'));const I=window.INHALT;
const c=I.CH.find(x=>x.id===process.argv[2]);const t=h=>String(h).replace(/<br>/g,' ').replace(/<[^>]+>/g,'').replace(/\s+/g,' ').trim();
console.log('# '+c.id+' | '+t(c.t)+' | '+t(c.y));c.s.forEach((x,i)=>console.log(i+': '+t(x)));
console.log('KG: '+c.kg.map(t).join(' / '));console.log('CQ: '+t(c.cq[0])+' -> '+t(c.cq[1][c.cq[2]]));
console.log('F: '+c.f.map(f=>f[0]+':'+t(f[1])+' ['+t(f[2])+']').join(' ; '));
