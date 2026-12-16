"""The NAACP North Carolina film. One camera: the 2017 cover clears, the 2018 cover settles, the book opens, the seal carries us into the website.
Writes /home/claude/w/film_nc.html with window.frame(t). Frames: FILM=film_nc OUT=fr_nc python3 ruth_shoot.py all 0 2 (and all 1 2)."""
import re,io
from contextlib import redirect_stdout
with redirect_stdout(io.StringIO()): exec(open('/home/claude/build/naacp.py').read())
IMG='http://127.0.0.1:8124/work/naacp-north-carolina/img/'
full=lambda s:s.replace('href="img/a-',f'href="{IMG}a-').replace('img/march.webp',IMG+'march.webp').replace('src="img/',f'src="{IMG}')
BW,BH,T=800,1035.3,30
html=f'''<!DOCTYPE html><meta charset=utf-8><style>{css.replace('fonts/montserrat.woff','http://127.0.0.1:8124/work/naacp-north-carolina/fonts/montserrat.woff')}
*{{box-sizing:border-box}}html,body{{margin:0;background:#000;overflow:hidden}}p,h3,h4{{margin:0}}ul,ol{{list-style:none;margin:0;padding:0}}svg,img{{display:block;max-width:none}}
#s{{position:relative;width:1920px;height:1080px;overflow:hidden;background:#111}}#s>*{{position:absolute;left:0;top:0}}
.full{{width:1920px;height:1080px}}#lite{{background:radial-gradient(90% 90% at 50% 42%,#f7f6f3,#dcdad4)}}#drk{{background:radial-gradient(75% 85% at 56% 42%,#3b3a3c,#1a1a1b 58%,#0c0c0d)}}
#stage{{width:1920px;height:1080px;perspective:5400px}}#book{{position:absolute;left:960px;top:540px;width:0;height:0;transform-style:preserve-3d}}
#book>div,#cov>div{{position:absolute;left:0;top:0;width:{BW}px;height:{BH}px}}#cov{{transform-style:preserve-3d;transform-origin:0 50%}}#cov>div{{backface-visibility:hidden}}
#bk{{transform:translateZ(-{T}px);background:#d9d7d2;box-shadow:0 0 0 1px #0002,0 30px 120px 10px #000a}}
#eb{{height:{T}px!important;top:{BH}px!important;transform-origin:0 0;transform:rotateX(-90deg);background:repeating-linear-gradient(0deg,#f2f0eb 0 1.6px,#c4c1ba 1.6px 3px)}}
#er{{width:{T}px!important;left:{BW}px!important;transform-origin:0 0;transform:rotateY(90deg);background:repeating-linear-gradient(90deg,#f2f0eb 0 1.6px,#c4c1ba 1.6px 3px)}}
#el{{width:{T}px!important;transform-origin:0 0;transform:rotateY(90deg);background:linear-gradient(90deg,#e6e4df,#a7a49d)}}
#in{{background:#fbfaf8}}#cf svg{{width:{BW}px;height:{BH}px}}#shade{{position:absolute;inset:0;pointer-events:none}}
#cbk{{transform:rotateY(180deg)}}.pg,.pg.back{{position:absolute!important;inset:0!important;width:auto!important;transform:none!important;backface-visibility:visible!important}}
#sl0{{width:600px;height:600px;transform-origin:0 0}}#sl0 svg{{width:600px;height:600px}}
#web{{width:1920px;height:1130px;transform-origin:0 0;overflow:hidden;background:#fff}}#web .jq{{width:1920px}}#web .jn .sl{{opacity:0}}#web .jh img{{width:1920px;height:887px}}#web .jh div{{position:relative;z-index:1}}
#b2{{width:{BW}px;height:{BH}px;transform-origin:50% 50%}}#b2 svg{{width:100%;height:100%}}#b2w{{width:1920px;height:1080px;perspective:2600px}}
#b2>i{{position:absolute;top:0;bottom:0;left:100%;width:26px;transform-origin:0 0;transform:rotateY(90deg);background:repeating-linear-gradient(90deg,#f2f0eb 0 1.6px,#c4c1ba 1.6px 3px)}}#b2{{transform-style:preserve-3d}}#b2 svg{{box-shadow:0 40px 110px #000c}}#flat{{width:1600px;height:{BH}px;transform-origin:0 0;visibility:hidden}}#flat>div{{position:absolute;top:0;width:{BW}px;height:{BH}px;overflow:hidden}}#flat>div+div{{left:{BW}px}}
</style>{DEFS.replace('id="cv18"','id="cv18"').replace('img/march.webp',IMG+'march.webp')}<div id=s><div id=lite class=full></div><div id=drk class=full></div>
<div id=stage><div id=book><div id=bk></div><div id=el></div><div id=er></div><div id=eb></div><div id=in>{full(pages[2])}</div><div id=cov><div id=cf>{full(turn)}</div><div id=cbk>{full(pages[1])}</div></div></div></div>
<div id=flat><div>{full(pages[1])}</div><div>{full(pages[2])}</div></div><div id=white class=full></div><div id=web>{full(hero_site('wide'))}</div><div id=b2w><div id=b2>{CV}<i></i></div></div><div id=sl0>{SEALSVG('')}</div></div>
<script>
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),sg=(t,a,d)=>clamp((t-a)/d),mix=(a,b,t)=>a+(b-a)*t;
const bez=(x1,y1,x2,y2)=>x=>{{if(x<=0)return 0;if(x>=1)return 1;let lo=0,hi=1,u=x;const f=(a,b,u)=>3*a*u*(1-u)**2+3*b*u*u*(1-u)+u**3;for(let i=0;i<26;i++){{const v=f(x1,x2,u);v<x?lo=u:hi=u;u=(lo+hi)/2}}return f(y1,y2,u)}};
const glide=bez(.56,.02,.14,1),soft=bez(.4,0,.2,1),settle=bez(.16,.84,.3,1),cam=bez(.5,.02,.2,1),sm=t=>t*t*t*(t*(6*t-15)+10);
const css=(e,o)=>Object.assign(e.style,o),fx=(e,o,b=0)=>{{e.style.opacity=o;e.style.filter=b>.04?`blur(${{b.toFixed(2)}}px)`:'none';e.style.visibility=o<=0?'hidden':'visible'}};
const S=$('#turnsvg'),q=n=>$('.'+n,S),band=$('#tband'),clip=$('#tcr'),ph=$('.ph',S);
const O=[['o-quote',2.75],['o-dates',2.95],['o-seal',3.1],['o-names',3.25],['o-map',3.2],['o-top',3.65]].map(([n,a])=>[q(n),a]);
const LT=$$('.lt',q('nm')),LX=LT.map(l=>{{const b=l.getBBox();return b.x+b.width/2}}),C=(LX[0]+LX[4])/2;
const N=[['st',6.95],['ln',7.2],['th',7.4],['dt',7.6]].map(([n,a])=>[q(n),a]),R=[['r1',850,7.1],['r2',850,7.25]].map(([n,x,a])=>[q(n),x,a]);
const DUR=window.DUR=22.5,SX=-400,SY=474.7,SD=272;
window.frame=t=>{{
 /* the cover clears, and the new one settles */
 const open=settle(sg(t,.1,1.9));$('#stage').style.filter=open<1?`blur(${{((1-open)*22).toFixed(2)}}px)`:'none';$('#stage').style.opacity=t<14.9?open:0;$('#stage').style.visibility=t<14.9?'visible':'hidden';
 if(t<15){{
 S.style.filter=t<6.8?`grayscale(${{sm(sg(t,2.2,1.5)).toFixed(3)}})`:'none';band.style.visibility=t<6.75?'visible':'hidden';
 O.forEach(([e,a])=>{{const v=soft(sg(t,a,1.25));fx(e,1-v,v*16)}});
 const m=glide(sg(t,4.15,1.9)),y=mix(934,858,m),h=mix(526,1066,m);[band,clip].forEach(e=>{{e.setAttribute('y',y.toFixed(2));e.setAttribute('height',h.toFixed(2))}});
 const f=sm(sg(t,4.75,1.9)),z=mix(1.1,1,settle(sg(t,4.6,4.2)));fx(ph,f,(1-settle(sg(t,4.75,2.1)))*16);ph.setAttribute('transform',`translate(${{850*(1-z)}} ${{1391*(1-z)}}) scale(${{z}})`);
 LT.forEach((l,i)=>{{const e=settle(sg(t,6.1+Math.abs(i-2)*.1,1.7));l.setAttribute('transform',`translate(${{((C-LX[i])*.2*(1-e)).toFixed(2)}} 0)`);fx(l,soft(sg(t,6.1+Math.abs(i-2)*.1,1.1)),(1-e)*12)}});
 N.forEach(([g,a])=>{{const e=settle(sg(t,a,1.4));fx(g,soft(sg(t,a,1)),(1-e)*9)}});R.forEach(([g,x,a])=>{{const e=glide(sg(t,a,1.5));g.setAttribute('transform',`translate(${{x*(1-e)}} 0) scale(${{Math.max(.0001,e)}} 1)`)}});
 /* one camera */
 const e1=cam(sg(t,7.7,3.1)),e2=cam(sg(t,9.9,2.9)),e3=cam(sg(t,12.15,2.7)),k=(a,c,d,e)=>a+(c-a)*e1+(d-c)*e2+(e-d)*e3;
 const x=k(400,400,0,SX),y2=k(517.6,517.6,517.6,SY),dr=mix(.84,.9,sg(t,0,9)),s=Math.exp(k(Math.log(dr),Math.log(.7),Math.log(.78),Math.log(1.95))),rx=k(0,44,0,0),rz=k(0,-26,0,0),op=glide(sg(t,10.35,2.5));
 $('#book').style.transform=`scale3d(${{s}},${{s}},${{s}}) rotateX(${{rx}}deg) rotateZ(${{rz}}deg) translate(${{-x}}px,${{-y2}}px)`;$('#cov').style.transform=`translateZ(.6px) rotateY(${{-180*op}}deg)`;
 const fl=t>=12.9&&t<14.9;$('#flat').style.visibility=fl?'visible':'hidden';$('#flat').style.transform=`translate(${{960-(x+800)*s}}px,${{540-y2*s}}px) scale(${{s}})`;if(fl)$('#stage').style.visibility='hidden';
 fx($('#drk'),sm(sg(t,6.9,2.7)));window.sealAt=[960+(SX-x)*s,540+(SY-y2)*s,SD*s]}}
 else{{fx($('#drk'),1);$('#flat').style.visibility='hidden'}}
 /* the seal carries us through */
 const wh=sm(sg(t,13.15,1.65)),W=$('#white');W.style.visibility=t>13.15?'visible':'hidden';if(t>13.15){{const r=wh*1900;W.style.background=`radial-gradient(circle at ${{window.sealAt[0]}}px ${{window.sealAt[1]}}px,#fff ${{Math.max(0,r-620)}}px,#fff0 ${{r}}px)`}}
 const up=glide(sg(t,14.55,1.9)),pb=cam(sg(t,18.0,3.0)),wz=mix(1+.02*sg(t,15,4),.605,pb),wx=mix(960-960*(1+.02*sg(t,15,4)),656,pb),wy=mix(0,198,pb);
 const d0=window.sealAt?window.sealAt[2]:530,sx=mix(window.sealAt?window.sealAt[0]:960,960,up),sy=mix(window.sealAt?window.sealAt[1]:540,121,up),sd=mix(d0,215,up),se=$('#sl0');
 se.style.visibility=t>13.1?'visible':'hidden';const SS=sd/(600*800/804);let cx=sx,cy=sy,cs=SS;if(t>15.2){{cx=wx+sx*wz;cy=wy+sy*wz;cs=SS*wz}}else{{const g=1+.02*sg(t,15,4);cx=960+(sx-960)*g;cy=sy*g;cs=SS*g}}
 se.style.transform=`translate(${{cx-300*cs}}px,${{cy-300*cs}}px) scale(${{cs}})`;
 /* the website */
 const web=$('#web');web.style.visibility=t>14.7?'visible':'hidden';if(t>14.7){{css(web,{{transform:`translate(${{wx}}px,${{wy}}px) scale(${{wz}})`,borderRadius:`${{26*pb}}px`,boxShadow:pb>0?`0 60px 140px rgba(0,0,0,${{.6*pb}})`:'none',height:`${{mix(1130,1129,pb)}}px`}});
  const im=settle(sg(t,14.95,2.3)),jh=$('.jh',web),rv=glide(sg(t,14.85,1.9));jh.style.webkitMaskImage=jh.style.maskImage=rv<1?`linear-gradient(0deg,#000 ${{mix(-60,100,rv)}}%,transparent ${{mix(0,160,rv)}}%)`:'none';
  $('img',jh).style.transform=`scale(${{mix(1.12,1,im)}})`;$('img',jh).style.filter=im<1?`blur(${{((1-im)*14).toFixed(2)}}px)`:'none';
  $$('.jn span',web).forEach((e,i)=>{{const a=15.7+Math.abs(i-1.5)*.07;fx(e,soft(sg(t,a,1)),(1-settle(sg(t,a,1.2)))*6)}});
  [['b i',15.9],['p',16.5],['em',16.75]].forEach(([n,a])=>{{const e=$('.jh div '+n,web),v=settle(sg(t,a,1.5));fx(e,soft(sg(t,a,1.05)),(1-v)*11)}});
  const B=$('.jh div b',web);B.style.letterSpacing=`${{mix(.14,.012,settle(sg(t,15.9,2)))}}em`;fx(B,soft(sg(t,15.9,1.1)),(1-settle(sg(t,15.9,1.5)))*12)}}
 W.style.opacity=1-sm(sg(t,18.0,1.5));
 /* the book comes back to stand beside it */
 const bb=settle(sg(t,18.9,2.6)),b2=$('#b2');b2.style.visibility=t>18.9?'visible':'hidden';b2.style.transform=`translate(${{398-400+mix(-40,0,bb)}}px,${{540-517.6}}px) rotateY(${{mix(28,18,bb)}}deg) scale(${{mix(.71,.735,bb)}})`;fx(b2,soft(sg(t,18.9,1.2)),(1-bb)*16);if(t<=18.9)b2.style.visibility='hidden';
}};
</script>'''
open('/home/claude/w/film_nc.html','w').write(html); print('film page',len(html))
