# Titelbild einer Folge im Stil des Films: python3 karte.py <nr> "<Titel>" "<Zusatz>" <ziel.jpg>
import re,sys,io
src=open('bau.py').read().split("with sync_playwright()")[0];exec(src)
nr,t,z,ziel=sys.argv[1:5]
svg=re.sub(r'<g text-anchor="middle">.*?</g></svg>',f'''<g text-anchor="middle" font-family="Cinzel"><text x="1280" y="480" font-size="78" letter-spacing="4" fill="#f3d68f">Spuren des Lichts</text><text x="1280" y="570" font-size="54" fill="#fdf3dc">Folge {nr}</text><text x="1280" y="760" font-size="{170 if len(t)<18 else 120}" letter-spacing="6" fill="url(#g)">{t}</text><text x="1280" y="860" font-size="56" fill="#fdf3dc">{z}</text></g></svg>''',banner,flags=re.S)
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':2560,'height':1440});pg.set_content(FF+svg);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(400)
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');b.close()
im.resize((1280,720),Image.LANCZOS).save(ziel,quality=86)
