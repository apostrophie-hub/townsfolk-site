"""Takes the Wrenfield pictures for the work section on the home page."""
from playwright.sync_api import sync_playwright
from PIL import Image
import io
D='/home/claude/site/img/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking'])
    def go(h,w,hh,out,tw,js=None,top='0',**k):
        c=b.new_context(viewport={'width':w,'height':hh},device_scale_factor=2,reduced_motion='reduce',**k); pg=c.new_page(); pg.goto('http://127.0.0.1:8124/demo/index.html'+h); pg.wait_for_timeout(900)
        pg.add_style_tag(content='.who,.skip{display:none!important}')
        if js: pg.evaluate(js); pg.wait_for_timeout(500)
        pg.evaluate('document.activeElement&&document.activeElement.blur();scrollTo({top:'+top+',behavior:"instant"})'); im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB'); im=im.resize((tw,round(im.height*tw/im.width)),3); im.save(D+out,quality=84,progressive=True); print(out,im.size); c.close()
    go('',1280,792,'wren.jpg',1600)
    go('#staff',1280,860,'wren-staff.jpg',1280,top="[...document.querySelectorAll('h1')].find(h=>h.offsetParent).getBoundingClientRect().top+scrollY-12")
    go('',390,801,'wren-phone.jpg',560,is_mobile=True,has_touch=True)
    b.close()
