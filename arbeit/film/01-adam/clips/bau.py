"""python3 bau.py check|voll|ton <clip>   Zeitplan, Untertitel, Bild und Ton eines Kurzclips"""
import sys,os,json,subprocess,time
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
from engine9 import *
from clips import CLIPS,V,SEG
src=open('post.py').read();ns={};exec(src[src.index('TX='):src.index('o,v,L=build()')],ns);TX={k:[x.replace(' …','…') for x in v] for k,v in ns['TX'].items()}
A=json.load(open('asr.json'));A['4']=A['4'][15:]
A['4a']=[[0,.24,''],[.24,.7,''],[.7,.96,''],[.96,1.26,''],[1.26,1.98,''],[2.18,2.6,''],[2.6,2.74,''],[2.74,3.2,''],[3.2,3.44,''],[3.44,3.9,''],[4.38,4.68,''],[4.68,5.44,''],[5.84,6.04,''],[6.04,6.24,''],[6.24,6.94,'']]
A['6b']=[[0,.2,''],[.2,.6,''],[.97,1.36,''],[1.36,1.66,''],[2.14,2.36,''],[2.36,2.65,'']]
def words(s):
    k,j=s.split('.');j=int(j);n=[len(x.split()) for x in TX[k]];i=sum(n[:j-1]);assert k in('6',) or len(A[k])==sum(n),(k,len(A[k]),sum(n));return A[k][i:i+n[j-1]]
def teile(w,m=25):
    """Woerter in gut lesbare Haeppchen: hoechstens 2 Zeilen, moeglichst gleich lang"""
    n=len(w);L=lambda a,b:len(' '.join(x[2] for x in w[a:b]));best=[1e9]*(n+1);best[0]=0;p=[0]*(n+1)
    for b in range(1,n+1):
        for a in range(max(0,b-5),b):
            l=L(a,b);c=best[a]+3+(max(0,l-m)*4)+((16-l)**2*.05 if l<16 else 0)+(3 if b-a==1 and n>2 else 0)
            if c<best[b]: best[b]=c;p[b]=a
    o=[];b=n
    while b: o.append(w[p[b]:b]);b=p[b]
    return o[::-1]
def build(c):
    C=CLIPS[c];t=0;out=[];voice=[];cap=[];st={};en={};card={}
    for g in C['G']:
        gid,lead,segs,gap,tail,vis=g[:6];x=t+lead;st[gid]=t
        for j,s in enumerate(segs):
            k,a,b=SEG[s];voice.append((V[k],a,b,x));tx=C.get('txt',{}).get(s,TX[k][int(s.split('.')[1])-1]).split();w=words(s);assert len(w)==len(tx),(s,len(w),len(tx))
            if (s=='6.6' or s=='7.7' and not any('7.8' in h[2] for h in C['G'])) and not tx[-1].endswith('“'): tx[-1]+='“'
            w=[[max(0,q[0]-a)+x,max(0,q[1]-a)+x,z] for q,z in zip(w,tx)]
            cap+=[list(z) for z in teile(w)];x+=(b-a)+(gap if j<len(segs)-1 else 0)
        L=(x-t)+tail;fx=sum(v['d'] for v in vis if v['t'] in'cw')
        if len(vis)==1 and vis[0]['t']=='c': vis[0]['speed']=min(1,vis[0]['d']/L);vis[0]['d']=L;fx=L
        free=L-fx;nw=sum(v['w'] for v in vis if v['t']=='i') or 1
        for n,v in enumerate(vis):
            d=v['d'] if v['t'] in 'cw' else free*v['w']/nw;assert d>.3,(gid,d)
            out.append(dict(id=f'{gid}_{n}',gid=gid,start=t,dur=d,v=v,first=n==0,last=n==len(vis)-1));t+=d
        en[gid]=t
        if len(g)>6: card[gid]=g[6]
    for o in out: a=round(o['start']*FPS);o['f0']=a;o['n']=round((o['start']+o['dur'])*FPS)-a
    for i,q in enumerate(cap):
        nx=cap[i+1][0][0] if i+1<len(cap) else 1e9;q.append(min(nx-.05,q[-1][1]+.45))
    return dict(o=out,voice=voice,cap=cap,st=st,en=en,card=card,T=t,C=C)
MB='/usr/share/fonts/truetype/higgsfield/Montserrat-ExtraBold.ttf'
GOLD=(255,214,102,255);WHITE=(255,255,255,255);INK=(18,12,8,255)
def mf(s): return ImageFont.truetype(MB,s)
def cinzel(sz,w): f=ImageFont.truetype('fonts/Cinzel.ttf',sz);f.set_variation_by_axes([w]);return f
def layer(draw,blur=14):
    im=Image.new('RGBA',(W,H),(0,0,0,0));draw(ImageDraw.Draw(im));a=np.array(im)
    sh=cv2.GaussianBlur(a[...,3],(0,0),blur).astype(np.float32)*.8;al=a[...,3].astype(np.float32)
    al2=np.clip(al+sh*(1-al/255),0,255);rgb=a[...,:3][...,::-1].astype(np.float32)*(al/255)[...,None];ys=np.where(al2.max(1)>1)[0]
    y0,y1=(ys[0],ys[-1]+1) if len(ys) else (0,1);return y0,y1,rgb[y0:y1],(al2/255)[y0:y1,:,None]
def put(f,l,a=1.):
    y0,y1,rgb,al=l
    if a<=0: return f
    g=f[y0:y1].astype(np.float32);f[y0:y1]=np.clip(g*(1-al*a)+rgb*a,0,255).astype(np.uint8);return f
def fit(D,ls,mx,sz):
    while sz>50 and max(D.textlength(l,font=mf(sz)) for l in ls)>mx: sz-=2
    return sz
def mitte(D,t,y,f,c,s=0): D.text(((W-D.textlength(t,font=f))/2,y),t,font=f,fill=c,stroke_width=s,stroke_fill=INK)
def pille(D,t,y,sz=38,bg=(20,14,8,190),fg=WHITE,px=30,h=70):
    f=mf(sz);w=D.textlength(t,font=f);D.rounded_rectangle(((W-w)/2-px,y,(W+w)/2+px,y+h),h//2,fill=bg);D.text(((W-w)/2,y+h/2),t,font=f,fill=fg,anchor='lm')
def hook(C):
    def d(D):
        y=300
        if C['kicker']: pille(D,C['kicker'],222,40,(255,214,102,255),INK)
        sz=fit(D,C['hook'],930,104)
        for l in C['hook']: mitte(D,l,y,mf(sz),WHITE if C['kicker'] else GOLD,9);y+=int(sz*1.14)
    return layer(d,20)
def karte(k):
    g,w=k
    def d(D):
        s1=fit(D,g,920,96);s2=fit(D,w,900,60) if w else 0;h=len(g)*s1*1.16+(40 if g and w else 0)+len(w)*s2*1.28;y=820-h/2
        for l in g: mitte(D,l,y,mf(s1),GOLD,8);y+=s1*1.16
        y+=40
        for l in w: mitte(D,l,y,mf(s2),WHITE,6);y+=s2*1.28
    return layer(d,20)
CF=mf(80);cc={}
def capl(c,on):
    key=(c[0][0],on)
    if key in cc: return cc[key]
    ws=[w[2] for w in c[:-1]]
    def d(D):
        lines=[[]]
        for i,w in enumerate(ws):
            t=' '.join([q[1] for q in lines[-1]]+[w])
            if lines[-1] and D.textlength(t,font=CF)>860: lines.append([])
            lines[-1].append((i,w))
        if len(lines)==2 and len(lines[1])==1 and len(lines[0])>2 and len(lines[1][0][1])<6: lines[1].insert(0,lines[0].pop())
        y=1290-(len(lines)-1)*49
        for ln in lines:
            x=(W-D.textlength(' '.join(q[1] for q in ln),font=CF))/2
            for i,w in ln: D.text((x,y),w,font=CF,fill=GOLD if i==on else WHITE,stroke_width=7,stroke_fill=INK);x+=D.textlength(w+' ',font=CF)
            y+=99
    if len(cc)>8: cc.clear()
    cc[key]=layer(d);return cc[key]
def ende(C):
    w=(240,240,235,255);g=(255,226,160,255)
    return layer(lambda D:(mitte(D,'Adam und Hawwa',400,cinzel(100,700),g),mitte(D,'Friede sei mit ihnen',530,cinzel(46,500),w),
      mitte(D,'Die ganze Geschichte kommt bald',730,mf(52),WHITE),mitte(D,'Zakiya',805,cinzel(170,800),g),mitte(D,'Serie: Spuren des Lichts',1025,cinzel(56,600),w),
      mitte(D,'Folge uns, um sie nicht zu verpassen',1120,mf(46),WHITE),mitte(D,C['q'],1280,mf(min(34,fit(D,[C['q']],900,34))),w),mitte(D,'Bilder und Stimme mit KI erstellt',1336,mf(28),(205,205,200,255))))
def make(o,k):
    v=o['v'];d=o['n']/FPS
    if v['t']=='i': return Img(v['p'],v['cam'],fx=v['fx'],dur=d,seed=k+1,**v['k'])
    return (Wide if v['t']=='w' else Clip)(v['p'],v['ss'],d,speed=v.get('speed',1),**v['k'])
class Schrift:
    HE=3.3
    def __init__(s,b):
        s.b=b;s.h=hook(b['C']);s.e=ende(b['C']);s.k={g:karte(x) for g,x in b['card'].items()};s.t=[]
        for t,a,z in b['C']['tags']:
            p=max(b['st'][a],s.HE+.1);q=b['en'][z]
            if q-p<.9: print('Schild zu kurz',t,q-p);continue
            s.t.append((p,q,layer(lambda D:pille(D,t,232),6)))
    def __call__(s,f,o,T,t,r):
        if o['gid']=='z1': return put(f,s.e,float(np.clip(t/.3,0,1)*np.clip(r/.25,0,1)))
        if o['gid'] in s.k:
            a=float(np.clip(t/.25,0,1));f=cv2.convertScaleAbs(f,alpha=1-.5*a);f=put(f,s.k[o['gid']],a)
        if T<s.HE: f=put(f,s.h,min(1,(s.HE-T)/.25))
        for p,q,l in s.t:
            if p<=T<q: f=put(f,l,min(1,(T-p)/.2,(q-T)/.2))
        for c in s.b['cap']:
            if c[0][0]-.06<=T<c[-1]: f=put(f,capl(c,max([j for j,w in enumerate(c[:-1]) if w[0]-.05<=T] or [0])))
        return f
def frame(o,s,i,S):
    f=finish(s.frame(i),i);t=i/FPS;r=(o['n']-1-i)/FPS;g=1.
    if o['gid']=='a6' and o['v']['p']=='R34' : g=min(1,t/.01)
    if o['gid']=='a5' and o['v']['t']=='w': g=min(1,r/.12)
    if o['gid']=='z1': g=min(1,t/.3,r/.3+.0)
    if g<1: f=cv2.convertScaleAbs(f,alpha=max(0,g))
    return S(f,o,(o['f0']+i)/FPS,t,r)
def render(a):
    c,k=a;b=build(c);o=b['o'][k];S=Schrift(b);d=f'teile/{c}';fn=f'{d}/{k:02d}.mp4'
    s=make(o,k);p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-g','48','-threads','1',fn+'.t.mp4'],stdin=subprocess.PIPE)
    for i in range(o['n']): p.stdin.write(frame(o,s,i,S).tobytes())
    p.stdin.close();p.wait();assert p.returncode==0;os.rename(fn+'.t.mp4',fn);return fn
SR=48000
def ton(c):
    b=build(c);C=b['C'];N=int(b['T']*SR);st,en=b['st'],b['en'];rs=np.random.RandomState(C['nr'])
    def load(f,ss=0,dur=None):
        x=['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-i',f]+(['-t',str(dur)] if dur else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(x,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    def band(n,lo,hi,sl=0):
        F=np.fft.rfftfreq(n,1/SR);X=np.fft.rfft(rs.randn(n));m=1/(1+(lo/np.maximum(F,1))**6)/(1+(F/hi)**6)*np.maximum(F,20)**(-sl);return np.fft.irfft(X*m,n).astype(np.float32)
    def langsam(n,f,a=.5): # langsame Schwankung 1-a..1
        k=max(4,int(n/SR*f)+3);p=rs.rand(k);return (1-a+a*np.interp(np.linspace(0,k-1,n),np.arange(k),p)).astype(np.float32)
    def synth(n):
        T=60 if n in('wind','deep','heart') else 4;m=T*SR;t=np.arange(m)/SR
        if n=='wind': return np.stack([band(m,140,620,.4)*langsam(m,.45,.85)+.25*band(m,500,1500,.4)*langsam(m,.8,.95) for _ in 'lr'],1)
        if n=='deep': g=langsam(m,.3,.6);x=(band(m,28,85,.3));x/=x.std();y=np.sin(6.2832*43*t)*langsam(m,.4,.8)+.6*np.sin(6.2832*57.5*t+1)*langsam(m,.5,.9);z=(x*.6+y)*g;return np.stack([z,np.roll(z,300)],1).astype(np.float32)
        if n=='heart':
            z=np.zeros(m,np.float32);e=np.arange(int(.32*SR))/SR
            for q in np.arange(.02,T-1,.92):
                for d,a,f in((0,1,52),(.27,.7,60)): i=int((q+d)*SR);z[i:i+len(e)]+=a*np.sin(6.2832*(f*e-18*e*e))*np.exp(-e*15)*np.minimum(1,e*160)
            return np.stack([z,z],1)
        if n=='boom': f=34+38*np.exp(-t*7);z=np.sin(6.2832*np.cumsum(f)/SR)*np.exp(-t*1.75)*np.minimum(1,t*300)+.5*band(m,60,300,.3)/.02*0;k=band(m,50,240,0);z=z+.35*k/k.std()*np.exp(-t*9);return np.stack([z,z],1).astype(np.float32)
        if n=='whoosh': e=np.exp(-((t-.42)/.17)**2);a=band(m,300,1300,.3);d=band(m,900,4200,.3);u=np.clip(t/.8,0,1);z=(a/a.std()*(1-u)+d/d.std()*u*.7)*e;return np.stack([z*(1-u*.4),z*(.6+u*.4)],1).astype(np.float32)
    SF={}
    def sfx(n):
        if n not in SF:
            f=f'sfx/{c}_{n}.mp3';x=load(f) if os.path.exists(f) else synth(n);p=np.sqrt((x**2).mean(1));k=p>np.percentile(p,30) if n not in('boom','whoosh') else p>p.max()*.1;SF[n]=x*(.1/max(1e-5,np.sqrt((x[k]**2).mean())))
        return SF[n]
    vo=np.zeros((N,2),np.float32)
    for f,a,e,t in b['voice']:
        x=load(f,a,e-a);n=int(.012*SR);r=np.linspace(0,1,n)[:,None];x[:n]*=r;x[-n:]*=r[::-1];i=int(t*SR);m=min(len(x),N-i);vo[i:i+m]+=x[:m]
    act=np.abs(vo).max(1)>.02;vo*=10**(-17/20)/np.sqrt((vo[act]**2).mean())
    bed=np.zeros((N,2),np.float32);hit=bed.copy()
    def leg(bus,n,t0,t1,db,fi,fo,off):
        t0=max(0,t0);x=sfx(n);o=int(off*SR)%max(1,len(x)-SR);L=int((t1-t0)*SR);x=np.resize(np.roll(x,-o,0),(max(L,1),2)).copy() if len(x)-o<L and n not in('boom','whoosh') else x[o:o+L].copy()
        a=min(len(x),int(fi*SR));z=min(len(x),int(fo*SR))
        if a: x[:a]*=np.linspace(0,1,a)[:,None]
        if z: x[-z:]*=np.linspace(1,0,z)[:,None]
        i=int(t0*SR);m=min(len(x),N-i);bus[i:i+m]+=x[:m]*10**(db/20)
    for n,g1,g2,db,off in C['amb']: leg(bed,n,st[g1]-(.15 if st[g1] else 0),en[g2]+.25,db,.05 if st[g1]==0 else (.03 if n=='heart' else .35),.05 if n=='heart' else .5,off)
    leg(bed,'wind',st['z1']-.3,en['z1'],-17,.4,1,25)
    for n,g,db in C['hits']+[('boom','z1',-8)]:
        if n=='whoosh': leg(hit,n,st[g]-.42,st[g]+.6,db,.02,.2,0)
        else: leg(hit,n,st[g]+(.02 if st[g] else 0),st[g]+3.8,db,0,1.5,0)
    e=np.abs(vo).max(1);w=int(.2*SR);cs=np.cumsum((e>.012).astype(np.float32));env=np.zeros(N,np.float32);env[w:]=(cs[w:]-cs[:-w])/w;env=np.roll(env,-w//2)
    duck=10**(-5*np.clip(env*1.4,0,1)/20)[:,None];mix=np.tanh((vo+bed*duck+hit*(.55+.45*duck))*1.1)/1.1;mix[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]
    mix.astype(np.float32).tofile(f'teile/{c}.f32')
    # Lautheit: so lange nachstellen, bis -14 LUFS erreicht sind (YouTube, Instagram, TikTok)
    import re;g=0.
    for _ in range(4):
        subprocess.run(f'ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i teile/{c}.f32 -af "volume={g:.2f}dB,aresample=192000,alimiter=limit=0.8:attack=2:release=90:level=disabled,aresample=48000" -ar 48000 -ac 2 -c:a pcm_s16le teile/{c}.wav',shell=True,check=True)
        r=subprocess.run(f'ffmpeg -nostdin -hide_banner -i teile/{c}.wav -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);tp=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]
        if abs(I+14)<.25: break
        g+=-14-I
    db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6);rest=bed*duck+hit*(.55+.45*duck);an=np.abs(vo).max(1)>.01
    print(c,f'{I} LUFS, Spitze {tp}, Stimme {db(vo[an]):.0f} dB, Geraeusche unter Stimme {db(rest[an]):.0f} dB, sonst {db(rest[~an]):.0f} dB',flush=True)
    vo.astype(np.float32).tofile(f'teile/{c}_stimme.f32');print('Ton',c,round(b['T'],2),flush=True)
def zusammen(c):
    n=len(build(c)['o']);open(f'teile/{c}.txt','w').write(''.join(f"file '{c}/{k:02d}.mp4'\n" for k in range(n)));os.makedirs('fertig',exist_ok=True)
    nr=CLIPS[c]['nr'];subprocess.run(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i teile/{c}.txt -i teile/{c}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -metadata title="Zakiya - Folge 1 - Clip {nr}" -metadata:s:a:0 language=ger -movflags +faststart fertig/{c}.mp4',shell=True,check=True);print('FERTIG',c,flush=True)
if __name__=='__main__':
    was,cs=sys.argv[1],sys.argv[2:] or list(CLIPS)
    if was=='plan':
        for c in cs:
            b=build(c);print('==',c,'%.1f s'%b['T'],' '.join(f"{x['id']}:{x['dur']:.1f}" for x in b['o']));print('  '+' | '.join(' '.join(z[2] for z in q[:-1]) for q in b['cap']))
    if was=='check':
        for c in cs:
            b=build(c);S=Schrift(b);fr=[]
            for k,x in enumerate(b['o']):
                s=make(x,k)
                for u in ([.08,.85] if k==0 or x['v']['k'].get('sweep') else [.6]):
                    m=int(x['n']*u)
                    if x['v']['t']!='i':
                        for i in range(m): s.frame(i)
                    f=frame(x,s,m,S);q=cv2.resize(f,(243,432),interpolation=cv2.INTER_AREA);cv2.putText(q,x['id'],(5,16),0,.45,(255,255,255),1,cv2.LINE_AA);fr.append(q)
                if x['v']['t']!='i': s.p.kill()
            n=8
            while len(fr)%n: fr.append(np.zeros_like(fr[0]))
            os.makedirs('sicht',exist_ok=True);cv2.imwrite(f'sicht/{c}.jpg',np.vstack([np.hstack(fr[i:i+n]) for i in range(0,len(fr),n)]),[1,70]);print(c,len(fr),flush=True)
    if was in('ton','voll'):
        os.makedirs('teile',exist_ok=True)
        for c in cs: ton(c)
    if was=='voll':
        t=time.time();J=[(c,k) for c in cs for k in range(len(build(c)['o']))]
        for c in cs: os.makedirs(f'teile/{c}',exist_ok=True)
        with Pool(os.cpu_count()) as p:
            off={c:len(build(c)['o']) for c in cs}
            for f in p.imap(render,J):
                c=f.split('/')[1];off[c]-=1;print(f,round(time.time()-t),flush=True)
                if not off[c]: zusammen(c)
        print('ALLES',flush=True)
