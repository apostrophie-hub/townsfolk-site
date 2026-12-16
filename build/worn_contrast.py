"""Contrast of the worn headlines: compares the page with the letters on and off, pixel by pixel."""
import io,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
def L(a):
    a=a.astype(float)/255; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); return a@np.array([.2126,.7152,.0722])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking'])
    for w,h in ((1440,900),(390,844)):
        B='http://127.0.0.1:8124/work/poor-peoples-campaign/'
        for u,s in [(B+'site/index.html#'+v,'h1') for v in ('home','action','art','story','connect')]+[(B+'index.html','.p%d .t'%i) for i in (1,2,4,3)]+[(B+'site/index.html#home',x) for x in ('.hc.rally ~ * .t','.hc.hand .ti','.hc.rosa .ti')]:
            c=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce'); pg=c.new_page(); pg.goto(u); pg.wait_for_timeout(700)
            e=pg.locator(s).locator('visible=true').first
            if not e.count(): print(w,u[-12:],s,'none'); c.close(); continue
            e.scroll_into_view_if_needed(); pg.evaluate("document.querySelectorAll('header').forEach(x=>{if(x.offsetHeight<200)x.style.visibility='hidden'})"); pg.wait_for_timeout(700); bb=e.bounding_box(); clip={'x':max(0,bb['x']),'y':max(0,bb['y']),'width':min(bb['width'],w-max(0,bb['x'])),'height':min(bb['height'],h-max(0,bb['y']))}
            f=lambda:np.array(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB'))
            a=f(); e.evaluate("x=>x.style.visibility='hidden'"); pg.wait_for_timeout(250); z=f(); d=np.abs(a.astype(int)-z).max(-1); m=d>np.percentile(d[d>25],35) if (d>25).any() else d>255
            if not m.any(): print(w,s,'empty'); c.close(); continue
            la,lz=L(a)[m],L(z)[m]; r=(np.maximum(la,lz)+.05)/(np.minimum(la,lz)+.05); print(w,u.split('/')[-1],s,'median %.1f  low tenth %.1f  area under 3: %d%%'%(np.median(r),np.percentile(r,10),100*(r<3).mean())); c.close()
