"""C'Real order window: a working concept website. Writes work/creal/site/index.html
Rules: a concept bar on every screen, noindex, sends nothing, takes no money, shows no price."""
exec(open('/home/claude/build/house.py').read())
MAP=[l.split('|') for l in '''A1|Honey Rings|#FFE18B|Honey glazed toasted oat rings|Benny
A2|Maple Crunch|#FFBE78|Maple oat clusters with toasted rice|Benny
A3|Vanilla Squares|#FFEAC2|Vanilla flecked woven wheat squares|Miles
A4|Cinnamon Squares|#F5B942|Cinnamon sugar on crisp wheat pillows|Miles
A5|Salted Caramel O’s|#E99B59|Caramel oat rings with a pinch of salt|Ruby
B1|Berry Flakes|#FFC3BE|Crisp corn flakes with mixed berries|Ruby
B2|Strawberry O’s|#FF91A0|Strawberry dusted oat rings|Ruby
B3|Peach Crisps|#FFAC82|Peach pieces with crisp rice flakes|Benny
B4|Marshmallow Bites|#F4C3DB|Toasted oats and tiny marshmallows|Miles
B5|Chocolate Clusters|#FA806D|Cocoa granola with dark chocolate curls|Ruby
C1|Cocoa Comets|#CDE1ED|Chocolate corn puffs with a cocoa finish|Miles
C2|Blueberry Puffs|#ABBBEF|Blueberry rice puffs with vanilla|Ruby
C3|Tropical Loops|#96E3DA|Pineapple, mango and passion fruit rings|Benny
C4|Mint Crunch|#80C5B7|Mint cocoa nuggets and chocolate chips|Miles
C5|Birthday Crunch|#D6B5E0|Vanilla cake crisps with rainbow sprinkles|Ruby
D1|Apple Crisps|#DFEBC1|Green apple pieces and toasted flakes|Benny
D2|Pistachio Crunch|#C1DE8D|Pistachio oat clusters with sea salt|Miles
D3|Citrus Pops|#E6ED73|Lemon and orange corn pops|Ruby
D4|Almond Flakes|#C4CC99|Toasted wheat flakes and sliced almonds|Benny
D5|Matcha Crisps|#75BD91|Matcha rice crisps with puffed barley|Miles'''.split('\n')]
css='''@font-face{font-family:"Playfair Display";src:url(../../../fonts/playfair.woff) format("woff");font-weight:400 900;font-display:swap}@font-face{font-family:"Playfair Display";src:url(../../../fonts/playfair-italic.woff) format("woff");font-weight:400 900;font-style:italic;font-display:swap}
@font-face{font-family:"Atkinson Hyperlegible Next";src:url(../../../fonts/atkinson-next.woff2) format("woff2");font-weight:200 800;font-display:swap}
:root{--g:#063b21;--p:#fffbef;--b:#ffe18b;--s:#cde1ed;--r:#ffc3be;--d:"Playfair Display",Georgia,serif}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:20px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--p);color:var(--g);font:400 1.0625rem/1.55 "Atkinson Hyperlegible Next",Verdana,sans-serif;overflow-x:clip}
img{display:block;max-width:100%}h1,h2,h3{font-family:var(--d);font-weight:800;line-height:1.05;letter-spacing:-.02em;margin:0;text-wrap:balance}h1 i,h2 i{font-weight:500}p{margin:0;max-width:60ch;text-wrap:pretty}a{color:inherit;text-underline-offset:.18em}
h1{font-size:clamp(2.5rem,5.4vw,4.6rem)}h2{font-size:clamp(2rem,4vw,3.3rem)}h3{font-size:1.5rem}
:focus-visible{outline:3px solid var(--g);outline-offset:3px;border-radius:4px}
.w{max-width:1240px;margin-inline:auto;padding-inline:max(4vw,18px)}
.bar{background:var(--g);color:var(--p);font-size:1rem;padding:10px 0}.bar .w{display:flex;flex-wrap:wrap;gap:4px 24px;justify-content:space-between}
html.embed .bar{display:none}
header.h .w{display:flex;flex-wrap:wrap;align-items:center;gap:10px 28px;padding-block:18px}header.h .lg{margin-right:auto}header.h img{height:58px;width:auto}
nav.n{display:flex;flex-wrap:wrap;gap:2px 6px}nav.n a{display:inline-flex;align-items:center;min-height:44px;padding:4px 12px;font-weight:700;text-decoration:none}nav.n a:hover{text-decoration:underline}
.date{border-block:2px solid var(--g);font-weight:600}.date .w{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 20px;padding-block:9px}
section{padding-block:clamp(44px,6vw,88px)}
.ord{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(26px,4vw,64px);align-items:start;margin-top:clamp(24px,3vw,40px)}
fieldset{border:0;margin:0;padding:0}legend{font:800 1.5rem/1.2 var(--d);padding:0;margin-bottom:14px}
.wall{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.wall label{position:relative;display:block}.wall input,.yn input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
.wall span{display:grid;align-content:end;min-height:82px;padding:10px 12px;border-radius:12px;background:var(--t);font-weight:700;line-height:1.2;border:2px solid #063b2133;overflow-wrap:anywhere;hyphens:manual}
.wall input:hover+span{border-color:var(--g)}.wall input:checked+span{border-color:var(--g);box-shadow:inset 0 0 0 2px var(--g)}.wall input:focus-visible+span,.yn input:focus-visible+span{outline:3px solid var(--g);outline-offset:3px}
.yn{display:flex;flex-wrap:wrap;gap:10px}.yn label{position:relative}.yn span{display:inline-flex;align-items:center;min-height:50px;padding:8px 18px;border:2px solid var(--g);border-radius:12px;font-weight:700}.yn input:checked+span{background:var(--g);color:var(--p)}
form{display:grid;gap:30px}form .nm label{font:800 1.5rem/1.2 var(--d);display:block;margin-bottom:10px}
.nm input{width:min(100%,360px);min-height:54px;padding:10px 16px;border:2px solid var(--g);border-radius:12px;background:#fff;color:var(--g);font-family:inherit;font-size:1.25rem;font-weight:600;line-height:1.3}
.bt{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:10px 26px;border-radius:12px;border:2px solid var(--g);background:var(--g);color:var(--p);font:700 1.125rem/1.2 "Atkinson Hyperlegible Next",Verdana,sans-serif;cursor:pointer;text-decoration:none}.bt:hover{background:transparent;color:var(--g)}
.cup{position:sticky;top:20px;border-radius:22px;background:var(--t,#ffe18b);padding:clamp(18px,2.4vw,34px);display:grid;gap:16px;justify-items:center;text-align:center;transition:background .5s}
.cup h2{font-size:1.5rem}.cup img{width:min(100%,330px);height:auto;border-radius:12px;box-shadow:0 0 0 2px #063b2126}
.tk{position:relative;background:#fff;border-radius:14px 14px 0 0;padding:26px 24px 34px;width:100%;text-align:left;display:grid;gap:12px;-webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/20px 100%;mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/20px 100%}
.tk[hidden]{display:none}.tk h3{font-size:1.9rem;overflow-wrap:anywhere}.tk dl{margin:0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 18px}.tk dt{font-weight:700}.tk dd{margin:0}
@media(prefers-reduced-motion:no-preference){.tk{animation:pr .9s cubic-bezier(.22,.7,.16,1)}@keyframes pr{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}}
.reg{background:var(--g);color:var(--p)}.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:34px}.three li{background:var(--t);color:var(--g);border-radius:22px;padding:26px 24px 28px;display:grid;gap:8px;align-content:start}.three img{height:230px;width:100%;object-fit:contain;margin-bottom:8px}ul{margin:0;padding:0;list-style:none}
.pap{background:var(--b)}.page{background:var(--p);border-radius:6px;padding:clamp(20px,3.4vw,52px);box-shadow:0 30px 50px -34px #000a;margin-top:30px}
.mast{text-align:center;border-block:3px double var(--g);padding:14px 0;font:900 clamp(2rem,5.6vw,4.4rem)/1 var(--d);letter-spacing:-.03em}
.cols{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);margin-top:28px;align-items:start}.cols img{width:100%;height:auto;border-radius:6px}
.cw{display:grid;grid-template-columns:repeat(3,64px);width:max-content;border:2px solid var(--g);margin:16px 0}.cw label{position:relative;display:block}.cw small{position:absolute;left:5px;top:2px;font-size:.8125rem;font-weight:700;pointer-events:none}.cw input{width:64px;height:64px;border:1px solid var(--g);border-radius:0;background:#fff;text-align:center;text-transform:uppercase;font:800 1.75rem/1 var(--d);color:var(--g);padding:10px 0 0;margin:0;display:block}.cw input.no{background:#ffc3be}.cw input.ok{background:#dfebc1}
.clu{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.clu h4{margin:0 0 4px;font:700 1rem/1.3 "Atkinson Hyperlegible Next",Verdana,sans-serif}.clu ol{margin:0;padding:0;list-style:none}.clu li{display:grid;grid-template-columns:1.3em minmax(0,1fr)}
.shop img{width:100%;height:auto;border-radius:22px}.shop .cols{align-items:center;margin-top:0}
footer{background:var(--g);color:var(--p);padding-block:40px}footer .w{display:grid;gap:10px}
@media(max-width:900px){.ord,.cols{grid-template-columns:minmax(0,1fr)}.cup{position:static}.three{grid-template-columns:minmax(0,1fr)}.three img{height:200px}}
@media(max-width:560px){.wall{grid-template-columns:repeat(2,minmax(0,1fr))}.wall span{min-height:66px}header.h img{height:48px}nav.n a{padding:4px 8px}.clu{grid-template-columns:minmax(0,1fr)}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}'''
order=[next(m for m in MAP if m[0]==b+s) for s in '12345' for b in 'ABCD']
wall=''.join(f'<label style="--t:{h}"><input type="radio" name="f" value="{c}"{" checked" if c=="A1" else ""}><span>{n.replace("Marshmallow","Marsh&shy;mallow")}</span></label>' for c,n,h,d,r in order)
REG=[('newsboy','Benny','Honey Rings','#FFE18B','He delivers the morning paper. By the time he gets to your block, he has already solved the crossword.','Benny, a cereal bowl in a flat cap, runs with a rolled up paper'),('express','Miles','Cocoa Comets','#CDE1ED','He knows which train door lines up with the stairs. He will tell you, if you can keep up.','Miles, a cereal bowl in glasses and a tie, runs with a briefcase'),('hail','Ruby','Berry Flakes','#FFC3BE','She can find a cab in a downpour. She always takes the bridge, because the tunnel has no view.','Ruby, a cereal bowl in sunglasses and a scarf, waves for a cab')]
js='''const $=s=>document.querySelector(s),M=DATA;if(parent!==window&&location.search.includes('embed'))document.documentElement.classList.add('embed');
const hr=new Date().getHours(),G=hr<5||hr>=17?['Good evening.','Cereal counts as dinner here.']:hr<12?['Good morning.','What will it be today?']:['Good afternoon.','It is always morning somewhere.'];$('#hi').textContent=G[0];$('#hi2').textContent=G[1];
$('#day').textContent=new Date().toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric'});
const F=$('#o'),c=$('.cup'),im=$('#cupi'),tk=$('#tk');const pick=()=>M.find(m=>m[0]===F.elements.f.value);
const draw=()=>{const m=pick();c.style.setProperty('--t',m[2]);im.src='../img/fronts/'+m[0]+'.webp';im.alt='The '+m[1]+' cup label, with '+m[4]+' on it';$('#cn').textContent=m[1];$('#cd').textContent=m[3]+'.'};
F.addEventListener('change',draw);F.addEventListener('input',()=>{tk.hidden=true});
let no=0;F.onsubmit=e=>{e.preventDefault();const m=pick(),n=F.elements.n.value.trim()||'Neighbor';no++;tk.hidden=true;void tk.offsetWidth;tk.hidden=false;$('#tn').textContent='One for '+n;$('#tf').textContent=m[1]+', shelf '+m[0];$('#ts').textContent=F.elements.s.value==='y'?'On the back of the cup':'You brought your own';$('#tp').textContent=F.elements.p.value==='y'?'Tucked under the cup':'Not today';$('#tl').textContent=({Benny:'Benny saved you the crossword.',Miles:'Miles is holding the door.',Ruby:'Ruby already waved down your cab.'})[m[4]];$('#ta').textContent=`Your ticket: one ${m[1]} for ${n}. This is a concept, so nothing was sent.`;tk.scrollIntoView({block:'nearest',behavior:'smooth'})};draw();
{const A='CUPUSAPAN',g=$('#cw'),I=[...g.querySelectorAll('input')],s=$('#cws');I.forEach((i,k)=>{i.onfocus=()=>i.select();i.oninput=()=>{i.value=i.value.replace(/[^a-z]/gi,'').toUpperCase().slice(-1);i.className='';if(i.value&&I[k+1])I[k+1].focus()};i.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1,ArrowDown:3,ArrowUp:-3}[e.key];if(d&&I[k+d]){e.preventDefault();I[k+d].focus()}else if(e.key==='Backspace'&&!i.value&&I[k-1])I[k-1].focus()}});
$('#ck').onclick=()=>{const v=I.map(i=>i.value);if(v.some(x=>!x)){s.textContent='A few squares are still empty.';return}let ok=0;I.forEach((i,k)=>{const y=i.value===A[k];i.className=y?'ok':'no';ok+=y});s.textContent=ok===9?'Solved. And you did not miss your stop.':ok+' of 9 squares are right. The pink ones need another look.'};$('#cl').onclick=()=>{I.forEach(i=>{i.value='';i.className=''});s.textContent='';I[0].focus()}}'''.replace('DATA',json.dumps(MAP,ensure_ascii=False))
num=['1','2','3','4','','','5','','']
cw=''.join(f'<label><small aria-hidden="true">{num[i]}</small><input maxlength="2" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Row {i//3+1}, column {i%3+1}"></label>' for i in range(9))
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>C’Real order window (concept site by Townsfolk)</title><meta name="robots" content="noindex"><meta name="description" content="A working concept of a website for C’Real, a corner cereal shop. No shop is open, and nothing you type is sent."><meta name="claude:search" content="Concept website for C’Real, an invented corner cereal shop, designed by Townsfolk. Visitors pick one of 20 flavors, ask for a spoon and a paper, leave a name and get a ticket. It also has three cartoon regulars, a small crossword and a picture of the shop."><link rel="icon" href="../../../icon.svg" type="image/svg+xml"><style>{css}</style></head><body>
<div class="bar"><div class="w"><span>A concept site, designed and built by Townsfolk. No shop is open, and nothing is sent.</span><a href="../index.html">Back to the case study</a></div></div>
<header class="h"><div class="w"><a class="lg" href="#top" aria-label="C’Real, home"><img src="../img/logo-forest.svg" alt="" width="150" height="80"></a><nav class="n" aria-label="Main"><a href="#top">Order</a><a href="#regulars">The regulars</a><a href="#paper">The paper</a><a href="#shop">The shop</a></nav></div></header>
<div class="date"><div class="w"><span>The Morning Edition</span><span id="day">Today</span></div></div>
<main id="top"><section><div class="w"><h1><span id="hi">Good morning.</span> <i id="hi2">What will it be today?</i></h1>
<div class="ord"><form id="o"><fieldset><legend>Pick a flavor</legend><div class="wall">{wall}</div></fieldset>
<fieldset><legend>Need a spoon?</legend><div class="yn"><label><input type="radio" name="s" value="y" checked><span>Yes, please</span></label><label><input type="radio" name="s" value="n"><span>I have one</span></label></div></fieldset>
<fieldset><legend>Take a paper for the ride?</legend><div class="yn"><label><input type="radio" name="p" value="y" checked><span>Yes, it is free</span></label><label><input type="radio" name="p" value="n"><span>Not today</span></label></div></fieldset>
<div class="nm"><label for="nm">What name should we call?</label><input id="nm" name="n" maxlength="22" autocomplete="off"></div>
<div><button class="bt" type="submit">Send it to the window</button><p style="margin-top:12px">This is a concept, so no order goes out and no money changes hands.</p></div></form>
<div class="cup"><img id="cupi" src="../img/fronts/A1.webp" width="840" height="1040" alt="The Honey Rings cup label, with Benny on it"><div><h2 id="cn">Honey Rings</h2><p id="cd" style="margin-top:4px">Honey glazed toasted oat rings.</p></div>
<div class="tk" id="tk" hidden><h3 id="tn"></h3><dl><dt>Cup</dt><dd id="tf"></dd><dt>Spoon</dt><dd id="ts"></dd><dt>Paper</dt><dd id="tp"></dd></dl><p id="tl"></p></div><p id="ta" role="status" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"></p></div></div></div></section>
<section class="reg" id="regulars" aria-labelledby="r"><div class="w"><h2 id="r">You will know <i>one of them.</i></h2><ul class="three">{''.join(f'<li style="--t:{t}"><img src="../img/{i}.svg" alt="{a}" loading="lazy"><h3>{n}</h3><p><b>{f}</b></p><p>{p}</p></li>' for i,n,f,t,p,a in REG)}</ul></div></section>
<section class="pap" id="paper" aria-labelledby="p"><div class="w"><h2 id="p">Take a paper. <i>It is free.</i></h2><div class="page"><div class="mast">The Morning Edition</div><div class="cols"><div><h3 style="font-size:clamp(1.9rem,3.4vw,3rem)">Cereal takes Manhattan.</h3><p style="margin:12px 0 18px">Witnesses report crunching on the uptown platform. One rider missed a stop and did not seem to mind.</p><img src="../img/cups.webp" width="1536" height="1024" alt="Three C’Real cups on a folded newspaper: Honey Rings, Cocoa Comets and Berry Flakes" loading="lazy"></div>
<div><h3>The one stop crossword</h3><p style="margin-top:8px">Finish it before the doors open.</p><div class="cw" id="cw" role="group" aria-label="Crossword, three rows of three squares">{cw}</div><div class="clu"><div><h4>Across</h4><ol><li><b>1</b>Half a pint</li><li><b>4</b>Team in stars and stripes</li><li><b>5</b>Kitchen partner of a pot</li></ol></div><div><h4>Down</h4><ol><li><b>1</b>What holds your C’Real</li><li><b>2</b>Country north of Mexico, briefly</li><li><b>3</b>Give a terrible review</li></ol></div></div><div class="yn" style="margin-top:20px"><button class="bt" type="button" id="ck">Check it</button><button class="bt" type="button" id="cl" style="background:transparent;color:var(--g)">Start over</button></div><p id="cws" role="status" style="margin-top:12px;min-height:1.6em;font-weight:700"></p></div></div></div></div></section>
<section class="shop" id="shop" aria-labelledby="s"><div class="w cols"><img src="../img/store.webp" width="1536" height="1024" alt="Concept picture of the C’Real shop: a yellow awning, a window on the sidewalk with two people in green caps, and yellow tulips on the counter" loading="lazy"><div><h2 id="s">On a corner near you, <i>some day.</i></h2><p style="margin-top:16px">There is no shop yet. If there were, you would smell the toast before you saw the awning. Somebody would look up when you got to the window.</p><p style="margin-top:12px">We think every neighborhood could use a place like that.</p></div></div></section></main>
<footer><div class="w"><p><b>C’Real is a concept by Townsfolk.</b> No shop, cup or cereal exists yet, and nothing here is for sale. The photographs are AI generated concept pictures. The logo, the characters and the 20 labels are finished artwork.</p><p><a href="../index.html">Read the case study</a> or <a href="../../../index.html">visit Townsfolk</a>.</p></div></footer>
<script>{{{js}}}</script></body></html>'''
os.makedirs(O+'work/creal/site',exist_ok=True); open(O+'work/creal/site/index.html','w').write(page); print('creal site',len(page))
