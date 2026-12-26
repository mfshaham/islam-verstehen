"""python3 ton.py  -> ton.wav, stimme.wav, geraeusche.wav. Stimme liegt als v_<id>.wav daneben, Zeiten in plan.json. Keine Musik, nur Wind, Tiefe, Wischer."""
import subprocess,numpy as np,re,json
P=json.load(open('plan.json'));S,Z,T_ENDE=P['S'],P['Z'],P['TOT'];SR=48000;N=int(T_ENDE*SR);rs=np.random.RandomState(5)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def band(n,lo,hi,sl=0):
    F=np.fft.rfftfreq(n,1/SR);X=np.fft.rfft(rs.randn(n));m=1/(1+(lo/np.maximum(F,1))**6)/(1+(F/hi)**6)*np.maximum(F,20)**(-sl);return np.fft.irfft(X*m,n).astype(np.float32)
def lang(n,f,a=.5):
    k=max(4,int(n/SR*f)+3);p=rs.rand(k);return (1-a+a*np.interp(np.linspace(0,k-1,n),np.arange(k),p)).astype(np.float32)
nrm=lambda x,db:x*(10**(db/20)/max(1e-6,np.sqrt((x**2).mean())))
def leg(b,x,t,db=0,pan=0):
    i=int(t*SR);x=x*10**(db/20)
    if i<0: x=x[-i:];i=0
    m=min(len(x),N-i)
    if m>0: b[i:i+m,0]+=x[:m]*np.sqrt((1-pan)/2)*1.414;b[i:i+m,1]+=x[:m]*np.sqrt((1+pan)/2)*1.414
t=np.arange(4*SR)/SR
boom=(np.sin(6.2832*np.cumsum(34+38*np.exp(-t*7))/SR)*np.exp(-t*1.75)*np.minimum(1,t*300)+.1*nrm(band(4*SR,50,240),0)*np.exp(-t*9)).astype(np.float32)*.5
def whoosh(d=.8,hi=4200):
    n=int(d*1.6*SR);u=np.arange(n)/SR;e=np.exp(-((u-d*.55)/(d*.24))**2);a=band(n,300,1300,.3);b=band(n,900,hi,.3);v=np.clip(u/d,0,1);return ((a/a.std()*(1-v)+b/b.std()*v*.7)*e*.12).astype(np.float32)
def pap(f=1400,d=.09): n=int(d*SR);u=np.arange(n)/SR;return nrm(band(n,f*.5,f*2),-14)*np.exp(-u*55)*np.minimum(1,u*900)
def riser(d): n=int(d*SR);u=np.arange(n)/n;x=band(n,400,5000,.35);y=band(n,90,400,.3);return ((x/x.std()*u**3+y/y.std()*u**2*.8)*.13).astype(np.float32)
def funkeln(d,k):  # viele leise Tupfer
    n=int(d*SR);o=np.zeros(n+SR//4,np.float32)
    for i in range(k): p=pap(1500+rs.rand()*2600,.05);j=int(i/k*n);o[j:j+len(p)]+=p*(.5+.5*rs.rand())
    return o
vo=np.zeros((N,2),np.float32)
for i,s,v in P['T']:
    x=load(f'v_{i}.wav');a=np.abs(x)>.02;x*=10**(-17/20)/np.sqrt((x[a]**2).mean());leg(vo,x,S[i]['a'])
bed=np.zeros((N,2),np.float32);hit=bed.copy();ts=np.arange(N)/SR
gw=np.interp(ts,[0,Z['UP'],Z['UP']+1,Z['TOP'],Z['F'],Z['F']+1,Z['G'],T_ENDE],[1,1,2.6,1.2,1.2,.8,1,.6]);gd=np.interp(ts,[0,Z['B'],Z['UP'],Z['TOP'],Z['n40'],Z['n5'],Z['F'],Z['F50'],Z['G'],T_ENDE],[.7,.5,.6,1.2,1,1.3,.6,1,.5,.35])
for ch in(0,1):
    bed[:,ch]+=nrm(band(N,140,620,.4)*lang(N,.45,.85),-37)*gw;bed[:,ch]+=nrm((np.sin(6.2832*43*ts)*lang(N,.4,.8)+.6*np.sin(6.2832*57.5*ts+1)*lang(N,.5,.9)),-28)*gd
leg(hit,boom,0,-2);leg(hit,funkeln(.85,40),0,-11)
leg(hit,whoosh(.9),Z['B']-.1,-5);leg(hit,whoosh(1.7),Z['J1']-.1,-2,.2);leg(hit,riser(1.3),Z['UP']-.75,-6)
for n in range(1,8):
    tn=Z['UP']+(Z['TOP']-Z['UP'])*(.08+(((1500+(n-1)*900)-380)/7520)*.84);leg(hit,whoosh(.45,3400),tn-.28,-8,(-1)**n*.35);leg(hit,boom,tn,-17)
leg(hit,riser(.8),Z['GEB']-.8,-5);leg(hit,boom,Z['GEB'],-3);leg(hit,funkeln(.8,40),Z['GEB'],-10);leg(hit,whoosh(1.3),Z['DN']+.05,-5)
for q,z in zip(('n40','n30','n20','n10','n5'),(-4,-4,-3,-2,1)):
    leg(hit,whoosh(.55),Z[q]-.55,-5,-.2);leg(hit,boom,Z[q],z);leg(hit,whoosh(.6,5000),Z[q]-.05,-8,.4)
for a in(S['e3']['a'],Z['n10']+.15,(Z['n30']+Z['n20'])/2-.35,(Z['n20']+Z['n10'])/2-.35): leg(hit,whoosh(.5,2600),a,-10,.2)
leg(hit,whoosh(.9),Z['F']-.05,-6)
for i in range(5): leg(hit,pap(800+140*i,.12),Z['F5']+i*.13,-2,-.6+i*.3)
leg(hit,riser(.9),Z['F50']-.9,-6);leg(hit,funkeln(.8,50),Z['F50'],-9);leg(hit,boom,Z['F50']+.65,2)
leg(hit,whoosh(.7),Z['G']-.05,-7);leg(hit,pap(900,.12),Z['G2']+.1,0);leg(hit,pap(700,.12),S['g2']['a']+S['g2']['d']*.52,0);leg(hit,whoosh(.7),Z['H']-.05,-7);leg(hit,boom,S['h1']['a']+1.5,-7)
e=np.abs(vo).max(1);w=int(.2*SR);cs=np.cumsum((e>.012).astype(np.float32));en=np.zeros(N,np.float32);en[w:]=(cs[w:]-cs[:-w])/w;en=np.roll(en,-w//2)
duck=10**(-4.5*np.clip(en*1.4,0,1)/20)[:,None];rest=bed*duck+hit*(.6+.4*duck);k=int(.3*SR);out=np.ones(N);out[-k:]=np.linspace(1,0,k)
def laut(m,f,ziel):
    (np.tanh(m*1.1)/1.1*out[:,None]).astype(np.float32).tofile('mix.f32');g=0.
    for _ in range(5):
        subprocess.run(f'ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i mix.f32 -af "volume={g:.2f}dB,aresample=192000,alimiter=limit=0.8:attack=2:release=90:level=disabled,aresample=48000" -c:a pcm_s16le {f}',shell=True,check=True)
        q=subprocess.run(f'ffmpeg -nostdin -hide_banner -i {f} -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',q)[-1]);tp=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',q)[-1]
        if abs(I-ziel)<.25: break
        g+=ziel-I
    return I,tp
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-6)),1);an=e>.01
print('Film',laut(vo+rest,'ton.wav',-14),'| Stimme',db(vo[an]),'Geraeusche darunter',db(rest[an]),'sonst',db(rest[~an]));laut(vo,'stimme.wav',-16);laut(rest,'geraeusche.wav',-24)
