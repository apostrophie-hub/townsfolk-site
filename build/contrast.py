# pixel check for text that sits on drawings: hide the text, read the pixels behind it, keep the worst case
import io
from PIL import Image
from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8124/'
def L(c): 
    f=lambda v:v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4
    r,g,b=[f(x/255) for x in c[:3]]; return .2126*r+.7152*g+.0722*b
def cr(a,b): a,b=sorted((L(a),L(b)),reverse=True); return (a+.05)/(b+.05)
JS='''()=>{const o=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode()){const t=w.currentNode;if(!t.textContent.trim())continue;const e=t.parentElement;if(e.closest(".vh"))continue;if(e.closest('svg,script,style,noscript'))continue;const s=getComputedStyle(e);if(s.visibility==='hidden'||!e.offsetParent&&s.position!=='fixed')continue;const r=document.createRange();r.selectNodeContents(t);for(const b of r.getClientRects()){if(b.width<3||b.height<3||b.right<0||b.left>innerWidth)continue;o.push([t.textContent.trim().slice(0,40),s.color,parseFloat(s.fontSize),+s.fontWeight,b.left+scrollX,b.top+scrollY,b.width,b.height])}}return o}'''
n=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for mode in ('day','evening'):
      for vw in (1680,1440,1280,1100,1024,900,860,720,540,390,320):
        ctx=b.new_context(viewport={'width':vw,'height':900},reduced_motion='reduce'); ctx.add_init_script("try{localStorage.setItem('tf-time','%s')}catch(e){}"%mode); pg=ctx.new_page()
        pages=['index.html'] if mode=='evening' else ['index.html','evaluate.html','capability.html','towns.html','schools.html','libraries.html','museums.html','visitors.html','agencies.html','demo/index.html']
        if mode=='day' and vw not in (1440,1024,720,390): pages=['index.html']
        for u in pages:
            pg.goto(U+u); pg.wait_for_timeout(350); T=pg.evaluate(JS)
            pg.add_style_tag(content='*{color:transparent!important;text-decoration-color:transparent!important}svg text{fill:transparent!important}::placeholder{color:transparent!important}.timeb svg{visibility:hidden}')
            im=Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert('RGB'); bad=set()
            for t,c,fs,fw,x,y,w,h in T:
                if y<0 or y>=im.height or x>=im.width: continue
                col=[float(v) for v in c[c.index('(')+1:-1].split(',')][:3]
                box=im.crop((max(0,int(x)),max(0,int(y)),min(im.width,int(x+w)),min(im.height,int(y+h))))
                if box.width<2 or box.height<2: continue
                cs=box.getcolors(10**6); tot=sum(k for k,_ in cs)
                cs=sorted((cr(col,q),k) for k,q in cs); a=0; worst=cs[0][0]
                for v,k in cs:
                    a+=k
                    if a>tot*.01: worst=v;break
                big=fs>=24 or(fs>=18.66 and fw>=700)
                if worst<(3 if big else 4.5): bad.add((t,round(worst,2),fs))
            n+=1
            if bad: print(mode,vw,u,'LOW:',sorted(bad)[:10])
        ctx.close()
    b.close()
print('contrast pages checked',n)
