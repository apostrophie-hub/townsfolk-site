const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* the film: small file on phones, plays when most of it is in view, and a button is always there */
{const w=$('.film'),v=$('video',w),b=$('button',w),c=navigator.connection,small=matchMedia('(max-width:900px)').matches||(c&&c.saveData);let want=false,mine=false,armed=false;
const arm=()=>{if(armed)return;armed=true;v.preload='auto';v.src=small?v.dataset.s:v.dataset.l;v.load()};
const go=()=>{want=true;arm();if(v.readyState>=3)v.play().catch(()=>{})};
v.addEventListener('canplaythrough',()=>{if(want&&v.paused)v.play().catch(()=>{})});
v.onplay=v.onpause=()=>b.textContent=v.paused?'Play the film':'Pause the film';b.hidden=false;
b.onclick=()=>{mine=true;if(v.paused)go();else{want=false;v.pause()}};
if(!calm&&!(c&&c.saveData)){new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){arm();o.disconnect()}},{rootMargin:'900px 0px'}).observe(v);
new IntersectionObserver(e=>{if(mine&&!e[0].isIntersecting&&!v.paused){want=false;v.pause();return}if(mine)return;if(e[0].isIntersecting)go();else{want=false;v.pause()}},{threshold:.5}).observe(v)}}
