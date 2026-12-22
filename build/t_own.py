"""Functions of the three case studies and the home cards, on a computer and on a phone."""
from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8124/'; ok=0
def t(n,c):
    global ok
    ok+=bool(c); print('ok  ' if c else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':1280,'height':900}); E=[]; pg.on('pageerror',lambda e:E.append(str(e))); X=[]; pg.on('request',lambda r:X.append(r.url) if '127.0.0.1' not in r.url and not r.url.startswith(('data:','blob:')) else None)
    sc=lambda s:(pg.add_style_tag(content='html{scroll-behavior:auto!important}'),pg.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),pg.wait_for_timeout(500))
    # garden park
    pg.goto(U+'work/garden-park/index.html'); pg.wait_for_timeout(6200); t('all lights on',pg.evaluate("document.querySelectorAll('.ro.on').length")==9)
    pg.click('.rl button:nth-child(4)'); t('room card',"brand new tool" in pg.inner_text('.rc'))
    sc('.stage'); pg.wait_for_timeout(7500); t('book opened by itself',pg.inner_text('#ribo')=='Welcome home')
    pg.evaluate("()=>{const r=document.querySelector('#rib');r.value=2500;r.dispatchEvent(new Event('input'));r.dispatchEvent(new Event('change'))}"); pg.wait_for_timeout(200); t('ribbon',pg.inner_text('#ribo')=='The house stands up' and pg.evaluate("Math.round(document.querySelector('#pop').contentWindow.gpT)")==2500)
    sc('#grid')
    find='''w=>{const N=12,g=document.querySelector('#grid'),c=[...g.querySelectorAll('span')].map(x=>x.textContent);for(let r=0;r<N;r++)for(let k=0;k<N;k++)for(const[a,b]of[[0,1],[1,0],[1,1],[-1,1]]){let o=1;for(let i=0;i<w.length;i++){const y=r+a*i,x=k+b*i;if(y<0||y>=N||x<0||x>=N||c[y*N+x]!==w[i]){o=0;break}}if(o)return[r,k,r+a*(w.length-1),k+b*(w.length-1)]}}'''
    bx=lambda r,c:pg.evaluate("([r,c])=>{const q=document.querySelectorAll('#grid span')[r*12+c].getBoundingClientRect();return[q.x+q.width/2,q.y+q.height/2]}",[r,c])
    f=pg.evaluate(find,'GRANDMA'); a,z=bx(*f[:2]),bx(*f[2:]); pg.mouse.move(*a); pg.mouse.down(); pg.mouse.move(*z,steps=6); pg.mouse.up(); t('drag finds a name','You found Grandma' in pg.inner_text('#pzs'))
    f=pg.evaluate(find,'COUSIN'); a,z=bx(*f[:2]),bx(*f[2:]); pg.mouse.click(*a); pg.mouse.click(*z); t('two taps find a name','You found Cousin' in pg.inner_text('#pzs'))
    f=pg.evaluate(find,'DADDY'); pg.focus('#grid span[tabindex="0"]')
    def go(r,c):
        y,x=map(int,pg.evaluate("document.activeElement.dataset.p").split(','))
        for _ in range(abs(r-y)): pg.keyboard.press('ArrowDown' if r>y else 'ArrowUp')
        for _ in range(abs(c-x)): pg.keyboard.press('ArrowRight' if c>x else 'ArrowLeft')
    go(*f[:2]); pg.keyboard.press('Enter'); go(*f[2:]); pg.keyboard.press('Enter'); t('keyboard finds a name','You found Daddy' in pg.inner_text('#pzs'))
    pg.fill('#names','José\nMary Ann\n'); pg.fill('#ptt','Sunday dinner'); pg.click('#mk button'); t('own names',pg.inner_text('#wl').split('\n')==['José','Mary Ann'] and pg.inner_text('#pzh')=='Sunday dinner')
    pg.evaluate("document.body.classList.add('pp')"); pg.pdf(path='/tmp/puzzle.pdf',format='Letter'); pg.evaluate("document.body.classList.remove('pp')")
    # c'real
    pg.goto(U+'work/creal/index.html'); sc('.rig'); pg.wait_for_timeout(1500); pg.click('.enter'); t('step in',pg.evaluate("document.activeElement.tagName")=='IFRAME'); fr=pg.frames[1]; fr.check('input[value="D5"]',force=True); fr.fill('#nm','Pat'); fr.click('#o button'); pg.wait_for_timeout(900); t('ticket in the frame','One for Pat' in fr.inner_text('#tk'))
    pg.goto(U+'work/creal/site/index.html'); pg.wait_for_timeout(400); pg.focus('input[name=f]:checked'); pg.keyboard.press('ArrowRight'); t('flavor by keyboard',pg.inner_text('#cn')=='Berry Flakes'); pg.check('input[name=s][value=n]',force=True); pg.fill('#nm','Lee'); pg.keyboard.press('Enter'); pg.wait_for_timeout(300); t('ticket','Berry Flakes, shelf B1' in pg.inner_text('#tk') and 'brought your own' in pg.inner_text('#tk'))
    pg.wait_for_timeout(1200); pg.screenshot(path='/tmp/ticket.png'); pg.focus('#cw input'); pg.keyboard.type('CUPUSAPAN'); pg.click('#ck'); t('crossword','Solved' in pg.inner_text('#cws'))
    # on the way
    pg.goto(U+'work/on-the-way-to-winning/index.html'); sc('#pst'); pg.fill('#ba','A very long first line about the shop we lost'); pg.wait_for_timeout(300)
    with pg.expect_download() as d: pg.click('#bf button')
    d.value.save_as('/tmp/poster.png'); t('poster saved',d.value.suggested_filename=='still-on-the-way.png')
    for s in ('garden-park','creal','on-the-way-to-winning'):
        pg.goto(U+f'work/{s}/index.html'); sc('.film'); pg.wait_for_timeout(2500); t(s+' film plays',pg.evaluate("(()=>{const v=document.querySelector('.film video');return !v.paused&&v.currentTime>.3&&v.src.endsWith('/film.mp4')})()")); pg.click('.film button'); t(s+' film pauses',pg.evaluate("document.querySelector('.film video').paused"))
    pg.close()
    # phone
    c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2); pg=c.new_page(); pg.on('pageerror',lambda e:E.append(str(e)))
    pg.goto(U+'index.html'); pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    st="[...document.querySelectorAll('.card')].map(c=>c.querySelector('.w').classList.contains('on')&&!c.querySelector('video').paused)"
    for i in range(3):
        pg.evaluate("i=>document.querySelectorAll('.card .w')[i].scrollIntoView({block:'center'})",i); pg.wait_for_timeout(2200); s=pg.evaluate(st); t(f'phone: card {i+1} plays in view, alone',s==[j==i for j in range(3)]); pg.screenshot(path=f'/tmp/ph{i}.png')
    pg.tap('.card:nth-child(3) button'); pg.wait_for_timeout(300); t('phone: button pauses',not any(pg.evaluate(st)))
    pg.tap('.card:nth-child(3) h3 a'); pg.wait_for_timeout(1200); t('phone: card opens the case study','on-the-way-to-winning/' in pg.url)
    pg.evaluate("document.documentElement.style.scrollBehavior='auto';document.querySelector('.film').scrollIntoView({block:'center'})"); pg.wait_for_timeout(2500); t('phone: small film',pg.evaluate("(()=>{const v=document.querySelector('.film video');return !v.paused&&v.src.endsWith('/film-s.mp4')})()"))
    pg=b.new_page(viewport={'width':1280,'height':900},reduced_motion='reduce'); pg.goto(U+'index.html'); pg.evaluate("document.querySelector('.works').scrollIntoView()"); pg.hover('.card:nth-child(1)'); pg.wait_for_timeout(1500); t('less motion: hover does not play',not pg.evaluate(st)[0]); pg.click('.card:nth-child(1) button'); pg.wait_for_timeout(1500); t('less motion: button plays',pg.evaluate(st)[0])
    print(ok,'passed. errors:',E,'outside requests:',sorted(set(X)))
    b.close()
