from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8124/'
PAGES=['index.html','evaluate.html','capability.html','towns.html','schools.html','libraries.html','museums.html','visitors.html','agencies.html','demo/index.html','demo/index.html#meetings','demo/index.html#report','demo/index.html#s-permit','demo/index.html#permit-form','demo/index.html#m2']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in ((320,640),(360,740),(640,450)):
        pg=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce'); pg.on('pageerror',lambda e:print('ERR',e))
        for u in PAGES:
            pg.goto('about:blank'); pg.goto(U+u); pg.wait_for_timeout(150)
            for sp in (0,1):
                if sp: pg.add_style_tag(content='*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}')
                r=pg.evaluate('''()=>{const W=innerWidth,o=[];document.querySelectorAll('body *').forEach(e=>{if(e.closest('svg'))return;const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width&&s.position!=='absolute'&&r.right>W+1&&!e.closest('.common,.hero>svg'))o.push(e.tagName+'.'+e.className+' '+Math.round(r.right));});return [document.documentElement.scrollWidth-W,o.slice(0,5)]}''')
                if r[0]>0 or r[1]: print(w,u,'spacing' if sp else 'plain',r)
        pg.close()
    pg=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce')
    for u in PAGES:
        pg.goto('about:blank');pg.goto(U+u);pg.wait_for_timeout(150)
        t=pg.evaluate('''()=>[...document.querySelectorAll('a,button,input,select,textarea')].filter(e=>e.offsetParent&&!e.closest('p,dd,li.x')&&!e.classList.contains('skip')).map(e=>[e.textContent.trim().slice(0,24)||e.id,Math.round(e.getBoundingClientRect().height)]).filter(x=>x[1]<24)''')
        if t: print('small targets',u,t)
    pg.close()
    pg=b.new_page(viewport={'width':1280,'height':900},reduced_motion='reduce'); pg.on('pageerror',lambda e:print('ERR',e))
    for u in PAGES:
        pg.goto('about:blank'); pg.goto(U+u); pg.wait_for_timeout(250); n=0;bad=[]
        for i in range(90):
            pg.keyboard.press('Tab'); r=pg.evaluate('''()=>{const e=document.activeElement;if(e===document.body)return null;const r=e.getBoundingClientRect(),s=getComputedStyle(e);return [(e.getAttribute('aria-label')||e.textContent||e.id).trim().slice(0,26)||e.id,s.outlineStyle,r.bottom>0&&r.top<innerHeight]}''')
            if r is None: break
            n+=1
            if r[1]=='none' or not r[2]: bad.append(r)
        print(u,'tab stops',n,'problems',bad)
    pg.goto(U+'index.html'); pg.wait_for_timeout(300)
    pg.focus('#timeb'); pg.keyboard.press('Enter'); pg.wait_for_timeout(100); print('time:',pg.evaluate("[document.documentElement.dataset.time,document.querySelector('#timeb span').textContent,localStorage.getItem('tf-time')]"))
    pg.keyboard.press('Enter'); print('time:',pg.evaluate("[document.documentElement.dataset.time||'day',document.querySelector('#timeb span').textContent,localStorage.getItem('tf-time')]"))
    pg.focus('#t-town'); pg.keyboard.press('ArrowRight'); print('tab',pg.evaluate("[document.activeElement.id,[...document.querySelectorAll('.door')].filter(d=>!d.hidden).map(d=>d.id)]"))
    pg.click('a.sign[href="#museum"]'); print('sign',pg.evaluate("[document.activeElement.id,[...document.querySelectorAll('.door')].filter(d=>!d.hidden).map(d=>d.id)]"))
    pg.fill('#f-n','Pat Lee'); pg.fill('#f-o','Town of Example'); pg.fill('#f-m','Find the agenda.'); pg.click('#brief button[type=submit]'); pg.wait_for_timeout(200); print(repr(pg.input_value('#f-out'))[:90])
    links=set()
    for u in PAGES[:10]:
        pg.goto(U+u);links|=set(pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)"))
    for l in sorted(links):
        if l.startswith(U):
            pg.goto('about:blank');r=pg.goto(l);f=l.split('#')[1] if '#' in l else ''
            ok=True
            if f and 'demo' not in l: ok=pg.evaluate("f=>!!document.getElementById(f)",f)
            elif f: ok=pg.evaluate("f=>f==='home'||f==='main'||!document.getElementById('v-page').hidden",f)
            if (r and r.status!=200) or not ok: print('BROKEN',l)
        else: print('ext',l)
    # share image and demo previews
    pg.evaluate("localStorage.setItem('tf-time','day')")  # the share picture is always the morning view
    pg2=b.new_page(viewport={'width':1200,'height':630},reduced_motion='reduce');pg2.goto(U+'index.html');pg2.add_style_tag(content='.btns,.menu,.sign,.timeb,.burger{display:none!important}.hero h1{font-size:62px!important}');pg2.wait_for_timeout(400);pg2.screenshot(path='/home/claude/site/img/share.jpg',type='jpeg',quality=86)
    pg3=b.new_page(viewport={'width':1280,'height':875},reduced_motion='reduce');pg3.goto(U+'demo/index.html');pg3.wait_for_timeout(300);pg3.screenshot(path='d1.png')
    pg4=b.new_page(viewport={'width':390,'height':800},reduced_motion='reduce');pg4.goto(U+'demo/index.html');pg4.wait_for_timeout(300);pg4.screenshot(path='dm.png')
    pg.goto(U+'capability.html');pg.pdf(path='cap.pdf',format='Letter',print_background=True)
    b.close()
