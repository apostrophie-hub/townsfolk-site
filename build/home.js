{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
/* buildings as tabs */
const tabs=$('#tabs'),T=$$('#tabs button'),D=T.map(t=>document.getElementById(t.id.slice(2)));
tabs.hidden=false;tabs.setAttribute('role','tablist');tabs.setAttribute('aria-label','Kinds of organizations');
D.forEach((d,i)=>{d.setAttribute('role','tabpanel');d.setAttribute('aria-labelledby',T[i].id);d.tabIndex=0});
const pick=(i,f)=>{T.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1;D[j].hidden=j!==i});if(f)T[i].focus()};
T.forEach((t,i)=>t.onclick=()=>pick(i));
tabs.onkeydown=e=>{const i=T.indexOf(document.activeElement),k={ArrowRight:i+1,ArrowLeft:i-1,Home:0,End:T.length-1}[e.key];if(k===undefined||i<0)return;e.preventDefault();pick((k+T.length)%T.length,1)};
const go=()=>{const i=D.findIndex(d=>d.id===location.hash.slice(1));if(i>-1){pick(i);tabs.scrollIntoView({block:'start'});return 1}};
$$('.sign').forEach(a=>a.onclick=e=>{e.preventDefault();const i=D.findIndex(d=>'#'+d.id===a.getAttribute('href'));pick(i,1);tabs.scrollIntoView({block:'start'})});
pick(0);go();addEventListener('hashchange',go);
/* morning and evening */
{const b=$('#timeb'),R=document.documentElement,s=b.querySelector('span'),set=(e,keep)=>{if(e)R.dataset.time='evening';else delete R.dataset.time;s.textContent=e?'See the town at morning':'See the town at evening';if(keep)try{localStorage.setItem('tf-time',e?'evening':'day')}catch(_){}};b.hidden=false;set(R.dataset.time==='evening');b.onclick=()=>set(R.dataset.time!=='evening',1)}
/* hear the page */
if('speechSynthesis' in window)$$('[data-say]').forEach(b=>{b.hidden=false;b.onclick=()=>{const on=b.dataset.on;speechSynthesis.cancel();$$('[data-say]').forEach(x=>{x.textContent='Hear it';delete x.dataset.on});if(on)return;b.dataset.on=1;b.textContent='Stop';const L=[...document.getElementById(b.dataset.say).children];L.forEach((l,i)=>{const u=new SpeechSynthesisUtterance(l.textContent);u.lang='en-US';u.rate=1.05;if(i===L.length-1)u.onend=()=>{if(b.dataset.on){delete b.dataset.on;b.textContent='Hear it'}};speechSynthesis.speak(u)})}});
/* staff alert */
const h=$('#a-h'),a=$('#a-b'),N={Closure:'Road or closure',Weather:'Weather',Meeting:'Meeting change'};
const draw=()=>{const k=$('#post input:checked').value,v=h.value.trim();$('#al').dataset.k=k;$('#al-k').textContent=N[k];$('#al-h').textContent=v||'Your headline';$('#al-b').textContent=a.value.trim();
const t=!v?'Add a headline, so people know what happened.':v.length>52?'This is long for a phone. Try to say it in fewer words.':v===v.toUpperCase()&&/[A-Z]{4}/.test(v)?'All capitals are hard to read. Use normal letters.':'Good. It is short and says what happened.';if($('#a-t').textContent!==t)$('#a-t').textContent=t};
$('#post').oninput=draw;
/* message */
const copy=(b,t,f='Select the text and copy it')=>{const o=b.textContent,d=m=>{b.textContent=m;setTimeout(()=>b.textContent=o,2200)};(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>d('Copied'),()=>d(f))};
const M='lauren@apostrophie.org';$('#cp').onclick=e=>copy(e.target,M,'Use the Email us link');
const F=$('#brief');
const bad=(el,m)=>{let p=el.parentNode.querySelector('.err');if(!m){p&&p.remove();el.removeAttribute('aria-invalid');el.removeAttribute('aria-describedby');return}if(!p){p=document.createElement('p');p.className='err';p.id=el.id+'-e';el.after(p)}p.textContent=m;el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',p.id)};
F.onsubmit=e=>{e.preventDefault();const need=[['#f-n','Add your name, so we know who to write to.'],['#f-o','Add your organization.'],['#f-m','Tell us a little about what you need.']];let first;need.forEach(([s,m])=>{const el=$(s),x=!el.value.trim();bad(el,x?m:'');if(x&&!first)first=el});if(first){first.focus();return}
const g=n=>F.elements[n].value.trim(),t=`Hello Townsfolk,\n\n${g('msg')}\n\nWhere we are: ${g('stage')}${g('link')?`\nLink: ${g('link')}`:''}${g('due')?`\nDue date: ${g('due')}`:''}\n\n${g('name')}\n${g('org')}`;
$('#f-out').value=t;$('#out').hidden=false;const l=document.createElement('a');l.href=`mailto:${M}?subject=${encodeURIComponent('Website question from '+g('org'))}&body=${encodeURIComponent(t)}`;l.click();$('#out').scrollIntoView({block:'nearest'})};
F.addEventListener('input',e=>{if(e.target.getAttribute('aria-invalid')&&e.target.value.trim())bad(e.target,'')});
$('#cp2').onclick=e=>copy(e.target,$('#f-out').value);
}

/* project films: each rests on the finished design and plays once when it comes into view */
document.querySelectorAll('.film').forEach(w=>{const v=w.querySelector('video'),b=w.querySelector('button');b.hidden=false;const s=()=>b.textContent=!v.paused?'Pause':v.ended?'Play it again':'Play the film';w.classList.add('js');v.onplay=v.onpause=s;v.onplaying=()=>w.classList.add('on');v.onended=()=>{w.classList.remove('on');s()};b.onclick=()=>{if(v.paused){if(v.ended)v.currentTime=0;v.play()}else v.pause()};
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();const c=navigator.connection;if(!(c&&c.saveData))setTimeout(()=>v.play().catch(()=>{}),900)}},{threshold:.6}).observe(v)});

/* our own companies: the picture comes alive under the mouse. With no mouse, it plays when it is in view. The button always works. */
{const C=[...document.querySelectorAll('.card')],nc=navigator.connection,save=nc&&nc.saveData,calm=matchMedia('(prefers-reduced-motion:reduce)').matches,mouse=matchMedia('(hover:hover) and (pointer:fine)').matches,stops=[];
C.forEach(c=>{const w=c.querySelector('.w'),v=w.querySelector('video'),b=w.querySelector('button'),s=b.querySelector('span'),p=b.querySelector('path');let want=false,mine=false,armed=false;b.hidden=false;
const arm=()=>{if(armed)return;armed=true;v.preload='auto';v.src=v.dataset.src;v.load()};
const face=()=>{const on=!v.paused;p.setAttribute('d',on?'M6 4h4v16H6zM14 4h4v16h-4z':'M7 4l13 8-13 8z');s.textContent=(on?'Pause the ':'Play the ')+b.dataset.n+' film'};
const play=()=>{stops.forEach(x=>x!==stop&&x());want=true;arm();if(v.readyState>=3)v.play().catch(()=>{})},stop=()=>{want=false;v.pause();w.classList.remove('on');clearTimeout(c._t);c._t=setTimeout(()=>{if(v.paused&&armed)v.currentTime=0},460)};stops.push(stop);
v.addEventListener('canplay',()=>{if(want&&v.paused)v.play().catch(()=>{})});v.onplaying=()=>{if(want)w.classList.add('on')};v.addEventListener('play',face);v.addEventListener('pause',face);
b.onclick=()=>{mine=true;v.paused?play():(want=false,v.pause())};
if(!save)new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){arm();o.disconnect()}},{rootMargin:'500px 0px'}).observe(c);
if(mouse){if(!calm)c.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')play()});c.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){mine=false;stop()}})}
else if(!calm&&!save)new IntersectionObserver(e=>{const y=e[0].intersectionRatio>=.7;if(!e[0].isIntersecting||e[0].intersectionRatio<.35){if(want)stop();mine=false}else if(y&&!mine)play()},{threshold:[0,.35,.7]}).observe(w)})}
