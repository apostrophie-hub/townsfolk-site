"""The 2021 campaign website, rebuilt as a working showcase. Writes work/terrance-ruth/site/index.html"""
import os
exec(open('/home/claude/build/ruth_art.py').read().split("if __name__=='__main__'")[0])
O='/home/claude/site/work/terrance-ruth/site/'
def wsvg(t,fill,cls='',h=20):
    w=sum(ADV[c] for c in t)*h/18.5625
    return f'<svg class="{cls}" viewBox="0 {-h} {w:.1f} {h*1.02:.1f}" aria-hidden="true" focusable="false">{word(t,0,0,h,fill)}</svg>'
heart='M0 10C-16 -2 -19 -9 -19 -14A10 10 0 0 1 0 -18A10 10 0 0 1 19 -14C19 -9 16 -2 0 10z'
ncmap=f'<svg class="nc" viewBox="505 380 270 122" aria-hidden="true" focusable="false"><path fill="#0a0a0a" d="{NC}"/><g transform="translate(690 424) scale(.78)"><path class="heart" fill="#c4272b" d="{heart}"/></g></svg>'
SEC=[('home','Home'),('why','My why'),('story','My story'),('team','Join the team'),('donate','Donate'),('help','Three ways to help'),('contact','Contact')]
CSS='''
@font-face{font-family:"Campaign";src:url(../fonts/screen-bold.woff) format("woff");font-weight:700;font-display:swap}
@font-face{font-family:"Campaign";src:url(../fonts/screen-light.woff) format("woff");font-weight:300;font-display:swap}
@font-face{font-family:"Campaign";src:url(../fonts/screen-thin.woff) format("woff");font-weight:200;font-display:swap}
:root{--blue:#3a9ac8;--red:#c4272b;--blk:#0a0a0a;--f:"Helvetica Neue","Campaign",Arial,sans-serif;--e:cubic-bezier(.2,.8,.2,1);--bar0:40px;--bar:40px}
[hidden]{display:none!important}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:#1c1c1c;font:300 clamp(1.0625rem,1.42vw,1.5rem)/1.45 var(--f);overflow-x:clip;-webkit-font-smoothing:antialiased}
img,svg{display:block;max-width:100%}p{margin:0}
a{color:inherit}
:focus-visible{outline:3px solid var(--blk);outline-offset:3px;box-shadow:0 0 0 3px #fff}
.skip{position:absolute;left:12px;top:-90px;background:#0a0a0a;color:#fff;padding:10px 16px;z-index:60}.skip:focus{top:8px}
.note{position:sticky;top:0;z-index:40;min-height:var(--bar0);display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:2px 18px;padding:7px 16px;background:#0a0a0a;color:#fff;font:400 15px/1.35 var(--f);text-align:center}
.note a{font-weight:700;display:inline-flex;align-items:center;min-height:24px}
html.embed .note{display:none}html.embed{--bar:0px}
/* header */
.hd{position:fixed;z-index:30;right:clamp(14px,2.2vw,34px);top:calc(var(--bar) + clamp(12px,1.8vw,26px));display:flex;gap:10px;align-items:center}
.mb{width:54px;height:54px;border:0;border-radius:10px;background:#fff;cursor:pointer;display:grid;place-items:center;box-shadow:0 4px 18px #0002}
.mb i{display:block;width:26px;height:3px;background:var(--blue);box-shadow:0 8px 0 var(--blue),0 -8px 0 var(--blue);transition:.3s var(--e)}
.mb[aria-expanded=true] i{box-shadow:none;transform:rotate(45deg)}.mb[aria-expanded=true] i::after{content:"";display:block;width:26px;height:3px;background:var(--blue);transform:rotate(-90deg)}
.brand{position:fixed;z-index:30;left:clamp(14px,2.2vw,34px);top:calc(var(--bar) + clamp(12px,1.8vw,26px));width:60px;opacity:0;transform:scale(.6);transition:.4s var(--e);pointer-events:none}
.brand svg{border-radius:50%;box-shadow:0 0 0 4px #fff}
.past .brand{opacity:1;transform:none;pointer-events:auto}
.dots{position:fixed;z-index:20;right:clamp(18px,2.8vw,46px);top:50%;transform:translateY(-50%);display:grid;gap:6px}
.dots a{width:26px;height:26px;display:grid;place-items:center}
.dots a::before{content:"";width:11px;height:11px;border-radius:50%;background:#fff;border:2px solid #6c7b86;transition:.3s var(--e)}
.dots a[aria-current]::before{background:var(--red);border-color:#fff;transform:scale(1.35);box-shadow:0 0 0 1px var(--red)}
@media(max-width:800px){.dots{display:none}}
@media(max-width:620px){:root{--bar0:56px;--bar:56px}.note{font-size:14px;line-height:1.3;align-content:center}}@media(max-width:350px){.note{font-size:12.5px}}
/* menu */
.menu{position:fixed;inset:var(--bar) 0 0;z-index:25;display:grid;grid-template-columns:1fr 1fr;visibility:hidden;transition:visibility 0s .6s}
.menu.open{visibility:visible;transition-delay:0s}
.menu>div{transform:translateY(-101%);transition:transform .6s var(--e)}.menu>div+div{transform:translateY(101%)}
.menu.open>div{transform:none}
.menu .l{background:var(--blue);display:grid;place-items:center}.menu .l svg{width:56%}
.menu .r{background:var(--red);color:#fff;display:grid;align-content:center;padding:0 6vw;overflow:auto}
.menu a{font:700 clamp(1.5rem,3.3vw,3.3rem)/1.1 var(--f);letter-spacing:-.015em;text-transform:uppercase;text-decoration:none;padding:.22em 0}
.menu a:hover{text-decoration:underline;text-decoration-thickness:.08em;text-underline-offset:.12em}
@media(max-width:800px){.menu{grid-template-columns:1fr;grid-template-rows:26% 1fr}.menu .l svg{width:auto;height:74%}}
/* panels */
.p{position:relative;min-height:calc(100svh - var(--bar));display:grid;grid-template-columns:1fr 1fr;scroll-margin-top:var(--bar);overflow:hidden;background:#fff}
.pic{position:relative;overflow:hidden;min-height:100%}
.pic img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--op,50% 20%)}
.tx{align-self:center;display:grid;gap:clamp(16px,1.7vw,28px);justify-items:start;padding:clamp(84px,9vh,120px) clamp(22px,5.4vw,104px) clamp(48px,7vh,84px);max-width:860px}
.tx:last-child{padding-right:clamp(22px,7.4vw,130px)}
h1,h2,h3{font-family:var(--f);font-weight:700;margin:0;color:var(--blk);letter-spacing:-.022em;line-height:1.02;text-transform:uppercase;text-wrap:balance}
h2{font-size:clamp(2.1rem,4.1vw,4.5rem)}
.rule{display:block;width:clamp(150px,15vw,260px);height:9px;background:linear-gradient(90deg,var(--blue) 50%,var(--red) 50%)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:58px;padding:12px 38px;border:0;border-radius:10px;background:var(--red);color:#fff;font:700 1.125rem/1 var(--f);letter-spacing:.02em;text-transform:uppercase;text-decoration:none;cursor:pointer;transition:background .2s}
.btn:hover{background:var(--blk)}
.more{border:0;background:none;padding:8px 0;font:700 1.0625rem/1.3 var(--f);color:#14648c;cursor:pointer;text-decoration:underline;text-underline-offset:.22em;text-decoration-thickness:2px}
.more:hover{color:var(--red)}
/* home */
#home{background:linear-gradient(90deg,var(--blue) 50%,var(--red) 50%)}
#home .c{grid-column:1/-1;display:grid;place-content:center;justify-items:center;gap:clamp(20px,3.4vh,38px);padding:40px 20px}
#home .m{width:min(58vw,46vh,520px)}
#home h1{display:grid;justify-items:center;gap:.3em}#home h1 svg{width:min(82vw,58vh,640px)}
#home h1 span{font:300 clamp(1.5rem,2.6vw,2.5rem)/1 var(--f);letter-spacing:.08em;color:var(--blk)}
.cue{position:absolute;bottom:22px;left:50%;transform:translateX(-50%);width:52px;height:52px;border-radius:50%;background:#fff;color:var(--blk);display:grid;place-items:center;text-decoration:none}
.cue svg{width:22px}
/* form and giving */
form{display:grid;gap:14px;width:100%;max-width:560px}
label{font:700 1rem/1.3 var(--f);display:grid;gap:6px}
input,textarea{width:100%;border:2px solid #8b979d;border-radius:8px;padding:13px 16px;font:300 1.125rem/1.35 var(--f);background:#f6f8fb;color:#111}
textarea{min-height:112px;resize:vertical}
.done{font:700 1.25rem/1.35 var(--f);border-left:9px solid var(--blue);padding-left:18px}
.nc{width:min(100%,560px);overflow:visible}
.heart{animation:beat 1.6s ease-in-out infinite;transform-origin:0 -6px}
@keyframes beat{0%,60%,100%{transform:scale(1)}20%{transform:scale(1.24)}35%{transform:scale(1.04)}}
.amt{display:flex;flex-wrap:wrap;gap:10px;border:0;margin:0;padding:0}
.amt legend{font:700 1rem/1.3 var(--f);margin-bottom:8px;padding:0}
.amt label{position:relative;display:inline-grid;place-items:center;min-width:84px;min-height:54px;border:2px solid var(--blk);border-radius:10px;font-size:1.25rem;cursor:pointer;padding:0 14px}
.amt input{position:absolute;inset:0;opacity:0;width:100%;height:100%;cursor:pointer}
.amt label:has(:checked){background:var(--blk);color:#fff}.amt label:has(:focus-visible){outline:3px solid var(--blue);outline-offset:3px}
/* help */
#help{background:var(--blk);color:#fff;grid-template-columns:1fr;align-content:center;padding:clamp(84px,11vh,130px) clamp(22px,5.4vw,104px)}
#help h2{color:#fff}
.ways{list-style:none;margin:clamp(30px,5vh,60px) 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(20px,3vw,54px)}
.ways li{border-top:9px solid var(--blue);padding-top:20px;display:grid;gap:12px;align-content:start}.ways li:nth-child(2){border-color:#fff}.ways li:nth-child(3){border-color:var(--red)}
.ways h3{color:#fff;font-size:clamp(1.5rem,2.3vw,2.5rem)}
.ways a{font-weight:700}
@media(max-width:800px){.ways{grid-template-columns:1fr}}
/* contact */
.ask{display:grid;gap:clamp(20px,3.2vh,36px);margin:0;width:100%}
.ask dt{font:200 clamp(1.15rem,1.9vw,2.05rem)/1.15 var(--f);text-transform:uppercase}
.ask dd{margin:6px 0 0}
.poster{background:var(--blue);display:grid;place-content:center;justify-items:center;gap:7vh;padding:60px 20px}
.poster .m{width:min(30vw,44vh)}.poster .t{width:min(40vw,62vh)}
.poster p{font:700 clamp(1.19rem,1.4vw,1.45rem)/1 var(--f);letter-spacing:.02em;color:#fff;text-transform:uppercase}
.poster p{max-width:92%;overflow-wrap:anywhere;text-align:center}
/* long read */
dialog{border:0;padding:0;width:min(880px,94vw);max-height:min(86vh,900px);border-radius:14px;color:#1c1c1c;box-shadow:0 40px 100px #0008}
dialog::backdrop{background:#0a0a0acc}
.let{padding:clamp(26px,4.6vw,64px);display:grid;gap:1.05em;justify-items:start;font-size:clamp(1.0625rem,1.3vw,1.25rem)}
.let h2:focus-visible{outline:0;box-shadow:none}.let h2{font-size:clamp(1.8rem,3.2vw,3rem)}
footer{background:#fff;padding:34px clamp(22px,5.4vw,104px);display:flex;flex-wrap:wrap;gap:14px 34px;align-items:center;font-size:1rem}
footer svg{width:58px}
footer p{max-width:70ch}
/* movement */
@media(prefers-reduced-motion:no-preference){
.js #home{background:#fff}.js #home::before,.js #home::after{content:"";position:absolute;inset:0 50% 0 0;background:var(--blue);animation:dn .9s var(--e) backwards}.js #home::after{inset:0 0 0 50%;background:var(--red);animation-name:upp}
.js #home .c,.js .cue{z-index:1;position:relative}.js .cue{position:absolute}
.js #home .m{animation:pop .9s cubic-bezier(.3,1.5,.5,1) .55s backwards}.js #home h1{animation:rise .8s var(--e) .85s backwards}
.js .p .tx>*{opacity:0;transform:translateY(26px);transition:opacity .7s,transform .8s var(--e);transition-delay:calc(var(--k,0)*90ms)}
.js .p .tx>.rule{transform:scaleX(0);transform-origin:0 50%;opacity:1}
.js .p .pic img{transform:scale(1.08);transition:transform 1.6s var(--e)}
.js .p.in .tx>*{opacity:1;transform:none}.js .p.in .pic img{transform:none}
}
@keyframes dn{from{transform:translateY(-101%)}}@keyframes upp{from{transform:translateY(101%)}}@keyframes pop{from{transform:scale(.3);opacity:0}}@keyframes rise{from{transform:translateY(30px);opacity:0}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
@media(max-width:800px){.p{grid-template-columns:1fr;min-height:0}.p#home,.p#contact .poster{min-height:calc(100svh - var(--bar))}.pic{aspect-ratio:1/1;min-height:0;order:-1}.tx,.tx:last-child{padding:34px 22px 56px}.poster .m{width:62vw}.poster .t{width:84vw}#home .m{width:72vw}#help{min-height:0;padding-top:116px}#contact .tx{padding-top:104px}.pic.poster{order:2;aspect-ratio:auto;position:relative}}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
'''
def pic(f,op,alt): return f'<div class="pic"><img src="../img/{f}.webp" alt="{alt}" style="--op:{op}"{"" if f=="why" else " loading=lazy"}></div>'
R_='<span class="rule"></span>'
JS='''
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
if(parent!==window&&location.search.includes('embed'))document.documentElement.classList.add('embed');
const m=$('#menu'),b=$('.mb'),main=$('main');
const tog=o=>{m.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close the menu':'Open the menu');m.inert=!o;main.inert=o};m.inert=true;
b.onclick=()=>tog(!m.classList.contains('open'));m.onclick=e=>{if(e.target.closest('a'))tog(false)};addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('open')){tog(false);b.focus()}});
$$('.tx').forEach(t=>[...t.children].forEach((c,i)=>c.style.setProperty('--k',i)));
const S=$$('.p'),D=$$('.dots a');
new IntersectionObserver(E=>E.forEach(e=>e.isIntersecting&&e.target.classList.add('in')),{threshold:.2}).observe?.call;
const io=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting)e.target.classList.add('in')}),{threshold:.2});S.forEach(s=>io.observe(s));
const cur=()=>{let k=0;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.5)k=i});D.forEach((d,i)=>i===k?d.setAttribute('aria-current','true'):d.removeAttribute('aria-current'));document.body.classList.toggle('past',k>0);if(parent!==window)parent.postMessage({ruth:S[k].id},location.origin==='null'?'*':location.origin)};addEventListener('scroll',cur,{passive:true});cur();
{const n=$('.note'),f=()=>{if(!document.documentElement.classList.contains('embed'))document.documentElement.style.setProperty('--bar',n.offsetHeight+'px')};f();addEventListener('resize',f);addEventListener('load',f)}
addEventListener('message',e=>{if(e.data&&e.data.go){const t=document.getElementById(e.data.go);t&&scrollTo({top:t.getBoundingClientRect().top+scrollY-(document.documentElement.classList.contains('embed')?0:$('.note').offsetHeight),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'})}});
$$('[data-open]').forEach(x=>x.onclick=()=>$('#'+x.dataset.open).showModal());
$$('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-close]'))d.close()}));
$('#join').onsubmit=e=>{e.preventDefault();const f=e.target,n=f.n.value.trim().split(' ')[0];f.hidden=true;const t=$('#thanks');t.hidden=false;t.textContent=`Thank you${n?', '+n:''}! Welcome to the team. (This is a showcase, so nothing was sent.)`;t.focus()};
'''
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Truth for Raleigh, the 2021 campaign website (showcase rebuild by Townsfolk)</title>
<meta name="robots" content="noindex"><meta name="description" content="A showcase rebuild of the 2021 Truth for Raleigh campaign website. The campaign is over and nothing here is sent.">
<meta name="claude:search" content="Working showcase rebuild of the 2021 campaign website for Terrance Ruth, candidate for mayor of Raleigh. Split screens in blue and red with a photo on one side and large bold type on the other, a full screen menu, a sign up form, a donation panel with a heart on Raleigh, and a closing TRUTH poster. A bar at the top says that the campaign is over and nothing is sent.">
<link rel="icon" href="icon.svg" type="image/svg+xml"><style>{CSS}</style><script>document.documentElement.classList.add('js')</script></head><body>
<a class="skip" href="#why">Skip to the story</a>
<div class="note"><span>Showcase of a 2021 campaign site. Nothing is sent.</span><a href="../index.html">Back to the case study</a></div>
<a class="brand" href="#home" aria-label="Back to the top">{marksvg('b')}</a>
<div class="hd"><button class="mb" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open the menu"><i></i></button></div>
<nav class="menu" id="menu" aria-label="Main menu"><div class="l">{marksvg('n')}</div><div class="r">{''.join(f'<a href="#{i}">{t}</a>' for i,t in SEC)}</div></nav>
<nav class="dots" aria-label="Sections">{''.join(f'<a href="#{i}"><span class="vh">{t}</span></a>' for i,t in SEC)}</nav>
<main>
<section class="p" id="home"><div class="c">{marksvg('h','m')}<h1>{wsvg('TERRANCE RUTH','#0a0a0a')}<span><b class="vh">Terrance Ruth </b>is for Raleigh</span></h1></div><a class="cue" href="#why" aria-label="Go to My why"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" d="M12 4v15M5 12l7 7 7-7"/></svg></a></section>
<section class="p" id="why">{pic('why','38% 12%','Dr. Ruth in a blue suit, making a point with his hand')}<div class="tx"><h2>My why</h2>{R_}<p>I’m a proud Raleigh citizen. A husband. A dad. I’m a teacher at NC State, a former public school principal, and a community organizer. I lead a foundation that works for social and economic justice. And I’m running to be our next mayor.</p><p>This is my pledge to you. As mayor, and as leader of the City Council, I will restore fairness and transparency to everything we do.</p><p>I will work hard for all of Raleigh, making sure that everyone has a voice in our city.</p><button class="more" type="button" data-open="d-why">Read more</button></div></section>
<section class="p" id="story"><div class="tx"><h2>My story</h2>{R_}<p>I was born into a military family and a family of faith. My father was in the Navy, my mother in the Army. They raised me and my five siblings to have a strong moral code and to live by it every day.</p><p>Since childhood, I have followed my parents’ example, striving to care for the least among us and to serve them with respect and purpose.</p><button class="more" type="button" data-open="d-story">Read more</button></div>{pic('story','50% 30%','Black and white photo of Dr. Ruth in a shirt and tie, laughing')}</section>
<section class="p" id="team">{pic('pin','50% 22%','Black and white photo of Dr. Ruth, smiling, with a small campaign pin in full color on his shirt pocket')}<div class="tx"><h2>Come join the team!</h2>{R_}<p>Sign up for the latest in the T.RUTH Campaign!</p><form id="join"><label>Full name<input name="n" autocomplete="off" maxlength="60"></label><label>Email<input name="e" type="text" inputmode="email" autocomplete="off" maxlength="80"></label><label>Your message<textarea name="t" maxlength="400"></textarea></label><div><button class="btn" type="submit">Send</button></div></form><p class="done" id="thanks" tabindex="-1" hidden></p></div></section>
<section class="p" id="donate"><div class="tx"><h2>Donate today!</h2>{R_}<p>With as little as $5, you can make the difference Raleigh needs!</p>{ncmap}<fieldset class="amt"><legend>Choose an amount</legend>{''.join(f'<label><input type="radio" name="amt" value="{a}"{" checked" if a==5 else ""}>${a}</label>' for a in (5,25,50,100))}</fieldset><button class="btn" type="button" data-open="d-give">Donate</button></div>{pic('give','50% 12%','Dr. Ruth speaking with both hands open in front of a stone building')}</section>
<section class="p" id="help"><h2>You can help in three ways</h2><ol class="ways"><li><h3>Donate to our campaign</h3><p>Make a donation for a better Raleigh.</p><a href="#donate">Donate</a></li><li><h3>Volunteer your time</h3><p>Sign up to volunteer for the T.RUTH campaign.</p><a href="#team">Join the team</a></li><li><h3>Host a meeting</h3><p>Host a virtual friends, family, or community meeting.</p><a href="#team">Tell us when</a></li></ol></section>
<section class="p" id="contact"><div class="tx"><h2>Terrance Ruth is for Raleigh</h2>{R_}<dl class="ask"><div><dt>Learn more about Terrance Ruth</dt><dd><button class="more" type="button" data-open="d-story">Read his story</button></dd></div><div><dt>Make a donation for a better Raleigh</dt><dd><a class="more" href="#donate">Donate</a></dd></div><div><dt>Follow along on Instagram</dt><dd>@truthforraleigh</dd></div></dl></div><div class="pic poster">{marksvg('p','m')}{wsvg('TRUTH','#0a0a0a','t')}<p>www.truthforraleigh.com</p></div></section>
</main>
<footer>{marksvg('f')}<p>Designed for the 2021 Truth for Raleigh campaign. This copy is a showcase by <a href="../../../index.html">Townsfolk</a>. It is not a campaign website and it does not take donations.</p></footer>
<dialog id="d-why" aria-labelledby="dw"><div class="let"><h2 id="dw" tabindex="-1" autofocus>My why</h2>{R_}<p>I’m running to unite Raleigh, because what I see is a City that has become divided, and defensive. I want to restore active citizen engagement, so we can find common purpose. I want to work with all of our residents to create a stronger, more inclusive and prosperous Raleigh. It is only by working together, as a united community, that we can meet the challenges ahead.</p><p>I want to build on the work of the leaders who came before me.</p><p>The issues ahead are not simple, but the best answers will emerge when everyone is represented at the table, when we begin with equity as our guiding principle.</p><p>Let’s work together to restore community engagement, unite in common purpose, and build a stronger, more inclusive and prosperous Raleigh for everyone.</p><p>Join me as we move forward together. Thank you and Let’s Go Raleigh!</p><button class="btn" type="button" data-close>Close</button></div></dialog>
<dialog id="d-story" aria-labelledby="ds"><div class="let"><h2 id="ds" tabindex="-1" autofocus>My story</h2>{R_}<p>As military families do, we moved a lot when I was young. I was born in Texas, grew up in Florida, and went to college in Florida, earning a doctorate at the University of Central Florida. I moved to Raleigh in 2010 to work as a public school teacher and later as principal of an alternative school in Holly Springs. We love Raleigh, and we’ve made it our home.</p><p>Currently, I am teaching and conducting research in the School of Social Work at NC State University. I am also Executive Director of the Justice Love Foundation.</p><p>I promise to embrace all of Raleigh with optimism about its future. I will be a servant leader, leading with a shared community vision and an invigorated community engagement process. I pledge to listen to all members of our community and stay faithful to my principles by putting people first over self-interest or politics.</p><button class="btn" type="button" data-close>Close</button></div></dialog>
<dialog id="d-give" aria-labelledby="dg"><div class="let"><h2 id="dg" tabindex="-1" autofocus>This campaign is over</h2>{R_}<p>This is a showcase of our design work. It does not take donations.</p><button class="btn" type="button" data-close>Close</button></div></dialog>
<script>{JS}</script></body></html>'''
page=page.replace("new IntersectionObserver(E=>E.forEach(e=>e.isIntersecting&&e.target.classList.add('in')),{threshold:.2}).observe?.call;\n",'')
os.makedirs(O,exist_ok=True); open(O+'index.html','w').write(page)
open(O+'icon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{mark("i")}</svg>')
print('campaign site',len(page))
