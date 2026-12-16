"""Film: Poor People's Campaign. python3 poor_film.py -> /home/claude/w/film_pp.html, shot with FILM=film_pp OUT=fr_pp ruth_shoot.py
One camera: the painting, out through the bus window, along the march, to the handshake, and back to the finished website."""
import os,subprocess,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
P='/home/claude/p/'; U='http://127.0.0.1:8124/work/poor-peoples-campaign/site/index.html'
import sys; sys.path.insert(0,P); import cv2
a=np.load(P+'march.npy'); im=Image.fromarray(a).resize((4600,1078),3); k=Image.new('RGBA',im.size,(21,20,43,0)); k.putalpha(im); k.save(P+'f_march.png'); k=Image.new('RGBA',im.size,(51,51,106,0)); k.putalpha(im); k.save(P+'f_march2.png')
Image.open(P+'art_key.png').save(P+'f_key.png')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking'])
    for n,w,h,s,v in (('web',1440,860,4/3,'connect'),('cell',390,810,2,'art')):
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=s,reduced_motion='reduce'); pg.goto(U+'#'+v); pg.evaluate("document.documentElement.classList.add('embed')"); pg.wait_for_timeout(900); pg.screenshot(path=P+f'f_{n}.png')
        if n=='web': pg.add_style_tag(content='.cov .t{opacity:0}'); pg.wait_for_timeout(200); pg.screenshot(path=P+'f_web0.png')
        pg.close()
    b.close()
def po(n,ink,pap,word,fn):
    from PIL import ImageDraw,ImageFont
    F=subprocess.run("fc-match -f '%{file}' Anton",shell=True,capture_output=True,text=True).stdout; W,H=900,1230; c=Image.new('RGB',(W,H),pap); m=Image.open(f'{P}b_{n}.png').convert('L').resize((756,756),3); m=Image.eval(m,lambda v:255-v); c.paste(Image.new('RGB',(756,756),ink),(72,80),m)
    f=ImageFont.truetype(F,100); f=ImageFont.truetype(F,int(min(100*756/f.getlength(word),352))); d=ImageDraw.Draw(c); bb=d.textbbox((0,0),word,font=f); d.text((450-(bb[0]+bb[2])/2,1010-(bb[1]+bb[3])/2),word,font=f,fill=ink); c.save(P+fn)
po('house','#15142b','#ffffff','HOMES','f_p1.png'); po('song','#f0743a','#15142b','SING','f_p2.png'); po('water','#ffffff','#33336a','WATER','f_p3.png')
H='''<!DOCTYPE html><meta charset="utf-8"><style>@font-face{font-family:Anton;src:url(/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf)}*{box-sizing:border-box}body{margin:0;background:#f0743a;overflow:hidden}#f{position:relative;width:1920px;height:1080px;overflow:hidden}#f>*,#f div>*{position:absolute}img{display:block}
#ground{inset:0;background:radial-gradient(90% 100% at 52% 42%,#f78650,#f0743a 48%,#dd5f25)}#paper{inset:0;background:#eaecf5}
#out,#key{left:0;top:0;width:1920px;height:827px;transform-origin:0 0}#out{overflow:visible}#sun{left:1306.7px;top:166.7px;width:360px;height:360px;border-radius:50%;background:#f0743a}#m,#m2{left:0;top:165.3px;height:333.3px}#m img,#m2 img{width:1422.2px;height:333.3px;top:0}#key img{width:1920px;height:827px}
#type{inset:0}#type h1{margin:0;left:62px;font:400 306px/.9 Anton;color:#e2571d;white-space:nowrap;letter-spacing:.002em}
#site{left:0;top:0;width:1920px;height:1147px;transform-origin:0 0}#site .sh{inset:-62px 0 0;border-radius:18px;box-shadow:0 90px 130px -50px #3c1203cc,0 10px 40px #3c120355}#site .clip{inset:0;overflow:hidden;border-radius:0 0 16px 16px}#site .bar{left:0;right:0;top:-62px;height:63px;background:#d3d6e6;border-radius:16px 16px 0 0}#site .bar i{top:23px;width:17px;height:17px;border-radius:50%;background:#8b8fb0}#site .bar b{left:660px;width:600px;top:13px;height:37px;border-radius:9px;background:#fff;font:500 19px/37px "Atkinson Hyperlegible Next",Verdana,sans-serif;text-align:center;color:#15142b}
#site img{width:1920px;height:1147px;left:0;top:0}.po{width:344px;height:470px;box-shadow:0 2px 6px #3c120366,0 60px 70px -34px #3c1203bb}.po img{width:100%;height:100%}#cell{width:270px;height:546px;border-radius:40px;background:#0a0a14;box-shadow:0 60px 80px -30px #3c1203dd,0 0 0 2px #55557a;overflow:hidden}#cell img{left:11px;top:11px;width:248px;height:524px;border-radius:30px;object-fit:cover;object-position:top}</style>
<div id="f"><div id="ground"></div><div class="po" id="p1"><img src="P/f_p1.png"></div><div class="po" id="p2"><img src="P/f_p2.png"></div><div id="paper"></div><div id="type"><h1 id="t1" style="top:30px">THE LAST</h1><h1 id="t2" style="top:312px">WILL BE FIRST</h1></div>
<div id="crowd" style="inset:0"><div id="out"><div id="sun"></div><div id="m"></div><div id="m2"></div></div></div><div id="key"><img src="P/f_key.png"></div>
<div id="site"><div class="sh" id="sh"></div><div class="bar" id="bar"><i style="left:26px"></i><i style="left:54px"></i><i style="left:82px"></i><b>Poor People’s Campaign</b></div><div class="clip"><img id="w0" src="P/f_web0.png"><img id="w1" src="P/f_web.png"></div></div><div id="cell"><img src="P/f_cell.png"></div></div>
<script>const $=i=>document.getElementById(i),DUR=24,C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),S=(t,a,b)=>{const x=C((t-a)/(b-a));return x*x*x*(x*(x*6-15)+10)},L=(a,b,k)=>a+(b-a)*k,X=(a,b,k)=>Math.exp(L(Math.log(a),Math.log(b),k));
for(const [id,f] of [['m','f_march.png'],['m2','f_march2.png']])for(let i=0;i<5;i++){const e=new Image();e.src='P/'+f;e.style.left=(i*1421.6)+'px';$(id).append(e)}
const foc=(e,k,bl)=>{e.style.opacity=k;e.style.filter=k>=1||bl===0?'none':`blur(${(bl*(1-k)).toFixed(2)}px)`};
window.frame=t=>{
 /* one camera. Near things grow faster than far things, so the bus opens up and the march fills the screen */
 const z=S(t,3.0,8.2),pan=S(t,.6,6.6),so=X(1.40,2.143,z)*(1+.006*t*(1-z)),sk=X(1.40,9.5,z*z*.5+z*.5)*(1+.006*t*(1-z)),tr=S(t,12.4,17.0),off=2060*tr;
 const fx=L(692,1400,pan),fy=L(360,342,pan),cx=960,cy=L(470,745,z);
 const ox=cx-fx*so,oy=cy-fy*so,yb=cy+(498.7-fy)*sk,by=1122-58*Math.log(1+Math.exp(Math.min(60,(1082-yb)/58)))-498.6*so;
 $('out').style.transform=`translate(${ox-off}px,${by}px) scale(${so})`;$('key').style.transform=`translate(${cx-fx*sk}px,${cy-fy*sk}px) scale(${sk})`;const kf=1-S(sk,4.2,7.4);$('key').style.opacity=kf;$('key').style.filter=kf<1&&kf>0?`blur(${(7*(1-kf)).toFixed(2)}px)`:'none';$('key').style.display=kf<=0?'none':'block';
 const w=-(1500+34*t);$('m').style.transform=$('m2').style.transform=`translateX(${w}px)`;const dark=S(t,4.6,8.0);$('m').style.opacity=dark;$('m2').style.opacity=1-dark*.999;
 $('sun').style.opacity=1-S(t,7.0,8.9);$('sun').style.transform=`translateY(${60*S(t,6.6,9.2)}px)`;
 $('type').style.transform=`translateX(${-off}px)`;foc($('t1'),S(t,8.0,9.7),16);foc($('t2'),S(t,8.6,10.4),16);$('type').style.display=$('out').style.display=tr>=1?'none':'block';if(tr<1)$('type').style.display=t<7.9?'none':'block';
 /* the handshake */
 const b=S(t,17.6,21.8),sc=L(1.06,.600,b),sx=L(960,1052,b),sy=L(540,556,b),my=L(632,542,b),e=$('site');e.style.display=tr<=0?'none':'block';const mk=L(30,0,S(t,14.2,16.8));e.style.webkitMaskImage=b>0||mk<=0?'none':`linear-gradient(90deg,#0000 ${mk*.3}%,#000 ${mk}%)`;{const pl=2002-2060*tr;$('crowd').style.webkitMaskImage=tr<=.02?'none':`linear-gradient(90deg,#000 ${pl-150}px,#0000 ${pl+170}px)`}e.style.transform=`translate(${sx-960*sc+2060*(1-tr)}px,${sy-my*sc}px) scale(${sc})`;$('w1').style.opacity=S(t,15.9,17.3);$('bar').style.opacity=$('sh').style.opacity=S(t,17.6,18.8);
 $('paper').style.opacity=t<17.1?1:0;
 const A=S(t,19.0,21.6),B=S(t,19.5,22.1),D=S(t,19.6,22.2);const q1=$('p1'),q2=$('p2'),c=$('cell');q1.style.left=L(150,92,A)+'px';q1.style.top='58px';q1.style.transform=`scale(${L(.95,1,A)}) rotate(-2deg)`;foc(q1,A,9);q2.style.left=L(240,152,B)+'px';q2.style.top='546px';q2.style.transform=`scale(${L(.95,1,B)}) rotate(1.4deg)`;foc(q2,B,9);c.style.left='1566px';c.style.top=L(500,456,D)+'px';c.style.transform=`scale(${L(.96,1,D)})`;foc(c,D,9);c.style.display=D<=0?'none':'block';
 $('f').style.transform=`scale(${1+.012*S(t,21,24.4)})`};frame(0)</script>'''.replace('P/',P)
open('/home/claude/w/film_pp.html','w').write(H); print('film page')
