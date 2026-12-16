const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),seg=(p,a,b)=>clamp((p-a)/(b-a)),io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,out=t=>1-Math.pow(1-t,3);
if(!calm)document.documentElement.classList.add('go');
/* ballot strip: an oval fills when you have read that part */
{const L=$$('.ballot a'),S=L.map(a=>$(a.getAttribute('href')));let cur=-1;
const f=()=>{let k=-1;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.45)k=i});if(k===cur)return;cur=k;L.forEach((a,i)=>{a.classList.toggle('seen',i<=k);i===k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})};
addEventListener('scroll',f,{passive:true});f()}
/* the idea: one function draws any moment between his full name and the platform */
{const box=$('.idea'),pin=$('.idea .pin'),svg=$('#ideasvg'),G=$$('#ideasvg .gl'),A=G.map(g=>+g.dataset.a),dot=$('#idot'),flood=$('#iflood'),mk=$('#imark'),fr=$('#ifor'),beats=$$('.beats li');
const CAP=18.5625;
const sm=t=>t*t*t*(t*(6*t-15)+10),mix=(a,b,t)=>a+(b-a)*t;
const XA=[],SPC=7.249;{let x=0;A.forEach((a,i)=>{if(i===8)x+=SPC;XA[i]=x;x+=a})}
const WA=XA[11]+A[11],R4=XA.slice(8).map(x=>x-XA[8]),WR=WA-XA[8],GB=8.3;
window.drawIdea=(p,W,H)=>{
 svg.setAttribute('viewBox',`0 0 ${W} ${H}`);const small=W<700,V=H-(small?128:158);
 const ab=sm(seg(p,.14,.36)),bc=sm(seg(p,.57,.76)),rise=sm(seg(p,.52,.72)),fit=w=>Math.min(W*(small?.9:.84)/w,V*(small?.3:.37)/CAP);
 const wB=A[0]+GB+WR,wC=A[0]+WR,w=mix(mix(WA,wB,ab),wC,bc),k=mix(mix(fit(WA)*WA,fit(wB)*wB,ab),fit(wC)*wC,bc)/w,x0=(W-w*k)/2,cap=CAP*k,kC=fit(wC)*CAP;
 const R=Math.min(V*(small?.2:.185),W*.24),g1=V*(small?.04:.045),fh=kC*.2,tot=2*R+g1+kC+g1+fh,t0=Math.max(V*.02,(V-tot)/2),yC=t0+2*R+g1+kC;
 const y=mix(V/2+cap/2,yC,rise),xR=mix(XA[8],A[0]+mix(GB,0,bc),ab);
 G.forEach((g,i)=>{let x=0,o=1;if(i>7)x=xR+R4[i-8];else if(i){x=XA[i]*mix(1,.93,ab);o=1-sm(seg(p,.09+(7-i)*.011,.21+(7-i)*.011))}
  g.setAttribute('transform',`translate(${(x0+x*k).toFixed(2)} ${y.toFixed(2)}) scale(${k.toFixed(4)})`);g.setAttribute('opacity',o.toFixed(3))});
 const cx=W/2,cy=t0+R,di=sm(seg(p,.28,.38)),red=sm(seg(p,.4,.5)),up=sm(seg(p,.47,.63)),gr=sm(seg(p,.58,.77));
 const ex=mix(x0+(A[0]+2.6)*k,cx,sm(seg(p,.565,.72))),ey=mix(y-2.25*k,cy,up),er=mix(2.25*k,R,gr);
 dot.setAttribute('cx',ex.toFixed(1));dot.setAttribute('cy',ey.toFixed(1));dot.setAttribute('r',er.toFixed(1));dot.setAttribute('opacity',(di*(1-sm(seg(p,.74,.79)))).toFixed(3));dot.setAttribute('fill',`rgb(${Math.round(mix(10,196,red))} ${Math.round(mix(10,39,red))} ${Math.round(mix(10,43,red))})`);
 flood.setAttribute('cx',ex.toFixed(1));flood.setAttribute('cy',ey.toFixed(1));flood.setAttribute('r',(Math.hypot(W,H)*1.55*sm(seg(p,.57,.82))).toFixed(1));
 mk.setAttribute('transform',`translate(${ex.toFixed(1)} ${ey.toFixed(1)}) scale(${(er/500).toFixed(4)}) translate(-500 -500)`);mk.setAttribute('opacity',sm(seg(p,.67,.76)).toFixed(3));
 const f=sm(seg(p,.8,.9)),fk=kC*.2/CAP,fw=+fr.dataset.w*fk;fr.setAttribute('transform',`translate(${((W-fw)/2).toFixed(1)} ${(y+g1+fh+(1-f)*8).toFixed(1)}) scale(${fk.toFixed(4)})`);fr.setAttribute('opacity',f.toFixed(3))};
const b=p=>{const n=p<.14?0:p<.44?1:p<.62?2:3;beats.forEach((l,i)=>{l.classList.toggle('on',i===n);l.classList.toggle('was',i<=n)})};
let prog=0,auto=null;
const size=()=>[pin.clientWidth,pin.clientHeight];
/* the drawing follows the scroll with a little glide, so a mouse wheel does not make it jump */
let want=0,raf=0;const glide=()=>{const d=want-prog;if(auto!==null||Math.abs(d)<.0004){if(auto===null){prog=want;drawIdea(prog,...size());b(prog)}raf=0;return}prog+=d*.13;drawIdea(prog,...size());b(prog);raf=requestAnimationFrame(glide)};
const tick=()=>{if(auto!==null)return;const r=box.getBoundingClientRect(),t=57;want=clamp((t-r.top)/(r.height-pin.offsetHeight));if(r.bottom<0||r.top>innerHeight){prog=want;return}if(!raf)raf=requestAnimationFrame(glide)};
if(calm){const f=()=>{const w=svg.clientWidth;drawIdea(1,w,svg.clientHeight)};f();addEventListener('resize',f)}
else{drawIdea(0,...size());b(0);addEventListener('scroll',tick,{passive:true});addEventListener('resize',()=>{auto===null?tick():0;drawIdea(prog,...size())});
$('#ideaplay').onclick=()=>{if(auto!==null)return;scrollTo({top:box.offsetTop-57+(box.offsetHeight-pin.offsetHeight)*.02,behavior:'instant'});const t0=performance.now(),T=8200;auto=1;const st=n=>{const q=(n-t0)/T;prog=clamp(q);drawIdea(prog,...size());b(prog);if(q<1&&auto!==null)requestAnimationFrame(st);else{auto=null;scrollTo({top:box.offsetTop-57+(box.offsetHeight-pin.offsetHeight)*.97,behavior:'instant'});prog=want=1;}};requestAnimationFrame(st)};
['wheel','touchmove'].forEach(e=>addEventListener(e,()=>{auto=null},{passive:true}))}}
/* the mark, in layers */
{const c=$('#cube'),s=$('#spread'),B=$$('.parts button');const set=v=>{c.style.setProperty('--s',v);s.value=Math.round(v*100)};
s.oninput=()=>{c.style.setProperty('--s',s.value/100);moved=1};let moved=0;
B.forEach(b=>b.onclick=()=>{const on=b.getAttribute('aria-pressed')!=='true';B.forEach(x=>x.setAttribute('aria-pressed',x===b&&on));c.classList.toggle('pick',on);$$('svg',c).forEach(g=>g.classList.toggle('up',on&&b.dataset.l.split(' ').includes(g.dataset.l)));if(on&&+s.value<40)set(.8)});
if(calm)set(0);else new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();setTimeout(()=>{if(!moved)set(.85)},500)}},{threshold:.55}).observe(c)}
/* the campaign site, live in a browser and a phone */
{const F=$$('#site iframe'),B=$$('.chap [data-go]'),say=$('#why1'),tb=$('.tour'),en=$('.enter');let i=0,tm=null,on=false,vis=false,mine=false;
const z=()=>$$('#site .view').forEach(v=>{const f=$('iframe',v);f.style.setProperty('--z',v.clientWidth/f.offsetWidth*1.003||1)});z();addEventListener('resize',z);new ResizeObserver(z).observe($('.rig'));
const mark=k=>{i=k;B.forEach((b,j)=>j===k?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'));say.textContent=B[k].dataset.say};
const go=k=>{mark(k);F.forEach(f=>f.contentWindow&&f.contentWindow.postMessage({go:B[k].dataset.go},'*'))};
const play=v=>{on=v;clearInterval(tm);tb.textContent=v?'Pause the tour':'Play the tour';if(v)tm=setInterval(()=>vis&&!document.hidden&&go((i+1)%B.length),3800)};
B.forEach((b,k)=>b.onclick=()=>{play(false);go(k)});tb.onclick=()=>{play(!on);if(on)go((i+1)%B.length)};
en.onclick=()=>{play(false);en.hidden=true;F[0].inert=false;F[0].removeAttribute('tabindex');F[0].focus();mine=true};
addEventListener('message',e=>{if(!e.data||!e.data.ruth||!mine||e.source!==F[0].contentWindow)return;const k=B.findIndex(b=>b.dataset.go===e.data.ruth);if(k>=0&&k!==i)mark(k)});
new IntersectionObserver(e=>{vis=e[0].isIntersecting},{threshold:.35}).observe($('.rig'));mark(0);play(!calm)}
/* the street wakes up, one yard at a time */
{const bl=$('.block'),Y=$$('.yard'),st=$('#yst'),N=Y.length;
const up=()=>{const n=Y.filter(y=>y.getAttribute('aria-pressed')==='true').length;bl.style.setProperty('--n',(n/N).toFixed(3));st.textContent=n===0?`0 of ${N} yards. It is early.`:n===N?`${N} of ${N} yards. Good morning, Raleigh.`:`${n} of ${N} yards`};
const set=(y,v)=>{y.setAttribute('aria-pressed',v);$('#'+y.dataset.y).classList.toggle('on',v)};
Y.forEach(y=>y.onclick=()=>{set(y,y.getAttribute('aria-pressed')!=='true');up()});
let q=[];const stop=()=>{q.forEach(clearTimeout);q=[]};
$('#yall').onclick=()=>{stop();Y.filter(y=>y.getAttribute('aria-pressed')!=='true').forEach((y,i)=>q.push(setTimeout(()=>{set(y,true);up()},calm?0:i*300)))};
$('#ynone').onclick=()=>{stop();Y.forEach(y=>set(y,false));up()};up();
const w=$('.walkway');w.scrollLeft=(w.scrollWidth-w.clientWidth)*.46}
/* 62,498 dots. Each one is a vote. */
{const cv=$('#crowd'),cx=cv.getContext('2d'),num=$('#tally'),N=62498,fmt=n=>n.toLocaleString('en-US');
const D=$('#vote').dataset.glyphs.split('|').map(s=>s.split('~')),adv=D.map(d=>+d[0]);let X,Y,K,done=0,S=2,W,H,dpr;
const rnd=(s=>()=>(s=Math.imul(s^s>>>15,1|s)+0x6D2B79F5|0,((s^s>>>14)>>>0)/4294967296))(9241);
const build=()=>{dpr=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;
 const m=document.createElement('canvas');m.width=W;m.height=H;const g=m.getContext('2d',{willReadFrequently:true});const w=adv.reduce((a,b)=>a+b,0),k=Math.min(W*.86/w,H*.62/18.5625);g.translate((W-w*k)/2,H/2+18.5625*k/2);g.scale(k,k);let a=0;D.forEach((d,i)=>{g.save();g.translate(a,0);g.fill(new Path2D(d[1]));g.restore();a+=adv[i]});
 const px=g.getImageData(0,0,W,H).data;S=Math.sqrt(W*H/N);const cols=Math.ceil(W/S),rows=Math.ceil(N/cols),sx=W/cols,sy=H/rows,T=cols*rows,id=new Uint32Array(T);for(let i=0;i<T;i++)id[i]=i;
 for(let i=T-1;i>0;i--){const j=rnd()*(i+1)|0,t=id[i];id[i]=id[j];id[j]=t}
 X=new Float32Array(N);Y=new Float32Array(N);K=new Uint8Array(N);const J=.3;
 for(let i=0;i<N;i++){const c=id[i]%cols,r=id[i]/cols|0,x=(c+.5+(rnd()-.5)*J)*sx,y=(r+.5+(rnd()-.5)*J)*sy;X[i]=x;Y[i]=y;const on=px[((Math.min(H-1,y)|0)*W+(Math.min(W-1,x)|0))*4+3]>127;K[i]=on?2:x<W/2?0:1}
 cx.fillStyle='#071a17';cx.fillRect(0,0,cv.width,cv.height)};
const C=['#2f86b3','#c4343a','#ffffff'];
const add=to=>{for(let c=0;c<3;c++){const r=Math.max(1,Math.round(S*dpr*(c===2?.74:.6))),h=r/2;cx.fillStyle=C[c];for(let i=done;i<to;i++)if(K[i]===c)cx.fillRect(Math.round(X[i]*dpr-h),Math.round(Y[i]*dpr-h),r,r)}done=to};
build();let ran=0;const all=()=>{add(N);num.textContent=fmt(N)};
if(calm)all();else{num.textContent='0';new IntersectionObserver((e,o)=>{if(e.some(x=>x.isIntersecting)&&!ran){ran=1;o.disconnect();const t0=performance.now(),T=3600;const st=n=>{const q=clamp((n-t0)/T),to=Math.round(N*io(q));if(to>done)add(to);num.textContent=fmt(to);if(q<1)requestAnimationFrame(st);else all()};requestAnimationFrame(st)}},{threshold:.25}).observe(num)}
let lw=innerWidth;addEventListener('resize',()=>{if(innerWidth===lw)return;lw=innerWidth;done=0;build();if(ran||calm)all()});window.allDots=()=>{ran=1;done=0;build();all()}}
/* your name on a sign */
{const f=$('#make'),lum=h=>{const v=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255).map(c=>c<=.03928?c/12.92:((c+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};
const fit=(el,t,w,h)=>{el.textContent=t;el.setAttribute('font-size',100);const b=el.getComputedTextLength()||1,s=Math.min(100*w/b,h/.72);el.setAttribute('font-size',s.toFixed(1));return s*.72};
const draw=()=>{const a=f.first.value.trim(),l=f.last.value.trim(),o=f.office.value.trim(),p=f.place.value.trim(),big=f.big.value,[bg,fg,ac]=f.color.value.split(',');
 const B=((big==='first'?a:big==='last'?l:`${a} ${l}`)||'Your name').toUpperCase(),sm=big==='both'||!a||!l?'':big==='first'?l:a;
 $$('.s-bg').forEach(e=>e.setAttribute('fill',bg));$$('.s-fg').forEach(e=>e.setAttribute('fill',fg));$$('.s-ac').forEach(e=>e.setAttribute('fill',ac));$('#pr').setAttribute('stroke',ac);
 const top=$('#s-small'),b=$('#s-big'),low=$('#s-low');let y=sm?250:222;const h=fit(b,B,520,sm?132:150);b.setAttribute('y',(sm?262:236)+h/2-40);
 if(sm){const hs=fit(top,sm.toUpperCase(),big==='first'?360:300,38);if(big==='first'){b.setAttribute('y',100+h);top.setAttribute('y',100+h+20+hs)}else top.setAttribute('y',(262+h/2-40)-h-22)}else top.textContent='';
 if(big==='both'&&a&&l){const one=`${a} ${l}`.toUpperCase();if(one.length>11){fit(b,l.toUpperCase(),540,88);fit(top,a.toUpperCase(),540,88);const z=Math.min(+b.getAttribute('font-size'),+top.getAttribute('font-size')),c=z*.72;b.textContent=l.toUpperCase();[b,top].forEach(e=>e.setAttribute('font-size',z));const g=c*.36,t0=193-(2*c+g)/2;top.setAttribute('y',t0+c);b.setAttribute('y',t0+2*c+g)}}
 const lt=[o,p].filter(Boolean).join(', ');fit(low,lt||'For our town',500,26);
 const ini=((a[0]||'')+(l[0]||'')).toUpperCase()||'YN';fit($('#p-in'),ini,118,78);
 const x=lum(bg),z=lum(fg),r=(Math.max(x,z)+.05)/(Math.min(x,z)+.05);$('#s-read').textContent=`Contrast: ${r.toFixed(1)} to 1. ${r>=7?'Easy to read, even at dusk.':'Easy to read at sign size.'}`;
 $('#s-alt').textContent=`Preview: a yard sign that says ${sm&&big==='last'?sm+' ':''}${B}${sm&&big==='first'?', '+sm:''}, ${lt}.`;
 $('#send').href='mailto:'+f.dataset.m+'?subject='+encodeURIComponent(`A sign for ${a} ${l}`.trim())+'&body='+encodeURIComponent(`Hello Townsfolk,\n\nI tried my name on your page.\n\nName: ${a} ${l}\nRunning for: ${o}\nWhere: ${p}\nBig on the sign: ${B}\nColors: ${$('input[name=color]:checked',f).dataset.n}\n\nHere is what I need:\n`)};
f.addEventListener('input',draw);f.addEventListener('submit',e=>e.preventDefault());draw();document.fonts&&document.fonts.ready.then(draw)}
