"""dreh.py still t1 t2 ... | teil k n   (Bilder oder Teil k von n des Films)"""
import sys,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('FEHLER',e));pg.on('console',lambda m:print(m.text))
    pg.goto('file://'+here+'/film.html');pg.evaluate('bereit');T=pg.evaluate('TOT')
    J=lambda t:base64.b64decode(pg.evaluate(f'jpg({t})').split(',')[1])
    if sys.argv[1]=='still':
        s=time.time();n=0
        for t in sys.argv[2:]: open(f'{here}/s_{float(t):05.1f}.jpg','wb').write(J(t));n+=1
        print('Laenge',T,'| s je Bild',round((time.time()-s)/n,3))
    else:
        k,n=int(sys.argv[2]),int(sys.argv[3]);N=round(T*30);a,z=N*k//n,N*(k+1)//n;f=f'{here}/teil{k}'
        q=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f+'.t.mp4'],stdin=subprocess.PIPE)
        for i in range(a,z): q.stdin.write(J(i/30))
        q.stdin.close();q.wait();assert q.returncode==0;os.rename(f+'.t.mp4',f+'.mp4');print('fertig',k,z-a)
    b.close()
