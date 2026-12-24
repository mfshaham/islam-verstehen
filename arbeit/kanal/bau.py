import random,base64,glob
from playwright.sync_api import sync_playwright
def f(p): return base64.b64encode(open(glob.glob(p)[0],'rb').read()).decode()
C=f('fontsource-cinzel-*/package/files/cinzel-latin-700-normal.woff2');M=f('fontsource-montserrat-*/package/files/montserrat-latin-600-normal.woff2')
FF=f"<style>@font-face{{font-family:Cinzel;src:url(data:font/woff2;base64,{C})}}@font-face{{font-family:Mont;src:url(data:font/woff2;base64,{M})}}body{{margin:0}}</style>"
stern='''<g transform="translate(400 400) scale(1.5625)" fill="#cfa548"><rect x="-118" y="-118" width="236" height="236"/><rect x="-118" y="-118" width="236" height="236" transform="rotate(45)"/><circle r="92" fill="#0f3a2a"/><circle r="74" fill="none" stroke="#cfa548" stroke-width="10"/><path d="M20 -50a52 52 0 1 0 0 100 42 42 0 1 1 0-100z"/></g>'''
bild=f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800"><rect width="800" height="800" fill="#0f3a2a"/>{stern}</svg>'
random.seed(7)
st=''.join(f'<circle cx="{random.uniform(0,2560):.0f}" cy="{random.uniform(0,930)**1:.0f}" r="{random.choice([1.2,1.6,2,2.6,3.4])}" fill="#fff4d8" opacity="{random.uniform(.25,.95):.2f}"/>' for _ in range(330))
def huegel(y,a,seed,farbe):
    random.seed(seed);x=0;p=f'M0 {y}'
    while x<2560:
        w=random.uniform(260,460);h=random.uniform(-a,a);p+=f' q{w/2:.0f} {-abs(h)-20:.0f} {w:.0f} {h*0.25:.0f}';x+=w
    return f'<path d="{p} V1440 H0 Z" fill="{farbe}"/>'
banner=f'''<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440"><defs>
<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050b1f"/><stop offset=".45" stop-color="#10204a"/><stop offset=".66" stop-color="#3b3f66"/><stop offset=".76" stop-color="#b9803f"/><stop offset=".8" stop-color="#e9b45c"/></linearGradient>
<radialGradient id="l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".95"/><stop offset=".35" stop-color="#f6c569" stop-opacity=".45"/><stop offset="1" stop-color="#f6c569" stop-opacity="0"/></radialGradient>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0c2"/><stop offset="1" stop-color="#e7b659"/></linearGradient></defs>
<rect width="2560" height="1440" fill="url(#h)"/>{st}<ellipse cx="1280" cy="1130" rx="1100" ry="300" fill="url(#l)"/>
{huegel(1130,40,3,"#3a3550")}{huegel(1185,46,5,"#1d2036")}{huegel(1260,40,9,"#0a0e1d")}
<g text-anchor="middle"><text x="1280" y="705" font-family="Cinzel" font-size="190" letter-spacing="14" fill="url(#g)">ZAKIYA</text>
<text x="1280" y="800" font-family="Cinzel" font-size="60" letter-spacing="4" fill="#fdf3dc">Spuren des Lichts</text>
<text x="1280" y="878" font-family="Mont" font-size="42" fill="#fff">Ab 7. Februar jeden Tag eine Folge</text></g></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,s,w,h in(('Zakiya Kanalbild.png',bild,800,800),('Zakiya Banner.png',banner,2560,1440)):
        pg=b.new_page(viewport={'width':w,'height':h});pg.set_content(FF+s);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(400);pg.screenshot(path=n);pg.close()
    b.close()
from PIL import Image
a=Image.open('Zakiya Banner.png').convert('RGB');a.save('Zakiya Banner.jpg',quality=93)
k=Image.new('RGB',(1500,900),'white');k.paste(a.resize((1280,720)),(0,0))
hd=a.crop((507,508,507+1546,508+423)).resize((980,268));k.paste(hd,(0,728) if False else (0,630))
c=Image.open('Zakiya Kanalbild.png').convert('RGB').resize((210,210));k.paste(c,(1285,0));k.save('kontrolle.jpg',quality=85)
import os;print({x:os.path.getsize(x) for x in os.listdir('.') if x.startswith('Zakiya')})
