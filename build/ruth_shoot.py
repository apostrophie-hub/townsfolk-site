"""python3 ruth_shoot.py test | all K N   Takes SUB samples inside a half frame and averages them (180 degree shutter)."""
import sys,os,base64,numpy as np,cv2
from playwright.sync_api import sync_playwright
mode=sys.argv[1]; FPS=60; SUB=6; FILM=os.environ.get('FILM','film'); OUT='/home/claude/w/'+os.environ.get('OUT','fr3')+'/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-component-update','--disable-sync']); pg=b.new_page(viewport={'width':1920,'height':1080}); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file:///home/claude/w/'+FILM+'.html'); pg.wait_for_timeout(900); D=pg.evaluate('DUR'); c=pg.context.new_cdp_session(pg)
    def snap(t): pg.evaluate('t=>frame(t)',t); return cv2.imdecode(np.frombuffer(base64.b64decode(c.send('Page.captureScreenshot',{'format':'jpeg','quality':96,'optimizeForSpeed':True})['data']),np.uint8),1)
    if mode=='test':
        for i,t in enumerate([float(x) for x in sys.argv[2:]]): cv2.imwrite(f'/home/claude/w/pg/v{i:02d}.jpg',snap(t))
    else:
        k,n=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(OUT,exist_ok=True); N=int(D*FPS)
        for i in range(k,N,n):
            if os.path.exists(OUT+f'{i:05d}.jpg') and os.path.getsize(OUT+f'{i:05d}.jpg')>9000: continue   # already shot
            acc=np.zeros((1080,1920,3),np.uint16)
            for s in range(SUB): acc+=snap(i/FPS+(s/SUB)*.5/FPS)
            cv2.imwrite(OUT+f'{i:05d}.jpg',(acc//SUB).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97])
    b.close()
