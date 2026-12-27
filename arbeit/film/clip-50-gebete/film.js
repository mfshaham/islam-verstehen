// „50 Gebete am Tag?“ – alles per Programm gezeichnet. bild(t) malt das Bild zum Zeitpunkt t.
const W=1080,H=1920,TAU=Math.PI*2;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,x)=>a+(b-a)*x,io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},out=x=>1-Math.pow(1-cl(x),3),sg=(t,a,b)=>cl((t-a)/(b-a)),fen=(t,a,b,i=.25,o=.25)=>Math.min(sm((t-a)/i),sm((b-t)/o));
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
// ---------- Zeiten
const S={};let cur=.15;for(const x of TEXT){const d=ZEITEN.d[x.id];S[x.id]={a:cur,b:cur+d,d};cur+=d+x.gap}
const TOT=Math.round(cur*30)/30;
const ME=ZEITEN.m||{},wt=(id,f)=>S[id].a+S[id].d*(f<.9&&ME[id]!=null?ME[id]:f);
const Z={ B:S.b1.a-.45, J1:wt('b1',.6)-.5, J2:wt('b1',.97), UP:S.b2.a-.05, TOP:S.c1.a+.35, GEB:wt('c1',.72), DN:S.d1.a-.35, MU:S.d1.a+1.15,
  n40:wt('e2',.5), n30:S.e4.a+.08, n20:S.e5.a+.08, n10:S.e6.a+.08, n5:wt('e7',.62), F:S.f1.a-.4, F5:wt('f1',.68), F50:wt('f2',.42), G:S.g1.a-.35, G2:S.g2.a, H:S.h1.a-.3 };
const RED=[[Z.n40,50,40],[Z.n30,40,30],[Z.n20,30,20],[Z.n10,20,10],[Z.n5,10,5]];
if(typeof document==='undefined'){module.exports={S,Z,TOT,RED}}else{
// ---------- Hilfsbilder
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
const cv=document.getElementById('c'),g=cv.getContext('2d',{alpha:false});
const glow=(r,c0,c1)=>{const[c,x]=mk(r*2,r*2),q=x.createRadialGradient(r,r,0,r,r,r);q.addColorStop(0,c0);q.addColorStop(.18,c1.replace('A','.55'));q.addColorStop(.45,c1.replace('A','.16'));q.addColorStop(1,c1.replace('A','0'));x.fillStyle=q;x.fillRect(0,0,r*2,r*2);return c};
const GG=glow(128,'rgba(255,255,240,1)','rgba(255,205,110,A)'),GW=glow(128,'rgba(255,255,255,1)','rgba(190,210,255,A)'),GS=glow(256,'rgba(255,240,215,.9)','rgba(255,188,120,A)');
const spr=(c,x,y,r,a=1)=>{if(a<=.003)return;g.globalAlpha=a;g.drawImage(c,x-r,y-r,r*2,r*2)};
function noise(w,h,cell,seed,oct=4){const r=rng(seed),o=new Float32Array(w*h);let amp=1,sum=0;for(let k=0;k<oct;k++){const c=cell>>k||1,nx=Math.ceil(w/c),ny=Math.ceil(h/c)+1,v=new Float32Array(nx*ny).map(()=>r());for(let y=0;y<h;y++)for(let x=0;x<w;x++){const fx=x/c,fy=y/c,x0=fx|0,y0=fy|0,u=sm(fx-x0),z=sm(fy-y0),a=v[y0*nx+x0%nx],b=v[y0*nx+(x0+1)%nx],d=v[(y0+1)*nx+x0%nx],e=v[(y0+1)*nx+(x0+1)%nx];o[y*w+x]+=amp*lp(lp(a,b,u),lp(d,e,u),z)}sum+=amp;amp*=.5}return o.map(q=>q/sum)}
const wolke=(()=>{const w=540,h=300,n=noise(w,h,90,7,5),[c,x]=mk(w,h),d=x.createImageData(w,h);for(let y=0;y<h;y++)for(let X=0;X<w;X++){const i=y*w+X,v=1-Math.abs(y/h*2-1),a=sm((n[i]-.38)/.3)*sm(v*1.5)*Math.min(1,sm(X/70),sm((w-X)/70));d.data.set([255,240,225,a*255],i*4)}x.putImageData(d,0,0);return c})();
const nebel=(()=>{const w=270,h=480,n=noise(w,h,135,21,5),[c,x]=mk(w,h),d=x.createImageData(w,h);for(let i=0;i<w*h;i++)d.data.set([200,180,255,sm((n[i]-.42)/.35)*150],i*4);x.putImageData(d,0,0);const[e,z]=mk(w,h*2);z.drawImage(c,0,0);z.translate(0,h*2);z.scale(1,-1);z.drawImage(c,0,0);return e})();
const korn=(()=>{const[c,x]=mk(W,H),r=rng(3),d=x.createImageData(W,H);for(let i=0;i<W*H;i++){const v=r()*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=9}x.putImageData(d,0,0);return c})();
const vig=(()=>{const[c,x]=mk(W,H),q=x.createRadialGradient(540,860,500,540,900,1230);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(3,3,14,.62)');x.fillStyle=q;x.fillRect(0,0,W,H);const p=x.createLinearGradient(0,1100,0,1920);p.addColorStop(0,'rgba(3,3,14,0)');p.addColorStop(1,'rgba(3,3,14,.45)');x.fillStyle=p;x.fillRect(0,1100,W,820);return c})();
const mix=(a,b,x)=>a.map((v,i)=>Math.round(lp(v,b[i],x)));
const SKY=[[0,[5,9,30],[14,26,62],[44,46,84]],[.22,[8,9,42],[24,20,82],[42,30,108]],[.5,[20,9,58],[58,24,104],[92,40,122]],[.78,[40,16,58],[112,46,86],[168,92,72]],[1,[66,32,22],[142,82,34],[196,130,58]]];
const sky=h=>{let i=0;while(i<SKY.length-2&&h>SKY[i+1][0])i++;const a=SKY[i],b=SKY[i+1],x=cl((h-a[0])/(b[0]-a[0]));return[1,2,3].map(k=>`rgb(${mix(a[k],b[k],x)})`)};
// ---------- Text
const MO='800 PXpx Mont',CI='700 PXpx Cinz',C8='800 PXpx Cinz',C5='500 PXpx Cinz',AM='400 PXpx Amir',GOLD='#ffd666',INK='#120c08',WH='#fff';
const F=(f,s)=>f.replace('PX',s);
const OHNE=location.search.includes('ohne'); // film.html?ohne = Bild ganz ohne Schrift (fuer andere Sprachen)
function txt(s,x,y,f,px,col,{st=0,a=1,al='center',sh=16}={}){if(a<=.003||OHNE)return;g.globalAlpha=a;g.font=F(f,px);g.textAlign=al;g.textBaseline='alphabetic';g.lineJoin='round';if(sh){g.shadowColor='rgba(8,5,12,.75)';g.shadowBlur=sh}if(st){g.lineWidth=st*2;g.strokeStyle=INK;g.strokeText(s,x,y)}g.fillStyle=col;g.fillText(s,x,y);g.shadowBlur=0;g.shadowColor='transparent'}
function pille(s,y,a,{px=38,bg='rgba(20,14,8,.78)',fg=WH,h=70}={}){if(a<=.003||OHNE)return;g.globalAlpha=a;g.font=F(MO,px);const w=g.measureText(s).width;g.fillStyle=bg;g.beginPath();g.roundRect(540-w/2-30,y,w+60,h,h/2);g.fill();txt(s,540,y+h/2+px*.36,MO,px,fg,{a,sh:0})}
// Untertitel mit mitlaufendem Wort
const CAP=[];for(const x of TEXT){if(!x.cap)continue;const s=S[x.id],hp=x.cap.split('|').map(h=>h.split(' ')),n=hp.flat().map(w=>w.replace(/[^\wäöüßÄÖÜﷺ]/g,'').length+2+(/^\d+/.test(w)?6:0)+(w==='ﷺ'?14:0)+(/[.:?!]/.test(w)?2:0)),tot=n.reduce((a,b)=>a+b,0);let i=0,c=0;const wz=ZEITEN.w&&ZEITEN.w[x.id];hp.forEach(h=>{const ws=h.map(w=>{const a=wz?s.a+wz[i][0]:s.a+s.d*c/tot;c+=n[i];const b=wz?s.a+wz[i][1]:s.a+s.d*c/tot;i++;return[w,a,b]});CAP.push(ws)})}
CAP.forEach((c,i)=>{const nx=CAP[i+1]?CAP[i+1][0][1]:1e9;c.end=Math.min(nx-.05,c[c.length-1][2]+.5)});
function untertitel(t){for(const c of CAP){if(t<c[0][1]-.05||t>=c.end)continue;const px=80;const wd=w=>{g.font=w==='ﷺ'?F(AM,96):F(MO,px);return g.measureText(w).width},sp=(g.font=F(MO,px),g.measureText(' ').width);let L=[[]],wi=0;c.forEach((w,i)=>{const b=wd(w[0]);if(wi&&wi+sp+b>880){L.push([]);wi=0}L[L.length-1].push([i,w[0],b]);wi+=(wi?sp:0)+b});let on=0;c.forEach((w,i)=>{if(w[1]-.04<=t)on=i});const p=out((t-c[0][1]+.05)/.14);let y=1370-(L.length-1)*49;for(const l of L){let x=540-(l.reduce((a,q)=>a+q[2],0)+sp*(l.length-1))/2;for(const[i,w,b]of l){txt(w,x,y+(1-p)*18+(w==='ﷺ'?6:0),w==='ﷺ'?AM:MO,w==='ﷺ'?96:px,i===on?GOLD:WH,{st:w==='ﷺ'?3:7,al:'left',a:p,sh:14});x+=b+sp}y+=99}}}
// ---------- Kamera (Hoehe ueber dem Boden, waagrecht)
const G0=380,HY=n=>1500+(n-1)*900,U=7900,M=HY(6)+120;
const KY=[[0,G0],[Z.UP,G0],[Z.TOP,U],[Z.DN,U],[Z.MU,M],[S.e1.a+.05,M],[Z.n40-.08,U],[S.e3.a-.05,U],[S.e3.a+.7,M],[Z.n30-.5,M],[Z.n30-.03,U],[(Z.n30+Z.n20)/2+.02,M+250],[Z.n20-.03,U],[(Z.n20+Z.n10)/2+.02,M+250],[Z.n10-.03,U],[Z.n10+.62,M],[Z.n5-.5,M],[Z.n5-.03,U],[1e9,U]];
const camY=t=>{let i=0;while(t>KY[i+1][0])i++;const[a,A]=KY[i],[b,B]=KY[i+1];if(A===B)return A;const x=(t-a)/(b-a);if(a===Z.UP){const e=.16,v=1/(1-e);const q=x<e?x*x/(2*e)*v:x>1-e?1-(1-x)*(1-x)/(2*e)*v:(x-e/2)*v;return lp(A,B,q)}return lp(A,B,io(x))};
const JX=3600,camX=t=>JX*io(sg(t,Z.J1,Z.J2));
// ---------- Sterne, Himmel
const R1=rng(11),STERN=Array.from({length:190},()=>[R1()*W,R1()*H,.5+R1()*R1()*2.4,R1()*6.28,.25+R1()*.5]);
function himmel(t,y,x,vy,vx){const h=cl((y-G0)/(U-G0)),c=sky(h),q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,c[0]);q.addColorStop(.5,c[1]);q.addColorStop(1,c[2]);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle=q;g.fillRect(0,0,W,H);
 g.globalCompositeOperation='screen';const ny=((y*.3)%(2*H)+2*H)%(2*H),na=.5+.5*h;g.globalAlpha=na*.8;g.drawImage(nebel,0,ny-2*H,W,2*H);g.drawImage(nebel,0,ny,W,2*H);
 g.globalCompositeOperation='lighter';const sa=1-.55*h;for(const[sx,sy,r,p,z]of STERN){const X=((sx-x*z*.25)%W+W)%W,Y=((sy+y*z*.6)%H+H)%H,a=sa*(.55+.45*Math.sin(t*1.7+p));const ly=Math.min(260,Math.abs(vy)*z*.6*.02),lx=Math.min(260,Math.abs(vx)*z*.25*.02);g.globalAlpha=a*(ly+lx>8?.55:1);if(ly+lx>3){g.strokeStyle='#dfe6ff';g.lineWidth=r*1.3;g.beginPath();g.moveTo(X-lx/2,Y-ly/2);g.lineTo(X+lx/2,Y+ly/2);g.stroke()}else{g.fillStyle='#eef2ff';g.beginPath();g.arc(X,Y,r,0,TAU);g.fill();if(r>2)spr(GW,X,Y,r*7,a*.5)}}
 g.globalCompositeOperation='source-over'}
function strahlen(t,y){const a=sm((y-6700)/1200);if(a<=0)return;const Y=800-(8560-y);g.globalCompositeOperation='lighter';spr(GS,540,Y,1150,a*.85);spr(GS,540,Y,560,a*.8);g.save();g.translate(540,Y);for(let i=0;i<22;i++){const w=i/22*TAU+t*.05+(i%3)*.1,b=.045+.03*((i*7)%5)/5;const q=g.createLinearGradient(0,0,Math.cos(w)*1500,Math.sin(w)*1500);q.addColorStop(0,'rgba(255,222,176,.28)');q.addColorStop(1,'rgba(255,196,130,0)');g.globalAlpha=a*(.55+.45*Math.sin(t*.9+i*2.1));g.fillStyle=q;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(w-b)*1500,Math.sin(w-b)*1500);g.lineTo(Math.cos(w+b)*1500,Math.sin(w+b)*1500);g.fill()}g.restore();g.globalCompositeOperation='source-over'}
// ---------- Tor je Himmel
function bogen(cx,b,w,h){const l=cx-w/2,r=cx+w/2,s=b-h*.52;g.beginPath();g.moveTo(l,b);g.lineTo(l,s);g.bezierCurveTo(l,s-h*.2,cx-w*.26,b-h*.86,cx,b-h);g.bezierCurveTo(cx+w*.26,b-h*.86,r,s-h*.2,r,s);g.lineTo(r,b)}
const TC=['#a9c8ff','#b6b8ff','#c9b0ff','#dfaefb','#f5b4dc','#ffc6a0','#ffdf9a'];
function tore(t,y){for(let n=1;n<=7;n++){const Y=800-(HY(n)-y);if(Y<-700||Y>2700)continue;const ein=sm((y-G0-80)/650);if(ein<=0)continue;const b=Y+440,fl=Math.exp(-Math.pow((HY(n)-y)/330,2)),c=TC[n-1];
  g.globalCompositeOperation='screen';for(const[k,dx]of[[1.0,-300],[1.25,330],[.9,60]]){g.globalAlpha=ein*(.34+.2*fl);g.drawImage(wolke,540-620*k+dx+Math.sin(t*.25+n+dx)*25,b-190*k,1240*k,420*k)}
  g.globalCompositeOperation='lighter';g.strokeStyle=c;bogen(540,b,660,900);const q=g.createLinearGradient(0,b-900,0,b);q.addColorStop(0,'rgba(255,230,180,.22)');q.addColorStop(1,'rgba(255,230,180,0)');g.globalAlpha=ein*(.35+.65*fl);g.fillStyle=q;g.fill();for(const[w,a]of[[44,.05],[22,.1],[10,.22],[3.5,.95]]){g.lineWidth=w;g.globalAlpha=ein*a*(.6+.4*fl);bogen(540,b,660,900);g.stroke()}g.lineWidth=2;g.globalAlpha=.5*ein;bogen(540,b,600,850);g.stroke();
  spr(GG,540,b-900,60+40*fl,.9*ein);for(const s of[-1,1]){spr(GG,540+s*330,b-468,26,.8*ein)}}
 g.globalCompositeOperation='source-over'}
// ---------- Boden: Berge, Mekka, Jerusalem
const berg=(x,k)=>k===0?150+90*Math.sin(x*.0021+1)+45*Math.sin(x*.0053+2)+18*Math.sin(x*.013):k===1?70+55*Math.sin(x*.0029+4)+28*Math.sin(x*.0071)+10*Math.sin(x*.019+1):14+12*Math.sin(x*.004)+5*Math.sin(x*.011+2);
const R2=rng(5),HAUS=[];for(let i=0;i<34;i++){const x=-120+i*40+R2()*26;if(Math.abs(x-540)<190)continue;HAUS.push([x,52+R2()*70,46+R2()*84,R2()])}
function schicht(k,x,gy,par,c){g.fillStyle=c;g.beginPath();g.moveTo(0,H);for(let X=0;X<=W+12;X+=12)g.lineTo(X,gy-berg(X+x*par,k));g.lineTo(W,H);g.fill()}
function boden(t,y,x){const gy=800+y;if(gy>H+500)return;const q=g.createLinearGradient(0,gy-620,0,gy+40);q.addColorStop(0,'rgba(220,150,80,0)');q.addColorStop(1,'rgba(240,176,98,.62)');g.globalAlpha=1;g.fillStyle=q;g.fillRect(0,gy-620,W,660);
 schicht(0,x,gy,.35,'#2a2a4c');schicht(1,x,gy,.6,'#1b1c38');const X=u=>u-x;
 // Jerusalem: Huegel, Mauer, Haeuser (kein Felsendom, der kam erst 691)
 if(x>JX-1500){g.fillStyle='#12142b';g.beginPath();g.moveTo(X(JX-300),gy+20);g.bezierCurveTo(X(JX-40),gy-40,X(JX+60),gy-170,X(JX+300),gy-180);g.lineTo(X(JX+800),gy-180);g.bezierCurveTo(X(JX+1040),gy-170,X(JX+1150),gy-30,X(JX+1400),gy+20);g.fill();
  const r=rng(9);for(let i=0;i<13;i++){const hx=JX+250+i*44,hh=60+r()*95,hw=44+r()*26;g.fillStyle=i%2?'#1a1c3a':'#20223f';g.fillRect(X(hx),gy-270-hh*.6,hw,hh+80);if(r()>.35){g.fillStyle='rgba(255,196,106,.85)';g.fillRect(X(hx)+hw*.4,gy-250-hh*.25,7,12)}}
  g.fillStyle='#12142b';g.fillRect(X(JX+190),gy-262,700,110);for(let i=0;i<25;i++)g.fillRect(X(JX+190+i*28.5),gy-280,16,20);for(const u of[190,840]){g.fillRect(X(JX+u-14),gy-330,72,180);for(let i=0;i<3;i++)g.fillRect(X(JX+u-14+i*28),gy-346,16,18)}
  g.fillStyle='rgba(255,190,100,.9)';g.beginPath();g.moveTo(X(JX+512),gy-152);g.lineTo(X(JX+512),gy-200);g.arc(X(JX+540),gy-200,28,Math.PI,0);g.lineTo(X(JX+568),gy-152);g.fill()}
 // Mekka: Haeuser und Kaaba
 if(x<1500){for(const[hx,hw,hh,z]of HAUS){g.fillStyle=z>.5?'#191b38':'#141630';g.fillRect(X(hx),gy-hh-10,hw,hh+60);if(z>.45){g.fillStyle='rgba(255,196,106,.8)';g.fillRect(X(hx)+hw*.42,gy-hh*.55,8,13)}}
  g.globalCompositeOperation='lighter';spr(GS,X(540),gy-70,330,.42);g.globalCompositeOperation='source-over';g.globalAlpha=1;
  g.fillStyle='#0a0a16';g.beginPath();g.moveTo(X(436),gy-190);g.lineTo(X(566),gy-206);g.lineTo(X(566),gy+26);g.lineTo(X(436),gy+14);g.fill();g.fillStyle='#15152a';g.beginPath();g.moveTo(X(566),gy-206);g.lineTo(X(652),gy-188);g.lineTo(X(652),gy+12);g.lineTo(X(566),gy+26);g.fill();
  g.strokeStyle='rgba(255,214,140,.5)';g.lineWidth=2;g.beginPath();g.moveTo(X(436),gy-190);g.lineTo(X(566),gy-206);g.lineTo(X(652),gy-188);g.moveTo(X(566),gy-206);g.lineTo(X(566),gy+24);g.stroke();g.strokeStyle='rgba(255,255,255,.045)';for(let i=1;i<6;i++){g.beginPath();g.moveTo(X(436+i*21),gy-192-i*2.4);g.lineTo(X(436+i*21),gy+14+i*2);g.stroke()}}
 g.globalAlpha=1;schicht(2,x,gy+22,1,'#0b0c1c')}
// ---------- Licht (steht fuer die Reise, keine Figur)
const LW=t=>{const s=sm(sg(t,Z.B+.3,Z.B+1.7));return[camX(t)+540+Math.sin(t*1.3)*6*s,camY(t)+lp(-330,0,s)+Math.sin(t*1.9)*7]};
function licht(t,a){if(a<=0)return;const cy=camY(t),cx=camX(t);g.globalCompositeOperation='lighter';for(let k=90;k>0;k--){const[x,y]=LW(t-k*.0042),X=x-cx,Y=800-(y-cy);if(X<-200||Y>H+200)continue;const f=1-k/90;spr(GG,X,Y,26+44*f,a*.085*f)}const[x,y]=LW(t),X=x-cx,Y=800-(y-cy),p=1+.05*Math.sin(t*5);spr(GS,X,Y,300*p,a*.6);spr(GG,X,Y,130*p,a);spr(GG,X,Y,64,a);g.globalCompositeOperation='source-over'}
// ---------- Ring aus Gebeten
const RA=(i,n)=>i/n*TAU-Math.PI/2;
const pop=(t,t0)=>t<t0?0:1+.32*Math.exp(-(t-t0)*8)*Math.cos((t-t0)*16);
function punkt(x,y,a,r=1,t=0,i=0){spr(GG,x,y,(34+4*Math.sin(t*3+i*1.7))*r,a);spr(GG,x,y,15*r,a)}
function zahl(n,x,y,px,a,s){if(a<=.003||s<=0)return;g.save();g.translate(x,y);g.scale(s,s);txt(String(n),0,px*.36,MO,px,GOLD,{st:9,a,sh:26});g.restore()}
function ring(t,n,cx,cy,R,a,o={}){g.globalCompositeOperation='lighter';g.strokeStyle='rgba(255,214,120,.5)';g.lineWidth=2;g.globalAlpha=a*.5;g.beginPath();g.arc(cx,cy,R,0,TAU);g.stroke();const w=(o.w||0);for(let i=0;i<n;i++){const q=o.p?o.p(i):null,an=(q&&q.an!=null?q.an:RA(i,n))+w,x=q&&q.x!=null?q.x:cx+Math.cos(an)*R,y=q&&q.y!=null?q.y:cy+Math.sin(an)*R;punkt(x,y,a*(q&&q.a!=null?q.a:1),n<=5?1.9:n<=10?1.45:n<=20?1.2:1,t,i)}g.globalCompositeOperation='source-over'}
// ---------- Tag (fuenf Zeiten)
const tagbild=(()=>{const[c,x]=mk(W,H),q=x.createLinearGradient(0,0,W,0);[[0,'#3c3566'],[.12,'#a86c78'],[.24,'#c79a86'],[.38,'#6d97bb'],[.52,'#5f94c2'],[.64,'#8a9bab'],[.76,'#c9794f'],[.86,'#6b3f66'],[1,'#15173a']].forEach(([a,b])=>q.addColorStop(a,b));x.fillStyle=q;x.fillRect(0,0,W,H);const p=x.createLinearGradient(0,0,0,H);p.addColorStop(0,'rgba(7,8,32,.96)');p.addColorStop(.2,'rgba(8,9,36,.78)');p.addColorStop(.45,'rgba(10,10,40,.34)');p.addColorStop(.6,'rgba(255,225,185,.16)');p.addColorStop(.66,'rgba(10,8,24,.2)');p.addColorStop(1,'rgba(6,6,18,.95)');x.fillStyle=p;x.fillRect(0,0,W,H);x.globalAlpha=.2;x.globalCompositeOperation='screen';for(const[a,b,k]of[[-200,560,1],[420,700,1.1],[120,860,.8],[640,480,.8]])x.drawImage(wolke,a,b,900*k,300*k);x.globalCompositeOperation='source-over';x.globalAlpha=1;for(const[k,gy,f]of[[0,1235,'#23214a'],[1,1240,'#171733'],[2,1262,'#0b0c1c']]){x.fillStyle=f;x.beginPath();x.moveTo(0,H);for(let X=0;X<=W+12;X+=12)x.lineTo(X,gy-berg(X+5200,k)*.8);x.lineTo(W,H);x.fill()}return c})();
const FUENF=[['Fadschr','Morgen',138,945],['Dhuhr','Mittag',338,760],['Asr','Nachmittag',540,690],['Maghrib','Abend',742,760],['Ischa','Nacht',942,945]];
function tag(t){const a=sm(sg(t,Z.F,Z.F+.55));if(a<=0)return;g.globalAlpha=a;g.drawImage(tagbild,-20+Math.sin(t*.2)*8,-10,W+40,H+20);
 const d=sm(sg(t,Z.F50-.1,Z.F50+.5));if(d>0){g.globalAlpha=d*.62;g.fillStyle='#0a0a22';g.fillRect(0,0,W,H)}
 g.strokeStyle='rgba(255,240,205,.55)';g.lineWidth=3;g.setLineDash([4,16]);g.globalAlpha=a*(1-d);g.beginPath();g.moveTo(60,1080);g.bezierCurveTo(220,560,860,560,1020,1080);g.stroke();g.setLineDash([]);
 const s0=i=>{const an=RA(i,5);return[540+Math.cos(an)*250,800+Math.sin(an)*250]},ord=[4,0,1,2,3].map((_,i)=>i),src=[3,4,0,1,2];
 g.globalCompositeOperation='lighter';FUENF.forEach(([n,z,x,y],i)=>{const q=io(sg(t,Z.F+.1+i*.05,Z.F+.95+i*.05)),b=s0(src[i]),X=lp(b[0],x,q),Y=lp(b[1],y,q)-Math.sin(q*Math.PI)*40;const al=1-sm(sg(t,Z.F50,Z.F50+.25));if(al>0){spr(GS,X,Y,120*pop(t,Z.F5+i*.13)+40,al*.7);punkt(X,Y,al,2.1,t,i)}});g.globalCompositeOperation='source-over';
 FUENF.forEach(([n,z,x,y],i)=>{const t0=Z.F5+i*.13,k=out(sg(t,t0,t0+.22))*(1-sm(sg(t,Z.F50-.12,Z.F50+.12)));txt(n,x,y+92+(1-k)*16,MO,44,WH,{st:5,a:k});txt(z,x,y+134+(1-k)*16,MO,29,'#ffe7b0',{st:4,a:k})});
 // aus 5 werden 50
 if(t>Z.F50-.02){const R=335;ring(t,50,540,760,R,1,{w:(t-Z.F50)*.05,p:i=>{const f=FUENF[(i/10)|0],q=io(sg(t,Z.F50+(i%10)*.022,Z.F50+.75+(i%10)*.03)),an=RA(((i%10)*5+((i/10)|0)),50)+(t-Z.F50)*.05,x=540+Math.cos(an)*R,y=760+Math.sin(an)*R;return{x:lp(f[2],x,q)+Math.sin(q*Math.PI)*Math.cos(i*2.4)*70,y:lp(f[3],y,q)+Math.sin(q*Math.PI)*Math.sin(i*2.4)*70}}});
  const c=Math.round(lp(5,50,out(sg(t,Z.F50+.05,Z.F50+.7))));zahl(c,540,760,300,1,c<50?1:pop(t,Z.F50+.7)||1);const l=sm(sg(t,S.f3.a,S.f3.a+.3));txt('5 Gebete',540,560,MO,54,WH,{st:6,a:l});txt('im Lohn',540,935,MO,54,WH,{st:6,a:sm(sg(t,wt('f3',.5),wt('f3',.5)+.3))})}
 g.globalCompositeOperation='lighter';const f=t>Z.F50?Math.exp(-(t-Z.F50-.6)*(t-Z.F50-.6)*30):0;spr(GS,540,760,900,f*.7);g.globalCompositeOperation='source-over'}
// ---------- Tafeln
function mond(x,y,r,a){g.globalAlpha=a;g.globalCompositeOperation='lighter';spr(GW,x,y,r*4,a*.4);g.globalCompositeOperation='source-over';g.globalAlpha=a;g.fillStyle='#f6ecd0';g.beginPath();g.arc(x,y,r,Math.PI*.5,Math.PI*1.5);g.ellipse(x,y,r*.62,r,0,Math.PI*1.5,Math.PI*.5,true);g.fill()}
function zeile(y,ic,k1,k2,a){if(a<=0)return;const x=lp(60,0,a);g.globalAlpha=a;g.fillStyle='rgba(12,14,38,.82)';g.strokeStyle='rgba(255,214,130,.55)';g.lineWidth=3;g.beginPath();g.roundRect(90+x,y,900,190,36);g.fill();g.stroke();g.fillStyle=ic==='ja'?'#3fae7a':'#d99a3a';g.beginPath();g.arc(196+x,y+95,56,0,TAU);g.fill();if(ic==='ja'){g.strokeStyle='#fff';g.lineWidth=13;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(170+x,y+97);g.lineTo(190+x,y+117);g.lineTo(224+x,y+74);g.stroke();g.lineCap='butt'}else txt('?',196+x,y+122,MO,76,WH,{a,sh:0});txt(k1,286+x,y+84,MO,52,WH,{al:'left',a,sh:0});txt(k2,286+x,y+146,MO,40,'#ffe3a4',{al:'left',a,sh:0})}
function nachtbild(t,k){himmel(t,G0,7000+t*14,0,0);boden(t,G0+k,7000+t*14)}
function stimmt(t){const a=sm(sg(t,Z.G,Z.G+.4));if(a<=0)return;g.save();nachtbild(t,-60);g.restore();mond(850,330,54,.95);pille('Stimmt das?',470,1,{px:44,bg:GOLD,fg:INK,h:80});const p=out(sg(t,S.g1.a-.05,S.g1.a+.25));txt('War das am',540,660,MO,96,WH,{st:9,a:p});txt('27. Radschab?',540,772,MO,96,WH,{st:9,a:p});zeile(880,'ja','Die Nachtreise','steht im Koran (17:1)',out(sg(t,Z.G2+.05,Z.G2+.4)));zeile(1100,'?','Der genaue Tag','ist nicht sicher überliefert',out(sg(t,wt('g2',.52),wt('g2',.52)+.35)))}
function ende(t){const a=sm(sg(t,Z.H,Z.H+.4));if(a<=0)return;g.globalAlpha=1;nachtbild(t,-60);const p=(d)=>out(sg(t,S.h1.a+d,S.h1.a+d+.3));txt('Welches der 5',540,420,MO,96,GOLD,{st:9,a:p(-.05)});txt('fällt dir am',540,530,MO,96,GOLD,{st:9,a:p(.05)});txt('schwersten?',540,640,MO,96,GOLD,{st:9,a:p(.15)});txt('Schreib es in die Kommentare',540,730,MO,46,WH,{a:p(.9)});txt('Zakiya',540,960,C8,170,'#ffe2a0',{a:p(1.5),sh:30});txt('Islam lernen, von Anfang an',540,1040,C5,50,'#f0f0eb',{a:p(1.7)});txt('Folge uns für den ganzen Weg',540,1140,MO,46,WH,{a:p(1.9)});txt('Koran 17:1 · Bukhari 349, 3207, 3887 · Muslim 162, 173',540,1300,MO,31,'#f0f0eb',{a:p(2.1)});txt('Bilder und Stimme mit KI erstellt',540,1352,MO,28,'#cdcdd6',{a:p(2.1)})}
// ---------- Hauptbild
const NAMEN=['Adam','Yahya und Isa','Yusuf','Idris','Harun','Musa','Ibrahim'];
function bild(t){g.globalCompositeOperation='source-over';g.globalAlpha=1;g.shadowBlur=0;
 if(t<Z.G+.45){
  if(t<Z.F+.6){const y=camY(t),x=camX(t),e=1/60,vy=(camY(t+e)-camY(t-e))*30,vx=(camX(t+e)-camX(t-e))*30;himmel(t,y,x,vy,vx);strahlen(t,y);boden(t,y,x);tore(t,y);
   const inR=Z.GEB;licht(t,sm(sg(t,Z.B+.2,Z.B+.6))*(1-sm(sg(t,inR+.1,inR+.7))));
   // Hook-Ring
   if(t<Z.B+.85){const q=io(sg(t,Z.B,Z.B+.75)),R=lp(345,0,q),cy=lp(800,1130,q);ring(t,50,540,cy,R,1-sm(sg(t,Z.B+.6,Z.B+.85)),{w:t*.09+q*2.2,p:i=>({a:sm((t+.35-i*.016)/.12)})});
     // Sonne und Mond laufen um den Ring: ein ganzer Tag
     const w=-Math.PI/2+sg(t,S.a2.a-.1,S.a3.b)*TAU*1.25,v=sm(sg(t,S.a2.a-.2,S.a2.a+.1))*(1-sm(sg(t,Z.B-.1,Z.B+.15)));if(v>0){g.globalCompositeOperation='lighter';const sx=540+Math.cos(w)*445,sy=800+Math.sin(w)*445;spr(GS,sx,sy,130,v);spr(GG,sx,sy,60,v);g.globalCompositeOperation='source-over';mond(540-Math.cos(w)*445,800-Math.sin(w)*445,34,v)}
     zahl(50,540,cy,310,1-sm(sg(t,Z.B,Z.B+.3)),(t<.1?1:pop(t,0))*(1-.5*q))}
   // Ring auf der Reise
   if(t>=Z.GEB-.05&&t<Z.F+.6){const k=RED.filter(r=>t>=r[0]),L=k[k.length-1],n=L?L[2]:50,n0=L?L[1]:50,dt=L?t-L[0]:9,R=250,w=t*.12,cy=800;
     ring(t,n,540,cy,R,1-sm(sg(t,Z.F,Z.F+.3))*1,{w,p:i=>{if(!L){const q=out(sg(t,Z.GEB+i*.012,Z.GEB+.55+i*.012)),an=RA(i,50)+w;return{x:lp(540,540+Math.cos(an)*R,q),y:lp(240,cy+Math.sin(an)*R,q),a:sm(sg(t,Z.GEB+i*.012,Z.GEB+.1+i*.012))}}return{an:lp(RA(i,n0),RA(i,n),io(dt/.45))}}});
     if(L&&dt<1){g.globalCompositeOperation='lighter';for(let i=n;i<n0;i++){const an=RA(i,n0)+w,d=out(dt/.95)*760,x=540+Math.cos(an)*(R+d),y=cy+Math.sin(an)*(R+d)-d*.25,al=Math.pow(1-dt,1.5);punkt(x,y,al,1,t,i);g.globalAlpha=al*.6;g.strokeStyle='#ffd98a';g.lineWidth=4;g.beginPath();g.moveTo(x,y);g.lineTo(x-Math.cos(an)*70*(1-dt*.6),y-Math.sin(an)*70*(1-dt*.6));g.stroke()}spr(GS,540,cy,820,.75*Math.exp(-dt*6));g.globalCompositeOperation='source-over'}
     const a=(1-sm(sg(t,Z.F,Z.F+.3)));zahl(n,540,cy,n===5?270:220,a*sm(sg(t,Z.GEB+.25,Z.GEB+.4)),L?pop(t,L[0]):pop(t,Z.GEB+.3))}
   // Schilder
   if(t<Z.B+.2){const a=1-sm(sg(t,Z.B-.1,Z.B+.15));txt('50 Gebete',540,300,MO,112,GOLD,{st:9,a,sh:22});txt('am Tag?',540,418,MO,112,GOLD,{st:9,a,sh:22})}
   {const a=fen(t,S.b1.a+.1,Z.UP+.35);pille('Koran 17:1 · Muslim 162',210,a)}
   {const a=fen(t,Z.B+.9,Z.J1+.25);txt('Mekka',540,400,CI,92,'#ffe2a0',{a,sh:24})}{const a=fen(t,Z.J2-.45,Z.UP+.45);txt('Jerusalem',540,400,CI,92,'#ffe2a0',{a,sh:24})}
   txt('Bukhari 3207, 3887 · Muslim 162',540,1470,MO,32,'#fff',{a:fen(t,Z.UP+.5,Z.TOP+.2),sh:18});if(t>Z.UP&&t<Z.TOP){for(let n=1;n<=7;n++){const d=(y-HY(n)+430)/900;if(d>=0&&d<1){const k=out(d/.18)*(1-sm((d-.86)/.14));pille(n+'. Himmel',210,k,{px:40});txt(NAMEN[n-1],540,392,CI,n===2?84:104,'#ffe9bd',{a:k,sh:26});txt(n===2?'Friede sei mit ihnen':'Friede sei mit ihm',540,440,MO,32,'#fff',{a:k,sh:18})}}}
   if(t>Z.MU-.5&&t<Z.F){const m=sm(1-Math.abs(y-M)/600);pille('Bukhari 3207, 3887',200,fen(t,Z.MU-.3,Z.F-.05));const am=t<S.e1.a+.4?sm(sg(t,Z.MU-.4,Z.MU))*(1-sm(sg(t,S.e1.a,S.e1.a+.3))):m*(t<Z.n30?1:.0);txt('Musa',540,350,CI,100,'#ffe9bd',{a:am,sh:30});txt('Friede sei mit ihm',540,400,MO,32,'#fff',{a:am,sh:18})}
  }
  tag(t);if(t>Z.F+.5)pille('Bukhari 349',210,fen(t,Z.F+.5,Z.G+.1))}
 if(t>Z.G){const a=sm(sg(t,Z.G,Z.G+.4));if(a<1){const[c,x]=blend;x.drawImage(cv,0,0);stimmt(t);g.globalAlpha=1-a;g.globalCompositeOperation='source-over';g.drawImage(c,0,0)}else if(t<Z.H+.4)stimmt(t)}
 if(t>Z.H){const a=sm(sg(t,Z.H,Z.H+.4));if(a<1){const[c,x]=blend;x.drawImage(cv,0,0);ende(t);g.globalAlpha=1-a;g.globalCompositeOperation='source-over';g.drawImage(c,0,0)}else ende(t)}
 // Staub, Rand, Korn, Untertitel
 g.globalCompositeOperation='lighter';for(let i=0;i<26;i++){const[sx,sy,r,p]=STERN[i],Y=((sy-t*(18+p*5)+(t<Z.F?camY(t):0)*.9)%H+H)%H;spr(GG,(sx+Math.sin(t*.6+p)*30+W)%W,Y,5+r*4,.34*(.6+.4*Math.sin(t*2+p)))}
 g.globalCompositeOperation='source-over';g.globalAlpha=t<Z.F+.6?1-.75*sm((camY(t)-6400)/1300)*(1-sm(sg(t,Z.F,Z.F+.5))):1;g.drawImage(vig,0,0);g.globalAlpha=1;g.drawImage(korn,0,0);untertitel(t);
 const z=sm(sg(t,TOT-.25,TOT-.02));if(z>0){g.globalAlpha=z;g.fillStyle='#000';g.fillRect(0,0,W,H)}g.globalAlpha=1}
const blend=mk(W,H);
window.bild=bild;window.TOT=TOT;window.jpg=(t,q=.92)=>{bild(t);return cv.toDataURL('image/jpeg',q)};
}
