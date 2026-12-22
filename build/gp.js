/* evening: lights come on, then the visitor chooses */
{const R=ROOMS_JSON,hs=$('.hs'),rl=$('.rl'),rc=$('.rc'),L={};let tm=0,mine=false;
Object.entries(R.pos).forEach(([k,p])=>{const d=document.createElement('span');d.className='ro';d.style.cssText=`left:${p[0]}%;top:${p[1]}%;width:${p[2]}%;height:${p[3]}%`;d.innerHTML=`<img src="img/rooms/room-${k}.webp" alt="">`;hs.append(d);L[k]=d});
const B=$$('button',rl),lit=i=>{L[R.rooms[i][0]].classList.add('on');B[i].classList.add('lit');if(B.every(b=>b.classList.contains('lit'))){L.upperl.classList.add('on');L.fan.classList.add('on')}};
const show=i=>{lit(i);B.forEach((b,j)=>b.setAttribute('aria-pressed',j===i));const r=R.rooms[i];Object.values(L).forEach(d=>d.classList.remove('now'));L[r[0]].classList.add('now');rc.innerHTML=`<p class="w">${r[1]}</p><p class="q">${r[2]}</p><p>${r[3]}</p>`};
R.rooms.forEach((r,i)=>{const h=R.hit[r[0]],b=document.createElement('button');b.type='button';b.tabIndex=-1;b.setAttribute('aria-hidden','true');b.style.cssText=`left:${h[0]}%;top:${h[1]}%;width:${h[2]}%;height:${h[3]}%`;b.onclick=()=>{mine=true;show(i)};hs.append(b)});
B.forEach((b,i)=>b.onclick=()=>{mine=true;show(i)});
if(calm)R.rooms.forEach((_,i)=>lit(i));else{let i=0;const nx=()=>{lit(i++);if(i<R.rooms.length)tm=setTimeout(nx,620)};setTimeout(nx,900)}}
/* open the book: the real opening of the website, on a ribbon */
{const f=$('#pop'),r=$('#rib'),o=$('#ribo'),S=950,E=5600;let drag=false;
const word=t=>t<1000?'The book is closed':t<2100?'It falls open':t<2900?'The house stands up':t<4100?'The garden grows in':t<5500?'Almost there':'Welcome home';
const show=t=>{r.value=t;r.style.setProperty('--f',((t-S)/(E-S)*100)+'%');const w=word(t);if(o.textContent!==w)o.textContent=w;r.setAttribute('aria-valuetext',w)};
const gp=()=>{try{return f.contentWindow.gp}catch(e){return null}};
addEventListener('message',e=>{if(e.source===f.contentWindow&&e.data&&e.data.gp&&!drag)show(Math.max(S,e.data.t))});
r.oninput=()=>{drag=true;const g=gp();if(g)g.seek(+r.value);show(+r.value)};r.onchange=()=>drag=false;
const play=()=>{const g=gp();if(g){drag=false;g.seek(S);setTimeout(()=>g.play(S),250)}};$('#again').onclick=play;show(S);
new IntersectionObserver((e,io)=>{if(!e[0].isIntersecting)return;io.disconnect();f.src=f.dataset.src;f.onload=()=>{const g=gp();if(!g)return;if(calm){g.seek(E);show(E)}else{g.seek(S);rdy=true;first()}}},{rootMargin:'700px 0px'}).observe(f);
let rdy=false,seen=false,done=false;const first=()=>{if(rdy&&seen&&!done){done=true;setTimeout(play,350)}};
if(!calm)new IntersectionObserver(e=>{seen=e[0].intersectionRatio>=.45;first()},{threshold:.45}).observe(f)}
/* a puzzle with the names of the people you love */
{const N=12,D=[[0,1],[1,0],[1,1],[-1,1]],F=$('#names'),T=$('#ptt'),g=$('#grid'),wl=$('#wl'),st=$('#pzs'),AB='AAEEGJLLMNNOOPRRTTVWYY',LB={};let P=null,found=new Set(),start=null,sel=null,cur=[0,0],k0=null;
const names=()=>{const s=new Set();F.value.split(/[\n,]+/).forEach(n=>{const w=n.normalize('NFD').replace(/[^A-Za-z]/g,'').toUpperCase().slice(0,N);if(w.length>1&&s.size<10&&!s.has(w)){s.add(w);LB[w]=n.trim()}});return[...s]};
const make=W=>{for(let k=0;k<300;k++){const G=Array.from({length:N},()=>Array(N).fill('')),pl={};let ok=true;for(const w of [...W].sort((a,b)=>b.length-a.length)){let done=false;for(let a=0;a<500&&!done;a++){const d=D[Math.random()*4|0],r=Math.random()*N|0,c=Math.random()*N|0,er=r+d[0]*(w.length-1),ec=c+d[1]*(w.length-1);if(er<0||er>=N||ec<0||ec>=N)continue;let fit=true;for(let i=0;i<w.length;i++){const x=G[r+d[0]*i][c+d[1]*i];if(x&&x!==w[i]){fit=false;break}}if(!fit)continue;for(let i=0;i<w.length;i++)G[r+d[0]*i][c+d[1]*i]=w[i];pl[w]=[r,c,er,ec];done=true}if(!done){ok=false;break}}if(ok){for(let r=0;r<N;r++)for(let c=0;c<N;c++)G[r][c]=G[r][c]||AB[Math.random()*AB.length|0];return{G,pl,W}}}return null};
const at=(r,c)=>g.children[r*N+c],cw=()=>g.clientWidth/N;
const ring=(e,a,b)=>{const z=cw(),x1=(a[1]+.5)*z,y1=(a[0]+.5)*z,dx=(b[1]-a[1])*z,dy=(b[0]-a[0])*z,h=z*.79;e.style.left=(x1-h/2)+'px';e.style.top=y1+'px';e.style.width=(Math.hypot(dx,dy)+h)+'px';e.style.transformOrigin=`${h/2}px 50%`;e.style.transform=`rotate(${Math.atan2(dy,dx)}rad)`;e._k=[a,b]};
const snap=(a,b)=>{const dr=b[0]-a[0],dc=b[1]-a[1];let L=Math.max(Math.abs(dr),Math.abs(dc));if(!L)return b;const q=Math.round(Math.atan2(dr,dc)/(Math.PI/4))*Math.PI/4,ur=Math.round(Math.sin(q)),uc=Math.round(Math.cos(q));for(;L>0;L--){const r=a[0]+ur*L,c=a[1]+uc*L;if(r>=0&&r<N&&c>=0&&c<N)return[r,c]}return a};
const check=(a,b)=>{const ur=Math.sign(b[0]-a[0]),uc=Math.sign(b[1]-a[1]),L=Math.max(Math.abs(b[0]-a[0]),Math.abs(b[1]-a[1]));let s='';for(let i=0;i<=L;i++)s+=P.G[a[0]+ur*i][a[1]+uc*i];const v=[...s].reverse().join(''),w=P.W.find(x=>!found.has(x)&&(x===s||x===v));if(!w)return false;found.add(w);const e=document.createElement('i');e.className='got';ring(e,a,b);g.append(e);$(`[data-w="${w}"]`,wl).classList.add('got');st.textContent=found.size===P.W.length?'You found everybody. Now print one for the table.':`You found ${LB[w]}. ${P.W.length-found.size} to go.`;return true};
const draw=()=>{const W=names();if(!W.length){st.textContent='Type at least one name.';return}P=make(W);if(!P){st.textContent='Those names are too long to fit together. Try fewer.';return}found=new Set();start=k0=null;cur=[0,0];
$('#pzh').textContent=T.value.trim()||'The people at our table';g.innerHTML=P.G.map((row,r)=>row.map((ch,c)=>`<span role="button" tabindex="${r||c?-1:0}" data-p="${r},${c}" aria-label="${ch}, row ${r+1}, column ${c+1}">${ch}</span>`).join('')).join('');wl.replaceChildren(...W.map(w=>{const l=document.createElement('li');l.dataset.w=w;l.textContent=LB[w];return l}));st.textContent=`${W.length} ${W.length>1?'names are':'name is'} hiding in there. Drag across a name to find it.`};
const pt=e=>{const r=g.getBoundingClientRect(),z=cw(),q=v=>Math.max(0,Math.min(N-1,v));return[q((e.clientY-r.top)/z|0),q((e.clientX-r.left)/z|0)]};
const mark=p=>{$$('.a',g).forEach(x=>x.classList.remove('a'));if(p)at(...p).classList.add('a')};
g.onpointerdown=e=>{if(!P)return;e.preventDefault();g.setPointerCapture(e.pointerId);start=pt(e);sel=document.createElement('i');ring(sel,start,start);g.append(sel)};
g.onpointermove=e=>{if(sel)ring(sel,start,snap(start,pt(e)))};
g.onpointercancel=()=>{if(sel){sel.remove();sel=null}};
g.onpointerup=e=>{if(!sel)return;const b=snap(start,pt(e));sel.remove();sel=null;if(b[0]===start[0]&&b[1]===start[1]){if(k0){check(k0,snap(k0,b));k0=null;mark()}else{k0=b;mark(b)}}else{k0=null;mark();check(start,b)}};
g.onkeydown=e=>{const m={ArrowUp:[-1,0],ArrowDown:[1,0],ArrowLeft:[0,-1],ArrowRight:[0,1]}[e.key];if(m){e.preventDefault();const n=[Math.max(0,Math.min(N-1,cur[0]+m[0])),Math.max(0,Math.min(N-1,cur[1]+m[1]))];at(...cur).tabIndex=-1;cur=n;at(...n).tabIndex=0;at(...n).focus()}else if(e.key==='Enter'||e.key===' '){e.preventDefault();if(k0){const ok=check(k0,snap(k0,cur));k0=null;mark();if(!ok)st.textContent='Not that one. Pick a first letter again.'}else{k0=[...cur];mark(cur);st.textContent=`First letter ${P.G[cur[0]][cur[1]]}. Go to the last letter and press Enter.`}}};
g.addEventListener('focusin',e=>{const p=e.target.dataset&&e.target.dataset.p;if(p)cur=p.split(',').map(Number)});
$('#mk').onsubmit=e=>{e.preventDefault();draw()};
$('#one').onclick=()=>{if(!P)return;const l=P.W.filter(w=>!found.has(w));if(!l.length)return;const w=l[0],p=P.pl[w],s=at(p[0],p[1]);s.classList.add('hint');st.textContent=`${LB[w]} starts at row ${p[0]+1}, column ${p[1]+1}.`;setTimeout(()=>s.classList.remove('hint'),2600)};
$('#prt').onclick=()=>{document.body.classList.add('pp');print()};addEventListener('afterprint',()=>document.body.classList.remove('pp'));
new ResizeObserver(()=>$$('i',g).forEach(i=>i._k&&ring(i,...i._k))).observe(g);draw()}
