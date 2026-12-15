import io
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('/home/claude/build/contrast.py').read(); exec(src[:src.index('\nn=0')])
JS=JS.replace('const e=t.parentElement;','const e=t.parentElement;if(e.closest(".vh"))continue;'); assert '.vh' in JS
U='http://127.0.0.1:8124/demo/index.html'; n=0
def check(pg,label):
    global n
    T=pg.evaluate(JS); pg.add_style_tag(content='*{color:transparent!important;text-decoration-color:transparent!important}svg text{fill:transparent!important}::placeholder{color:transparent!important}')
    im=Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert('RGB'); bad=set()
    for t,c,fs,fw,x,y,w,h in T:
        if y<0 or y>=im.height or x>=im.width: continue
        col=[float(v) for v in c[c.index('(')+1:-1].split(',')][:3]; box=im.crop((max(0,int(x)),max(0,int(y)),min(im.width,int(x+w)),min(im.height,int(y+h))))
        if box.width<2 or box.height<2: continue
        cs=box.getcolors(10**6); tot=sum(k for k,_ in cs); cs=sorted((cr(col,q),k) for k,q in cs); a=0; worst=cs[0][0]
        for v,k in cs:
            a+=k
            if a>tot*.01: worst=v;break
        if worst<(3 if (fs>=24 or(fs>=18.66 and fw>=700)) else 4.5): bad.add((t[:40],round(worst,2),fs))
    n+=1
    if bad: print(label,'LOW:',sorted(bad)[:8])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw in (1280,390):
        def fresh(h,pre=None):
            pg=b.new_page(viewport={'width':vw,'height':900}); pg.goto(U+'#'+h); pg.wait_for_timeout(250)
            if pre: pre(pg); pg.wait_for_timeout(250)
            check(pg,f'{vw} {h} {pre.__name__ if pre else ""}'); pg.close()
        for h in ['home','services','s-pay','events','library','contact','staff','staff-pages','staff-alerts','staff-insights','staff-people','tour','track','my','search','pay','reserve','e2']: fresh(h)
        def result(pg): pg.fill('#m-a','30 River Road'); pg.click('#mf button')
        def tracked(pg): pg.fill('#t-n','W 1047'); pg.click('#tf button')
        def month(pg): pg.click('#vm')
        def es(pg): pg.click('[data-l=es]')
        def hc(pg): pg.click('#hc')
        def checked(pg): pg.fill('#ea','PLEASE utilize it.'); pg.click('#ck')
        def searched(pg): pg.fill('#sq','story'); pg.click('#sf2 button')
        def warn(pg): pg.check('input[value=w]'); pg.fill('#a-t','Boil water notice'); pg.fill('#a-x','Boil it.'); pg.click('#af2 button[type=submit]')
        def note(pg): pg.check('input[value=n]'); pg.fill('#a-t','Town Hall closes at noon'); pg.fill('#a-x','Call 555-0142.'); pg.click('#af2 button[type=submit]')
        def viewer(pg): pg.select_option('#role','Viewer')
        def err(pg): pg.click('#pf2 button[type=submit]')
        fresh('my',result); fresh('track',tracked); fresh('home',es); fresh('services',es); fresh('home',hc); fresh('s-pay',hc); fresh('staff-pages',checked); fresh('search',searched); fresh('staff-alerts',warn); fresh('staff-alerts',note); fresh('staff-pages',viewer); fresh('pay',err)
        if vw>700: fresh('events',month)
    b.close()
print('contrast renders',n)
