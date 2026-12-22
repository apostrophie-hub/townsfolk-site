"""Finds any word that leaves the screen or the box that it belongs to. Runs at several sizes and with larger text settings."""
import sys
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8124/'; P={'own':['work/garden-park/index.html','work/creal/index.html','work/creal/site/index.html','work/on-the-way-to-winning/index.html','index.html'],'rest':['agencies.html', 'capability.html', 'demo/index.html', 'email/signature.html', 'evaluate.html', 'libraries.html', 'museums.html', 'schools.html', 'towns.html', 'visitors.html'],'site':['work/poor-peoples-campaign/site/index.html#'+v for v in('home','why','story','art','action','connect')],'case':['work/poor-peoples-campaign/index.html'],'others':['index.html','work/naacp-north-carolina/index.html','work/naacp-north-carolina/site/index.html#home','work/naacp-north-carolina/site/index.html#march','work/terrance-ruth/index.html','work/terrance-ruth/site/index.html']}
JS='''()=>{const W=innerWidth,o=[],seen=new Set(),w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const s=n.textContent.trim();if(!s)continue;const e=n.parentElement;if(e.closest('script,style,noscript,option,dialog:not([open]),.vh,.skip,iframe,[hidden],.trk .p2,.trk .p3,[data-ok-overflow],.oval+span'))continue;const c=getComputedStyle(e);if(c.visibility==='hidden'||+c.opacity===0||c.display==='none')continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects()){if(r.width<2||r.height<2)continue;let why='';
let sc=false;for(let a=e;a&&a!==document.body;a=a.parentElement){const k=getComputedStyle(a);if(/auto|scroll/.test(k.overflowX)){sc=true;break}}
if(!sc&&(r.right>W+1.5||r.left<-1.5))why='screen '+Math.round(r.left)+'..'+Math.round(r.right);
if(!why)for(let a=e;a&&a!==document.body&&!e.closest('svg');a=a.parentElement){const k=getComputedStyle(a),b=a.getBoundingClientRect();const box=k.overflowX!=='visible'||k.overflowY!=='visible'||(k.backgroundColor!=='rgba(0, 0, 0, 0)')||parseFloat(k.borderLeftWidth)>0;if(/auto|scroll/.test(k.overflowX))break;if(box&&b.width>0){if(r.right>b.right+2||r.left<b.left-2)why='box '+a.tagName+'.'+a.className+' by '+Math.round(Math.max(r.right-b.right,b.left-r.left));else if(k.overflowY==='hidden'&&r.bottom>b.bottom+6)why='cut below '+a.tagName+'.'+a.className;break}}
if(why){const key=s.slice(0,24)+why.slice(0,14);if(!seen.has(key)){seen.add(key);o.push(s.slice(0,24)+' | '+why)}}}}if(document.documentElement.scrollWidth>W+1)o.push('PAGE wider by '+(document.documentElement.scrollWidth-W));return o}'''
S=[(320,640),(360,740),(390,844),(430,840),(844,390),(768,1024),(1024,768),(1280,720),(1440,900),(1920,1080)]
which=sys.argv[1]; Z=[int(z) for z in (sys.argv[2].split(',') if len(sys.argv)>2 else ['100','124','150'])]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking']); bad=0;runs=0
    for z in Z:
        for w,h in S:
            c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,is_mobile=True,has_touch=True); pg=c.new_page(); pg.on('pageerror',lambda e:print('ERR',e))
            pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='html{-webkit-text-size-adjust:%d%%!important;text-size-adjust:%d%%!important}';document.head.append(s)})"%(z,z))
            for u in P[which]:
                pg.goto('about:blank'); pg.goto(B+u); pg.wait_for_timeout(450 if which=='site' else 700); r=pg.evaluate(JS); runs+=1
                if r: bad+=1; print(z,w,u.split('/')[-1] if which=='site' else u,r[:5])
            c.close()
    b.close(); print('pages checked',runs,'with a problem',bad)
