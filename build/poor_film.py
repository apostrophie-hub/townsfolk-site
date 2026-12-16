"""Film: Poor People's Campaign. python3 poor_film.py -> /home/claude/w/film_pp.html, shot with FILM=film_pp OUT=fr_pp ruth_shoot.py
One camera along one wall: the painting, the 1968 drawing above our march, the handshake, and back to the finished website."""
import os,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
P='/home/claude/p/'; I='/home/claude/site/work/poor-peoples-campaign/img/'; U='http://127.0.0.1:8124/work/poor-peoples-campaign/site/index.html'; S='/home/claude/sr/'
a=np.load(P+'march.npy'); im=Image.fromarray(a).resize((4600,1078),3); k=Image.new('RGBA',im.size,(26,24,23,0)); k.putalpha(im); k.save(P+'f_march.png')
Image.open(I+'faces.webp').convert('RGB').save(P+'f_faces.png'); import cv2
r=cv2.imread(S+'rosa3.png').astype(np.float32); h,w=r.shape[:2]; r=r[round(.006*h):round(.99*h),round(.004*w):round(.997*w)]; cv2.imwrite(P+'f_rosa.png',np.clip((r-6)/240*255,0,255).astype(np.uint8))
Image.open(I+'c-mule.webp').convert('RGB').save(P+'f_mule.png'); Image.open(I+'paper.webp').save(P+'f_paper.png'); Image.open(I+'wear.webp').save(P+'f_wear.png')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking'])
    for n,w,h,s,v in (('web',1440,860,4/3,'connect'),('cell',390,810,2,'art')):
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=s,reduced_motion='reduce'); pg.goto(U+'#'+v); pg.evaluate("document.documentElement.classList.add('embed')"); pg.wait_for_timeout(1200); pg.evaluate("dispatchEvent(new Event('resize'))"); pg.wait_for_timeout(500); pg.screenshot(path=P+f'f_{n}.png')
        if n=='web': pg.add_style_tag(content='.hc .ti{opacity:0}'); pg.wait_for_timeout(200); pg.screenshot(path=P+'f_web0.png')
        pg.close()
    pg=b.new_page(viewport={'width':700,'height':960},device_scale_factor=1.5); pg.goto(U.replace('site/index.html','index.html')); pg.add_style_tag(content='.wall{display:block!important;width:344px}.po{transform:none!important;box-shadow:none!important;min-height:470px}.po:not(:first-child){display:none!important}'); pg.evaluate("document.querySelector('.wall').scrollIntoView()"); pg.wait_for_timeout(700); pg.locator('.po').first.screenshot(path=P+'f_p1.png'); pg.close(); b.close()
H='''<!DOCTYPE html><meta charset="utf-8"><style>@font-face{font-family:Anton;src:url(/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf)}@font-face{font-family:Song;src:url(/home/claude/site/work/poor-peoples-campaign/fonts/song-italic.woff)}*{box-sizing:border-box}body{margin:0;background:#a3262e;overflow:hidden}#f{position:relative;width:1920px;height:1080px;overflow:hidden}#f>*,#f div>*{position:absolute}img{display:block}
#ground{inset:0;background:url(P/f_paper.png) 0 0/420px,radial-gradient(90% 100% at 52% 42%,#b0303a,#a3262e 48%,#84191f)}
#wall{left:0;top:0;width:3840px;height:1080px}#pa{left:0;top:0;width:1920px;height:1080px;overflow:hidden;background:#1b1a33}#pa img{left:0;top:0;width:1920px;height:1110px;transform-origin:0 0}#sh1{inset:0;background:radial-gradient(74% 92% at 0% 100%,#14132af5,#14132acc 44%,#14132a00)}
#pp{left:1920px;top:0;width:1920px;height:1080px;background:url(P/f_paper.png) 0 0/420px,#efe9dd;overflow:hidden}#m{left:0;bottom:0;height:330px;width:9000px}#m img{height:330px;width:1408px;top:0}
#pr{left:118px;top:64px;width:1046px;background:#fffdf8;padding:15px 15px 0;box-shadow:0 2px 4px #1a181744,0 50px 60px -34px #1a1817aa}#pr img{position:static;width:1016px;height:587px}#pr p{position:static;margin:0;padding:13px 2px 15px;font:italic 400 30px/1.2 Song;color:#1a1817;text-align:right}
h1{margin:0;font:400 100px/.93 Anton;white-space:nowrap;padding:.04em 0;-webkit-mask:url(WEAR) 0 0/1300px auto}#t1{left:104px;top:560px;font-size:222px;color:#fffaf0}#t2{left:1246px;top:170px;font-size:136px;color:#a3262e}
#site{left:0;top:0;width:1920px;height:1147px;transform-origin:0 0}#site .sh{inset:-62px 0 0;border-radius:18px;box-shadow:0 90px 130px -50px #2b0408cc,0 10px 40px #2b040855}#site .clip{inset:0;overflow:hidden;border-radius:0 0 16px 16px}#site .bar{left:0;right:0;top:-62px;height:63px;background:#ddd6c8;border-radius:16px 16px 0 0}#site .bar i{top:23px;width:17px;height:17px;border-radius:50%;background:#9a9184}#site .bar b{left:660px;width:600px;top:13px;height:37px;border-radius:9px;background:#fff;font:500 19px/37px "Atkinson Hyperlegible Next",Verdana,sans-serif;text-align:center;color:#1a1817}
#site img{width:1920px;height:1147px;left:0;top:0}.po{box-shadow:0 2px 6px #2b040866,0 60px 70px -34px #2b0408bb}#p1{width:420px;background:#fffdf8;padding:13px 13px 0}#p1 img{position:static;width:394px;height:296px}#p1 p{position:static;margin:0;padding:9px 2px 11px;font:italic 400 24px/1.2 Song;color:#1a1817}#p2{width:318px;height:435px}#p2 img{width:100%;height:100%}#cell{width:270px;height:546px;border-radius:40px;background:#0f0d0c;box-shadow:0 60px 80px -30px #2b0408dd,0 0 0 2px #6f675b;overflow:hidden}#cell img{left:11px;top:11px;width:248px;height:524px;border-radius:30px;object-fit:cover;object-position:top}</style>
<div id="f"><div id="ground"></div><div class="po" id="p1"><img src="P/f_mule.png"><p>The mule train, 1968</p></div><div class="po" id="p2"><img src="P/f_p1.png"></div>
<div id="wall"><div id="pa"><img id="ro" src="P/f_rosa.png"><div id="sh1"></div><h1 id="t1">FIRST A<br>PICTURE.</h1></div><div id="pp"><div id="m"></div><div id="pr"><img src="P/f_faces.png"><p>Herman “Kofi” Bailey’s drawing for the campaign, 1968</p></div><h1 id="t2">IN BETWEEN,<br>EVERYBODY.</h1></div></div>
<div id="site"><div class="sh" id="sh"></div><div class="bar" id="bar"><i style="left:26px"></i><i style="left:54px"></i><i style="left:82px"></i><b>Poor People’s Campaign</b></div><div class="clip"><img id="w0" src="P/f_web0.png"><img id="w1" src="P/f_web.png"></div></div><div id="cell"><img src="P/f_cell.png"></div></div>
<script>const $=i=>document.getElementById(i),DUR=24,C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),S=(t,a,b)=>{const x=C((t-a)/(b-a));return x*x*x*(x*(x*6-15)+10)},L=(a,b,k)=>a+(b-a)*k,X=(a,b,k)=>Math.exp(L(Math.log(a),Math.log(b),k));
for(let i=0;i<6;i++){const e=new Image();e.src='P/f_march.png';e.style.left=(i*1407.5)+'px';$('m').append(e)}
const foc=(e,k,bl)=>{e.style.opacity=k;e.style.filter=k>=1||bl===0?'none':`blur(${(bl*(1-k)).toFixed(2)}px)`};
window.frame=t=>{
 /* the painting: begin near her face, step back until the whole window is there */
 const z=S(t,-1.2,6.2),sc=X(1.62,1.0,z)*(1+.004*t*(1-z)),fx=L(1000,960,z),fy=L(380,540,z);const cy=540,cx=960;$('ro').style.transform=`translate(${cx-fx*sc}px,${Math.min(0,cy-fy*sc)}px) scale(${sc})`;
 $('sh1').style.opacity=S(t,2.6,5.0);foc($('t1'),S(t,3.4,5.2),18);
 /* along the wall */
 const a=S(t,5.6,10.2),b2=S(t,11.6,16.4),off=1920*a+1920*b2;$('wall').style.transform=`translateX(${-off}px)`;$('wall').style.display=off>=3839.5?'none':'block';
 $('pr').style.transform=`translateX(${160*(1-a)-120*b2}px) rotate(-1deg) scale(${1+.006*C(t-8,0,9)})`;$('m').style.transform=`translateX(${-200-30*t+120*(1-a)}px)`;foc($('t2'),S(t,8.4,10.4),16);
 /* the handshake, and back to the website */
 const b=S(t,17.6,21.8),q=L(1.08,.600,b),sx=L(960,1052,b),sy=L(540,556,b),my=L(640,542,b),e=$('site');e.style.display=b2<=0?'none':'block';e.style.transform=`translate(${sx-960*q+1996.8*(1-b2)}px,${sy-my*q}px) scale(${q})`;$('w1').style.opacity=S(t,15.6,17.2);$('bar').style.opacity=$('sh').style.opacity=S(t,17.6,18.8);
 const A=S(t,19.0,21.6),B=S(t,19.5,22.1),D=S(t,19.6,22.2);const q1=$('p1'),q2=$('p2'),c=$('cell');q1.style.left=L(112,54,A)+'px';q1.style.top='84px';q1.style.transform=`scale(${L(.95,1,A)}) rotate(-2deg)`;foc(q1,A,9);q2.style.left=L(230,142,B)+'px';q2.style.top='506px';q2.style.transform=`scale(${L(.95,1,B)}) rotate(1.4deg)`;foc(q2,B,9);c.style.left='1566px';c.style.top=L(500,456,D)+'px';c.style.transform=`scale(${L(.96,1,D)})`;foc(c,D,9);c.style.display=D<=0?'none':'block';
 $('f').style.transform=`scale(${1+.012*S(t,21,24.4)})`};frame(0)</script>'''.replace('P/',P).replace('WEAR','data:image/webp;base64,'+__import__('base64').b64encode(open(I+'wear.webp','rb').read()).decode())
open('/home/claude/w/film_pp.html','w').write(H); print('film page')
