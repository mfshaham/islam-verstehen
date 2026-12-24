# Titelbild eines Hochkant-Clips: python3 karte_hoch.py "<Zeile 1>" "<Zeile 2>" "<Zusatz>" <ziel.jpg>
import re,sys,io
src=open('bau.py').read().split("with sync_playwright()")[0];exec(src)
a,b2,z,ziel=sys.argv[1:5]
svg=re.sub(r'<g text-anchor="middle">.*?</g></svg>',f'''<g text-anchor="middle"><text x="1280" y="430" font-family="Cinzel" font-size="44" letter-spacing="3" fill="#f3d68f">Spuren des Lichts</text><text x="1280" y="560" font-family="Cinzel" font-size="72" fill="url(#g)">{a}</text><text x="1280" y="655" font-family="Cinzel" font-size="72" fill="url(#g)">{b2}</text><text x="1280" y="745" font-family="Mont" font-size="36" fill="#fff">{z}</text></g></svg>''',banner,flags=re.S)
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':2560,'height':1440});pg.set_content(FF+svg);pg.evaluate("document.fonts.ready");pg.wait_for_timeout(400)
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');b.close()
im.crop((875,0,1685,1440)).resize((720,1280),Image.LANCZOS).save(ziel,quality=86)
