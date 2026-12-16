{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),seg=(p,a,b)=>clamp((p-a)/(b-a)),sm=t=>t*t*t*(t*(6*t-15)+10),mix=(a,b,t)=>a+(b-a)*t;
/* some phones enlarge text only. The printed pages are pictures of print, so this measures that setting and takes it back out of them */
const tz=()=>{const e=document.createElement('span');e.textContent='HHHHHHHHHHHH';e.style.cssText='position:absolute;left:0;top:0;visibility:hidden;white-space:nowrap;font:100px/1 Arial,Helvetica,sans-serif';document.body.append(e);const w=e.getBoundingClientRect().width;e.style.fontSize='100px';const c=document.createElement('canvas').getContext('2d');c.font='100px Arial,Helvetica,sans-serif';const r=w/c.measureText(e.textContent).width;e.remove();document.documentElement.style.setProperty('--tz',r>1.02&&r<4?r.toFixed(3):1)};
tz();addEventListener('resize',tz);addEventListener('pageshow',tz);
/* the book in the light follows the pointer, slowly */
{const b=$('#bk3'),o=$('.open');if(!calm&&matchMedia('(hover:hover) and (min-width:861px)').matches){let tx=6,ty=-27,x=6,y=-27,r=0;const go=()=>{x+=(tx-x)*.05;y+=(ty-y)*.05;b.style.setProperty('--bx',x.toFixed(2)+'deg');b.style.setProperty('--by',y.toFixed(2)+'deg');r=Math.abs(tx-x)+Math.abs(ty-y)>.02?requestAnimationFrame(go):0};
o.addEventListener('pointermove',e=>{const q=o.getBoundingClientRect();ty=-27+(e.clientX-q.left)/q.width*16-8;tx=6-((e.clientY-q.top)/q.height-.5)*7;if(!r)r=requestAnimationFrame(go)})}}
/* the turn: one function draws any moment between the 2017 cover and the 2018 cover */
{const box=$('.tn'),pin=$('.tn .pin'),S=$('#turnsvg'),band=$('#tband'),clip=$('#tcr'),ph=$('.ph',S),q=n=>$('.'+n,S),B=$$('.beats li');
const O=[['o-quote',.2,.33],['o-dates',.22,.35],['o-seal',.24,.37],['o-names',.26,.39],['o-map',.28,.43],['o-top',.36,.47]].map(([n,a,b])=>[q(n),a,b]);
const L=$$('.lt',q('nm')),LX=L.map(l=>{const b=l.getBBox();return b.x+b.width/2}),C=(LX[0]+LX[4])/2;
const N=[['st',.75,.85],['ln',.79,.88],['th',.84,.93],['dt',.88,.97]].map(([n,a,b])=>[q(n),a,b]),R=[['r1',850,500,.76,.88],['r2',850,627,.8,.93]].map(([n,x,y,a,b])=>[q(n),x,y,a,b]);
const draw=p=>{S.style.filter=p<.72?`grayscale(${sm(seg(p,.1,.24)).toFixed(3)})`:'none';band.style.visibility=p<.7?'visible':'hidden';
 O.forEach(([e,a,b])=>{const o=1-sm(seg(p,a,b));e.setAttribute('opacity',o.toFixed(3));e.style.visibility=o?'visible':'hidden'});
 const m=sm(seg(p,.4,.6)),y=mix(934,858,m),h=mix(526,1066,m);[band,clip].forEach(e=>{e.setAttribute('y',y.toFixed(1));e.setAttribute('height',h.toFixed(1))});
 const f=sm(seg(p,.48,.68)),z=mix(1.07,1,sm(seg(p,.46,.8)));ph.setAttribute('opacity',f.toFixed(3));ph.setAttribute('transform',`translate(${850*(1-z)} ${1391*(1-z)}) scale(${z})`);
 L.forEach((l,i)=>{const e=sm(seg(p,.64+Math.abs(i-2)*.014,.8+Math.abs(i-2)*.014));l.setAttribute('opacity',e.toFixed(3));l.setAttribute('transform',`translate(${((C-LX[i])*.16*(1-e)).toFixed(1)} 0)`)});
 N.forEach(([g,a,b])=>g.setAttribute('opacity',sm(seg(p,a,b)).toFixed(3)));R.forEach(([g,x,y2,a,b])=>{const e=sm(seg(p,a,b));g.setAttribute('transform',`translate(${x*(1-e)} 0) scale(${Math.max(.0001,e)} 1)`)})};
const beat=p=>{const n=p<.09?0:p<.39?1:p<.66?2:3;B.forEach((l,i)=>l.classList.toggle('on',i===n))};
let cur=0,want=0,raf=0,auto=false;const show=p=>{draw(p);beat(p)};
if(calm){draw(1)}else{show(0);
 const glide=()=>{const d=want-cur;if(auto||Math.abs(d)<.0005){if(!auto){cur=want;show(cur)}raf=0;return}cur+=d*.13;show(cur);raf=requestAnimationFrame(glide)};
 const tick=()=>{if(auto)return;const r=box.getBoundingClientRect();want=clamp(-r.top/(r.height-pin.offsetHeight)*1.06);if(r.bottom<0||r.top>innerHeight){cur=want;show(cur);return}if(!raf)raf=requestAnimationFrame(glide)};
 addEventListener('scroll',tick,{passive:true});addEventListener('resize',tick);tick();
 $('#turnplay').onclick=()=>{if(auto)return;const top=box.offsetTop,len=box.offsetHeight-pin.offsetHeight;scrollTo({top:top+2,behavior:'instant'});auto=true;const t0=performance.now();const st=n=>{if(!auto)return;const k=(n-t0)/9000;cur=clamp(k);show(cur);if(k<1)requestAnimationFrame(st);else{auto=false;cur=want=1;scrollTo({top:top+len*.97,behavior:'instant'})}};requestAnimationFrame(st)};
 ['wheel','touchmove','keydown'].forEach(e=>addEventListener(e,()=>{if(auto){auto=false;tick()}},{passive:true}))}
 window.drawTurn=draw}
/* the book */
{const f=$('#flip'),L=$$('.leaf',f),P=$$('.pg',f),s=$('#fs'),b=$('#fb'),n=$('#fn'),wide=matchMedia('(min-width:861px)');let k=0;
const name=['The cover','Pages 2 and 3','Pages 4 and 5','Pages 6 and 7','The back cover'];
const set=v=>{k=clamp(v,0,4);f.dataset.n=k;L.forEach((l,i)=>{l.classList.toggle('t',i<k);const z=i<k?i+1:8-i;if(l.style.zIndex!=z)setTimeout(()=>l.style.zIndex=(i<k?i+1:8-i),i===k-1||i===k?(calm?0:480):0)});P.forEach((p,i)=>{const on=k===0?i===0:k===4?i===7:i===2*k-1||i===2*k;p.setAttribute('aria-hidden',!on)});s.textContent=name[k];b.disabled=k===0;n.disabled=k===4;n.textContent=k===0?'Open the book':'Turn the page'};
let m=0;const near=()=>{const c=f.getBoundingClientRect(),x=c.left+c.width/2;let d=1e9;P.forEach((p,i)=>{const r=p.getBoundingClientRect(),e=Math.abs(r.left+r.width/2-x);if(e<d){d=e;m=i}});s.textContent=m===0?'The cover':m===7?'The back cover':`Page ${m+1} of 8`;b.disabled=m===0;n.disabled=m===7};
const mode=()=>{if(wide.matches){f.tabIndex=-1;f.removeAttribute('tabindex');set(k)}else{f.tabIndex=0;P.forEach(p=>p.removeAttribute('aria-hidden'));n.textContent='Next page';near()}};
const step=d=>{if(wide.matches)set(k+d);else P[clamp(m+d,0,7)].scrollIntoView({behavior:calm?'auto':'smooth',inline:'center',block:'nearest'})};
b.onclick=()=>step(-1);n.onclick=()=>step(1);L.forEach((l,i)=>{l.style.zIndex=8-i});f.addEventListener('scroll',()=>wide.matches||near(),{passive:true});
f.addEventListener('click',e=>{if(!wide.matches)return;const r=f.getBoundingClientRect();set(k+(e.clientX>r.left+r.width/2?1:-1))});wide.addEventListener('change',mode);mode()}
/* the website, live in a browser and a phone */
{const F=$$('#site iframe'),B=$$('.chap [data-go]'),say=$('#why1'),tb=$('.tour'),en=$('.enter');let i=0,tm=null,vis=false,on=false,mine=false;
const z=()=>$$('#site .view').forEach(v=>{const f=$('iframe',v);f.style.setProperty('--z',v.clientWidth/f.offsetWidth*1.003||1)});z();new ResizeObserver(z).observe($('.rig'));
const mark=k=>{i=k;B.forEach((b,j)=>j===k?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'));say.textContent=B[k].dataset.say};
const go=k=>{mark(k);F.forEach(f=>f.contentWindow&&f.contentWindow.postMessage({go:B[k].dataset.go},'*'))};
const play=v=>{on=v;clearInterval(tm);tb.textContent=v?'Pause the tour':'Play the tour';if(v)tm=setInterval(()=>vis&&!document.hidden&&go((i+1)%B.length),4200)};
B.forEach((b,k)=>b.onclick=()=>{play(false);go(k)});tb.onclick=()=>{play(!on);if(on)go((i+1)%B.length)};
en.onclick=()=>{play(false);en.hidden=true;F[0].inert=false;F[0].removeAttribute('tabindex');F[0].focus();mine=true};
addEventListener('message',e=>{if(!e.data||!e.data.nc||!mine||e.source!==F[0].contentWindow)return;const k=B.findIndex(b=>b.dataset.go===e.data.nc);if(k>=0&&k!==i)mark(k)});
new IntersectionObserver(e=>{vis=e[0].isIntersecting},{threshold:.35}).observe($('.rig'));mark(0);play(!calm)}
/* your cover */
{const f=$('#make'),fit=(id,t,w,cap,track)=>{const e=$('#'+id);e.textContent=t;e.setAttribute('font-size',cap/.7);e.setAttribute('letter-spacing',0);const n=Math.max(1,t.length-1);let L0=e.getComputedTextLength()||1,fs=cap/.7,sp=Math.min(track*fs,Math.max(0,(w-L0)/n));if(L0>w){fs*=w/L0;sp=0;e.setAttribute('font-size',fs.toFixed(1))}e.setAttribute('letter-spacing',sp.toFixed(2));e.setAttribute('dx',(sp/2).toFixed(1))};
let url='';const draw=()=>{const v=n=>f.elements[n].value.trim(),b=f.elements.page.value==='b';fit('y1',(v('big')||'Your name').toUpperCase(),1180,164,.3);fit('y2',v('who').toUpperCase(),1080,44,.16);fit('y3',v('event').toUpperCase(),1180,24,.14);fit('y4',v('theme').toUpperCase(),1330,46,.07);fit('y5',v('date'),1000,27,.05);
$('#yb').setAttribute('fill',b?'#0d0d0d':'#fff');const t=$('#yt');t.setAttribute('fill',b?'#fff':'#111');t.style.color=b?'#fff':'#111';
$('#y-alt').textContent=`Preview: a ${b?'black':'white'} cover that says ${v('big')}, ${v('who')}, ${v('event')}, ${v('theme')}, ${v('date')}, over a wide black and white picture${url?', your photograph':' of a crowd'}.`;
$('#send').href='mailto:'+f.dataset.m+'?subject='+encodeURIComponent('A cover for '+v('big')+', '+v('who'))+'&body='+encodeURIComponent(`Hello Townsfolk,\n\nI tried our name on your page.\n\nName: ${v('big')}\nWho or where: ${v('who')}\nEvent: ${v('event')}\nTheme: ${v('theme')}\nDate: ${v('date')}\nPage: ${b?'black':'white'}\n\nHere is what we need:\n`)};
f.elements.photo.onchange=e=>{const p=e.target.files[0];if(url)URL.revokeObjectURL(url);url=p?URL.createObjectURL(p):'';$('#yi').setAttribute('href',url);$('#yi').style.display=url?'':'none';$('#yd').style.display=url?'none':'';draw()};$('#yi').style.display='none';
f.addEventListener('input',draw);f.addEventListener('submit',e=>e.preventDefault());draw();document.fonts&&Promise.all([300,400,700].map(w=>document.fonts.load(`${w} 40px Montserrat`))).then(draw)}
}
