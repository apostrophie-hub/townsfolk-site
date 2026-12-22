/* the order window, live in a browser and a phone */
{const F=$$('.rig iframe'),en=$('.enter'),z=()=>$$('.rig .view').forEach(v=>{const f=$('iframe',v);if(v.clientWidth)f.style.setProperty('--z',v.clientWidth/f.offsetWidth*1.003)});z();new ResizeObserver(z).observe($('.rig'));
en.onclick=()=>{en.hidden=true;F[0].inert=false;F[0].removeAttribute('tabindex');F[0].focus()};
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();F.forEach(f=>f.src=f.dataset.src);z()}},{rootMargin:'600px 0px'}).observe($('.rig'))}
