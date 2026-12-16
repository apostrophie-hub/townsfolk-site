const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
__FIT__
/* the sweep: the bus, the march, the handshake on one long wall. If a panel needs more height than the screen has, the panels stack instead */
{const R=document.documentElement,w=$('.sw'),t=$('.trk');let x=0,g=0,on=false;const E=p=>p<.5?2*p*p:1-2*(1-p)*(1-p),off=()=>R.classList.contains('calm');
const mode=()=>{R.classList.toggle('calm',calm);if(calm)return;const H=$('.stk').clientHeight;{const t1=$('.p1 .t'),c=$('.p1 .c'),lim=H-$('.p1 .stg').offsetHeight*.87-(c.offsetHeight-t1.offsetHeight)-2,now=t1.offsetHeight;if(now>lim&&lim>H*.12)t1.style.fontSize=(parseFloat(t1.style.fontSize)*lim/now).toFixed(1)+'px'}if(innerHeight<460||$$('.pn',w).some(p=>{const k=[...p.children].reduce((a,c)=>{const s=getComputedStyle(c),s0=c.classList.contains('bx')?$('.stg',c).offsetHeight*.87:c.classList.contains('m')?120:c.offsetHeight;return a+s0+parseFloat(s.marginTop)+parseFloat(s.marginBottom)},0);return k>H+3}))R.classList.add('calm')};
const read=()=>{const r=w.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));g=p<.5?E(p*2)/2:.5+E(p*2-1)/2};
const tick=()=>{if(off()){on=false;return}x+=(g-x)*.12;if(Math.abs(g-x)<.0003)x=g;t.style.transform=`translate3d(${(-200*x).toFixed(3)}vw,0,0)`;if(x!==g)requestAnimationFrame(tick);else on=false};const go=()=>{if(off())return;read();if(!on){on=true;requestAnimationFrame(tick)}};
const all=()=>{fitAll();mode();if(off())fitAll();go()};addEventListener('scroll',go,{passive:true});let q=0;addEventListener('resize',()=>{clearTimeout(q);q=setTimeout(all,80)});document.fonts.load('100px Anton').then(all);addEventListener('load',all);all();
/* keyboard focus inside a panel that is off screen brings the panel into view */
w.addEventListener('focusin',e=>{if(off())return;const i=[...t.children].indexOf(e.target.closest('.pn'));if(i<0)return;t.parentNode.scrollLeft=0;const y=w.offsetTop+(w.offsetHeight-innerHeight)*i/2;if(Math.abs(scrollY-y)>innerHeight*.45)scrollTo({top:y,behavior:'instant'})})}
/* the website, live in a browser and a phone */
{const F=$$('#site iframe'),B=$$('.chap [data-go]'),say=$('#why1'),tb=$('.tour'),en=$('.enter');let i=0,tm=null,vis=false,on=false,mine=false;
const z=()=>$$('#site .view').forEach(v=>{const f=$('iframe',v);f.style.setProperty('--z',v.clientWidth/f.offsetWidth*1.003||1)});z();new ResizeObserver(z).observe($('.rig'));
const mark=k=>{i=k;B.forEach((b,j)=>j===k?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'));say.textContent=B[k].dataset.say};
const go=k=>{mark(k);F.forEach(f=>f.contentWindow&&f.contentWindow.postMessage({go:B[k].dataset.go},'*'))};
const play=v=>{on=v;clearInterval(tm);tb.textContent=v?'Pause the tour':'Play the tour';if(v)tm=setInterval(()=>vis&&!document.hidden&&go((i+1)%B.length),5200)};
B.forEach((b,k)=>b.onclick=()=>{play(false);go(k)});tb.onclick=()=>{play(!on);if(on)go((i+1)%B.length)};
en.onclick=()=>{play(false);en.hidden=true;F[0].inert=false;F[0].removeAttribute('tabindex');F[0].focus();mine=true};
addEventListener('message',e=>{if(!e.data||!e.data.pp||!mine||e.source!==F[0].contentWindow)return;const k=B.findIndex(b=>b.dataset.go===e.data.pp);if(k>=0&&k!==i)mark(k)});
new IntersectionObserver(e=>{vis=e[0].isIntersecting},{threshold:.35}).observe($('.rig'));mark(0);play(!calm)}
__BUS__
