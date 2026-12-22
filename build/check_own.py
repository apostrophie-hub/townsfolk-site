"""Checks for the three case studies from our own family of companies, the C'Real order window and the home page: contrast, reflow, keyboard, structure, links."""
import io,re
from PIL import Image
from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8124/'; P=['work/garden-park/index.html','work/creal/index.html','work/creal/site/index.html','work/on-the-way-to-winning/index.html','index.html']
src=open('/home/claude/build/contrast.py').read(); ns={}; exec(src.split("n=0\nwith")[0],ns); cr,JS=ns['cr'],ns['JS']
A=['--no-sandbox','--disable-background-networking','--disable-component-update','--disable-sync']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
    for u in P[:2]+P[2:]:
        for vw in (1680,1440,1180,1024,820,700,390,320):
            pg=b.new_page(viewport={'width':vw,'height':900},reduced_motion='reduce'); pg.on('pageerror',lambda e:print('ERR',e)); pg.goto(U+u); pg.wait_for_timeout(700)
            H=pg.evaluate('document.documentElement.scrollHeight'); 
            for y in range(0,H,2000): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
            pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(200); pg.add_style_tag(content='.ballot,.note,.hd,.brand{position:static!important}')
            T=pg.evaluate(JS); pg.add_style_tag(content='*{color:transparent!important;text-decoration-color:transparent!important}svg text{fill:transparent!important}::placeholder{color:transparent!important}input,textarea{caret-color:transparent}')
            pg.wait_for_timeout(150); im=Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert('RGB'); bad=set()
            for t,c,fs,fw,x,y,w,h in T:
                if y<0 or y>=im.height or x>=im.width or x<0: continue
                v=[float(q) for q in c[c.index('(')+1:-1].split(',')]; 
                if len(v)==4 and v[3]<.1: continue
                box=im.crop((max(0,int(x)),max(0,int(y)),min(im.width,int(x+w)),min(im.height,int(y+h))))
                if box.width<2 or box.height<2: continue
                cs=box.getcolors(10**6); tot=sum(k for k,_ in cs); cs=sorted((cr(v[:3],q),k) for k,q in cs); a=0; worst=cs[0][0]
                for r,k in cs:
                    a+=k
                    if a>tot*.02: worst=r;break
                if worst<(3 if fs>=24 or(fs>=18.66 and fw>=700) else 4.5): bad.add((t,round(worst,2),fs,int(y)))
            if bad: print(u,vw,'LOW',sorted(bad)[:8])
            pg.close()
    for u in P:
        for w,h in ((320,640),(360,740),(640,450)):
            pg=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce'); pg.goto(U+u); pg.wait_for_timeout(400)
            for sp in (0,1):
                if sp: pg.add_style_tag(content='*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}')
                r=pg.evaluate('''()=>{const W=innerWidth,o=[];document.querySelectorAll('body *').forEach(e=>{if(e.closest('svg,.walkway,.chap,.common,.view,.stage .big,dialog'))return;const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width&&s.position!=='absolute'&&s.position!=='fixed'&&r.right>W+1)o.push(e.tagName+'.'+e.className+' '+Math.round(r.right))});return [document.documentElement.scrollWidth-W,o.slice(0,5)]}''')
                if r[0]>0 or r[1]: print(u,w,'spacing' if sp else 'plain',r)
            pg.close()
        pg=b.new_page(viewport={'width':1280,'height':900},reduced_motion='reduce'); pg.on('pageerror',lambda e:print('ERR',e)); pg.goto(U+u); pg.wait_for_timeout(500); n=0;bad=[];L=[]
        for i in range(140):
            pg.keyboard.press('Tab'); r=pg.evaluate('''()=>{const e=document.activeElement;if(e===document.body)return null;const r=e.getBoundingClientRect(),s=getComputedStyle(e),q=e.closest('label')?getComputedStyle(e.closest('label')):s;return [(e.getAttribute('aria-label')||e.textContent||e.id||e.name||'').trim().slice(0,26)||e.id||e.name,s.outlineStyle!=='none'||q.outlineStyle!=='none',r.bottom>0&&r.top<innerHeight]}''')
            if r is None: break
            n+=1; L.append(r[0])
            if not r[1] or not r[2]: bad.append(r)
        print(u,'tab stops',n,'problems',bad[:6])
        s=pg.evaluate('''()=>{const o=[];const ids={};document.querySelectorAll('[id]').forEach(e=>ids[e.id]=(ids[e.id]||0)+1);for(const k in ids)if(ids[k]>1)o.push('dup id '+k);document.querySelectorAll('img:not([alt])').forEach(e=>o.push('no alt '+e.src));let l=0;document.querySelectorAll('h1,h2,h3,h4').forEach(h=>{if(h.closest('dialog'))return;const n=+h.tagName[1];if(n>l+1)o.push('heading jump '+h.textContent.trim().slice(0,40));l=n});if(document.querySelectorAll('h1').length!==1)o.push('h1 count');document.querySelectorAll('button,a').forEach(e=>{if(!(e.getAttribute('aria-label')||e.textContent.trim()))o.push('no name '+e.outerHTML.slice(0,80))});document.querySelectorAll('input,textarea,select').forEach(e=>{if(!e.labels.length&&!e.getAttribute('aria-label'))o.push('no label '+e.name)});document.querySelectorAll('a,button,input').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.height<24&&!e.closest('p,li,dd'))o.push('small '+(e.textContent||e.name).slice(0,30)+r.height)});document.querySelectorAll('[aria-labelledby],[aria-controls]').forEach(e=>['aria-labelledby','aria-controls'].forEach(a=>{const v=e.getAttribute(a);v&&v.split(' ').forEach(i=>document.getElementById(i)||o.push('missing '+i))}));return o}''')
        print('  structure',s)
        for l in sorted(set(pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)"))):
            if l.startswith(U):
                f=l.split('#')[1] if '#' in l else ''; q=b.new_page(); r=q.goto(l); 
                if (r and r.status!=200) or (f and not q.evaluate("f=>!!document.getElementById(f)",f)): print('BROKEN',l)
                q.close()
        pg.close()
    b.close()
