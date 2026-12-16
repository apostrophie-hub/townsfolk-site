"""The short film, version 2. One continuous camera. Focus, light and long easing; nothing falls, spins or bounces.
Writes film.html with window.frame(t). ruth_shoot.py samples it several times per frame, which gives real motion blur."""
import re
exec(open('/home/claude/build/ruth.py').read().split("# ---- names")[0])
back,front=STREET.split('<!--front-->')
back=back.replace('<rect class="day" width="1600" height="800"','<rect class="day" x="-800" y="-900" width="3200" height="1800"').replace('<rect class="nightsky" width="1600" height="470"','<rect class="nightsky" x="-800" y="-900" width="3200" height="1370"')
stars=re.search(r'<g class="stars".*?</g>',front).group(0); lit=re.search(r'<g class="lit".*?</g>',front).group(0)
signs=front[front.index('<g class="ys"'):]; front=front[:front.index('<rect class="shade"')]
hero=re.search(r'<g class="ys" id="ys6".*?</g></g>',signs)
W_=sum(ADV[c] for c in 'TERRANCE RUTH')
let=lambda c,i:f'<svg class="g" id="g{i}" viewBox="0 -19 {ADV[c]} 19.4" style="width:{ADV[c]}px;height:19.4px"><path d="{GL[c]}"/></svg>'
svg=lambda cls,body:f'<svg class="L {cls}" viewBox="0 -100 1600 900" preserveAspectRatio="xMidYMid slice">{body}</svg>'
fw=sum(ADV[c] for c in 'FOR RALEIGH')
html=f'''<!DOCTYPE html><meta charset=utf-8><style>*{{box-sizing:border-box}}body{{margin:0;background:#000;overflow:hidden}}
#s{{position:relative;width:1920px;height:1080px;overflow:hidden;background:#f4f6f7}}#s>*{{position:absolute;left:0;top:0}}
.L{{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;overflow:visible}}
#world{{width:1920px;height:1080px;overflow:hidden}}
#tint{{position:absolute;inset:0;background:#4a5aa0;mix-blend-mode:multiply}}#near{{position:absolute;inset:0;width:1920px;height:1080px;overflow:hidden;filter:url(#nt)}}#sunlight{{position:absolute;inset:0;mix-blend-mode:screen;background:radial-gradient(circle at 51.6% 52%,#ffb46a 0,#ff9a4a66 22%,#ff9a4a00 62%)}}
#card{{width:1920px;height:1080px;transform-origin:0 0;overflow:hidden;background:linear-gradient(180deg,#fdfefe,#eef2f4)}}
#card>*{{position:absolute;left:0;top:0;transform-origin:0 0}}
.g{{fill:#0a0a0a;overflow:visible}}#blue{{width:1920px;height:1080px}}#dot{{width:200px;height:200px;border-radius:50%}}#mk,#fr{{overflow:visible}}#mk{{width:1000px;height:1000px}}
#fin{{width:1920px;height:1080px}}#fin>*{{position:absolute}}#half{{inset:0;background:linear-gradient(90deg,#3a9ac8 50%,#c4272b 50%)}}#glow{{inset:0;background:radial-gradient(60% 70% at 50% 46%,#ffffff16,#ffffff00)}}
#T{{left:80px;top:64px;width:1760px;overflow:visible;filter:none}}#T path{{fill:#fff}}#man{{height:850px;left:578px;top:230px;transform-origin:50% 100%}}
</style><div id=s>
<svg width=0 height=0><filter id=nt color-interpolation-filters="sRGB" x=0 y=0 width=1 height=1><feComponentTransfer><feFuncR type=linear slope=1 /><feFuncG type=linear slope=1 /><feFuncB type=linear slope=1 /></feComponentTransfer></filter></svg><div id=world>{svg("bk",back)}<div id=tint></div>{svg("bk st",stars)}<div id=near>{svg("fr1",front)}</div>{svg("fr1 li",lit)}{svg("fr1 sg",signs)}<div id=sunlight></div></div>
<div id=card><div id=blue></div>{''.join(let(c,i) for i,c in enumerate('TERRANCERUTH'))}<div id=dot></div><svg id=mk viewBox="0 0 1000 1000">{mark("i")}</svg><svg id=fr viewBox="0 -19 {fw} 19.4" style="width:{fw}px;height:19.4px">{word("FOR RALEIGH",0,0,18.5625,"#fff")}</svg></div>
<div id=fin><div id=half></div><svg id=T viewBox="0 -19 89 19.4">{word("TRUTH",0,0)}</svg><div id=glow></div><img id=man src="http://127.0.0.1:8124/work/terrance-ruth/img/ruth.webp"></div></div>
<script>
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),sg=(t,a,d)=>clamp((t-a)/d),mix=(a,b,t)=>a+(b-a)*t;
const bez=(x1,y1,x2,y2)=>x=>{{if(x<=0)return 0;if(x>=1)return 1;let lo=0,hi=1,u=x;const f=(a,b,u)=>3*a*u*(1-u)**2+3*b*u*u*(1-u)+u**3;for(let i=0;i<26;i++){{const v=f(x1,x2,u);v<x?lo=u:hi=u;u=(lo+hi)/2}}return f(y1,y2,u)}};
const glide=bez(.62,.02,.12,1),soft=bez(.4,0,.2,1),settle=bez(.16,.84,.3,1),cam=bez(.56,.03,.2,1),sm=t=>t*t*t*(t*(6*t-15)+10);
const adv={[ADV[c] for c in 'TERRANCERUTH']},CAP=18.5625,G=$$('.g'),SP={ADV[' ']};
const XA=(()=>{{let x=0;return adv.map((a,i)=>{{if(i===8)x+=SP;const r=x;x+=a;return r}})}})(),WA={W_};
const R4=XA.slice(8).map(x=>x-XA[8]);           // RUTH, letter by letter
const st={{A:{{k:1500/WA,w:WA}},B:{{gap:8.3}},C:{{gap:0}}}};
const wB=adv[0]+8.3+adv.slice(8).reduce((a,b)=>a+b,0),wC=wB-8.3;st.B.k=1230/wB;st.C.k=1250/wC;
const Y={[list(map(float,y[:3])) for y in YARDS]},HX=(Y[6][0])*1.2,HY=(Y[6][1]-58+100)*1.2,HW=168;
$('#ys6 .pop').innerHTML='<path stroke="#7d8c90" stroke-width="2.6" d="M-40 -52V2M40 -52V2"/><ellipse cx="-10" cy="2" rx="54" ry="5" fill="#1c5e49" opacity=".4"/>';
const S=$$('.ys').filter(e=>e.id!=='ys6').sort((a,b)=>Math.hypot(Y[+a.id.slice(2)][0]-768,Y[+a.id.slice(2)][1]-738)-Math.hypot(Y[+b.id.slice(2)][0]-768,Y[+b.id.slice(2)][1]-738));
const css=(e,o)=>Object.assign(e.style,o),fx=(e,o,b=0)=>{{e.style.opacity=o;e.style.filter=b>.05?`blur(${{b.toFixed(2)}}px)`:'none'}};
const DUR=window.DUR=21.5;
window.frame=t=>{{
 /* ---- the card: his name becomes the platform */
 const inn=settle(sg(t,.15,1.7)),ab=bez(.46,0,.14,1)(sg(t,2.5,2.2)),bc=glide(sg(t,5.95,2.1)),drift=1+.036*t/9;
 const k=mix(mix(st.A.k,st.B.k,ab),st.C.k,bc)*drift,gap=mix(st.B.gap,0,bc);
 const w=mix(mix(WA,wB,ab),wC,bc),base=mix(540+st.A.k*CAP/2,mix(540+st.B.k*CAP/2,800,bc),ab)+ (1-inn)*0;
 const X0=960-w*k/2,cy0=540,by=(base-cy0)*drift+cy0,xR=mix(XA[8],adv[0]+gap,ab);
 G.forEach((g,i)=>{{let x,o=1,b=0,s=1;
  if(i===0)x=0;else if(i>=8)x=xR+R4[i-8];else{{ /* the letters that leave: they lose focus and go, last one first */
   const q=soft(sg(t,2.35+(7-i)*.085,1.0));x=XA[i]*mix(1,.93,ab);o=1-q;b=q*15;s=1-.03*q}}
  const e=settle(sg(t,.1+Math.abs(i-5.5)*.05,1.5));o*=e;b+=(1-e)*18;
  g.style.transform=`translate(${{X0+x*k}}px,${{by-19*k}}px) scale(${{k*s}})`;fx(g,o,b/k*1)}});
 /* blur is set in local units, so divide by scale above */
 const dIn=settle(sg(t,4.0,1.0)),up=bez(.42,0,.12,1)(sg(t,5.55,1.9)),gr=glide(sg(t,6.25,1.75));
 const R=158*drift,mx=960,my=(334-540)*drift+540,r0=2.25*k,dx=X0+(adv[0]+2.6)*k,dy=by-2.25*k;
 const px=mix(dx,mx,bez(.6,0,.2,1)(sg(t,6.0,1.5))),py=mix(dy,my,up),r=mix(r0,R,gr);
 const red=soft(sg(t,4.9,.8)),mo=soft(sg(t,6.85,.8)),c=[mix(10,196,red),mix(10,39,red),mix(10,43,red)].map(Math.round);
 css($('#dot'),{{transform:`translate(${{px-r}}px,${{py-r}}px) scale(${{r/100}})`,background:`rgb(${{c}})`}});fx($('#dot'),dIn*(1-soft(sg(t,7.35,.35))),0);
 css($('#mk'),{{transform:`translate(${{px-r}}px,${{py-r}}px) scale(${{r/500}})`}});fx($('#mk'),mo,0);
 const bl=sm(sg(t,6.2,2.3)),Rr=bl*2500;$('#blue').style.background=bl<=0?'none':`radial-gradient(circle at ${{px}}px ${{py}}px,#3a9ac8 ${{Math.max(0,Rr-760)}}px,#3a9ac800 ${{Rr}}px)`;
 const f=settle(sg(t,7.5,1.5)),fk=k*.205;css($('#fr'),{{transform:`translate(${{960-{fw}*fk/2}}px,${{by+(CAP*.36)*k-0+(1-f)*14}}px) scale(${{fk}})`}});fx($('#fr'),f,(1-f)*14/fk);
 /* ---- one pull back, from the sign to the city */
 const q=cam(sg(t,8.9,5.4)),Z0=1920/HW,z=Math.exp(Math.log(Z0)*(1-q))*(1+.03*sm(sg(t,12.2,7))),Px=mix(960,HX,q),Py=mix(540,HY,q);
 const cz=HW/1920*z;css($('#card'),{{transform:`translate(${{Px-960*cz}}px,${{Py-540*cz}}px) scale(${{cz}})`,borderRadius:`${{mix(0,46,sg(t,8.9,.6))}}px`}});
 const on=t>8.85;$('#world').style.visibility=on?'visible':'hidden';
 if(on){{
  const F=`translate(${{Px-HX*z}}px,${{Py-HY*z}}px) scale(${{z}})`;$$('.fr1').forEach(e=>e.style.transform=F);
  /* the city sits far away, so it moves less and rises behind the roofs */
  const Cx=HX+(960-Px)/z,Cy=HY+(540-Py)/z,d=.34,zb=Math.pow(z,.42),bx=960+(Cx-960)*d,by2=540+(Cy-540)*d;
  $$('.bk').forEach(e=>e.style.transform=`translate(${{960-bx*zb}}px,${{540-by2*zb}}px) scale(${{zb}})`);
  const n=sm(sg(t,11.6,5.2));$$('.nightsky').forEach(e=>e.style.opacity=1-n);$('.st').style.opacity=1-soft(sg(t,11.6,2.6));$('.li').style.opacity=1-sm(sg(t,12.6,3.4));
  const tn=.94*(1-n);$('#tint').style.opacity=tn;['R','G','B'].forEach((c,i)=>$('#nt feFunc'+c).setAttribute('slope',mix(1,[74,90,160][i]/255,tn)));$('.sun').setAttribute('transform',`translate(0 ${{(1-settle(sg(t,11.7,5.8)))*310}})`);$('.rise').style.opacity=n;$('#sunlight').style.opacity=.34*Math.sin(Math.PI*clamp(sg(t,12.2,5.6)))**1.2;
  $$('.clouds').forEach(e=>e.setAttribute('transform',`translate(${{(t-12)*5}} 0)`));
  S.forEach((e,i)=>{{const v=settle(sg(t,11.7+i*.36,1.5));$('.pop',e).setAttribute('transform',`translate(0 ${{(1-v)*5}}) scale(${{mix(.94,1,v)}})`);e.style.opacity=soft(sg(t,11.7+i*.36,1.0))}});
 }}
 /* ---- the finished design comes up out of the light */
 const h=sm(sg(t,16.7,1.7));const fin=$('#fin');fin.style.visibility=t>16.65?'visible':'hidden';
 if(t>16.65){{const e=h*1760;$('#half').style.webkitMaskImage=$('#half').style.maskImage=`radial-gradient(circle at 50% 52%,#000 ${{Math.max(0,e-520)}}px,transparent ${{e}}px)`;$('#glow').style.opacity=h;
  css($('#world'),{{filter:h>0&&h<1?`blur(${{h*9}}px)`:'none'}});fx($('#card'),1,h>0&&h<1?h*9/cz:0);
  const z2=1+.024*(1-settle(sg(t,17.2,4.1)));
  /* he comes into focus first, and the word then opens behind him */
  const m=settle(sg(t,17.42,2.0));css($('#man'),{{transform:`translateY(${{(1-m)*46}}px) scale(${{mix(1.05,1,m)}})`}});fx($('#man'),soft(sg(t,17.42,.8)),(1-m)*26);
  $$('#T g>path').forEach((p,i)=>{{const v=sm(sg(t,18.05+Math.abs(i-2)*.11,1.25));p.style.opacity=v;p.style.filter=v<1?`blur(${{(1-v)*.8}}px)`:'none'}});$('#T').style.transform=`scale(${{z2}})`;$('#T').style.transformOrigin='50% 50%'}}
 else{{$('#world').style.filter='none';$('#card').style.opacity=1;$('#card').style.filter='none'}}
}};
</script>'''
open('/home/claude/w/film.html','w').write(html)
