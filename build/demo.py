import math,json
exec(open('/home/claude/build/build.py').read().split('MENU=')[0])
def n(v): return ('%.1f'%v).rstrip('0').rstrip('.')
WREN='''<g><path stroke="#5a3a22" stroke-width="4.5" stroke-linecap="round" fill="none" d="M92 142l-5 32M108 142l-1 32M80 176h16M99 176h16"/><path fill="#7a3f22" d="M132 98L168 14q16 -4 24 8L162 120z"/><path stroke="#4f2612" stroke-width="3" d="M150 62l30 11M142 80l28 10M158 42l26 8"/><clipPath id="wc"><path d="M56 30c24 0 34 14 44 28 14 8 50 18 58 36 4 30-26 56-62 56-40 0-62-30-66-58-4-10-6-18-6-28 0-20 12-34 32-34z"/></clipPath><g clip-path="url(#wc)"><path fill="#9a5430" d="M0 0h220v200H0z"/><path fill="#f2c88e" d="M20 70c20 6 36 14 46 34 14 26 46 36 90 22v40H10z"/><path fill="#fff3df" d="M18 68c18 2 34 8 42 22-14 12-30 10-40 6z"/><path fill="#b76a41" d="M56 24c20 0 34 12 42 28-20-8-44-10-66-4z"/></g><path fill="#6b351b" d="M78 84c34-8 66 2 84 22-20 24-56 30-78 10-8-8-10-22-6-32z"/><path stroke="#b76a41" stroke-width="3.4" fill="none" stroke-linecap="round" d="M96 90q30 2 50 18M94 102q26 4 42 14M98 114q16 4 26 8"/><path fill="none" stroke="#fff3df" stroke-width="7" stroke-linecap="round" d="M34 52q26 -8 54 8"/><circle cx="46" cy="64" r="6" fill="#1b120c"/><circle cx="44" cy="62" r="1.9" fill="#fff"/><path fill="#3a2a20" d="M27 60L-4 72q18 4 31 2z"/></g>'''
vx,vy=760,438
rows=''
for k in range(-11,12):
    if k%2==0:
        a=vx+k*130; b=vx+(k+1)*130; f=3.4
        rows+=f'M{vx+k*9} {vy}L{n(vx+k*9+(a-vx)*f*.36)} 720H{n(vx+(k+1)*9+(b-vx)*f*.36)}L{vx+(k+1)*9} {vy}z'
heads=''
import random; random.seed(3)
for i in range(46):
    x=random.uniform(0,1600); y=random.uniform(640,720); s=random.uniform(.9,1.5)
    heads+=f'M{n(x)} {n(y+70)}q-4 -40 2 {n(-70)}'
ears=''
random.seed(3)
for i in range(46):
    x=random.uniform(0,1600); y=random.uniform(640,720); s=random.uniform(.9,1.5)
    for j in range(5): ears+=f'M{n(x+2)} {n(y-j*8*s+6)}q{n(-9*s)} {n(-2*s)} {n(-7*s)} {n(-11*s)}q{n(8*s)} {n(2*s)} {n(7*s)} {n(11*s)}zM{n(x+2)} {n(y-j*8*s+6)}q{n(9*s)} {n(-2*s)} {n(7*s)} {n(-11*s)}q{n(-8*s)} {n(2*s)} {n(-7*s)} {n(11*s)}z'
HERO=f'''<svg viewBox="0 0 1600 700" preserveAspectRatio="xMaxYMax slice" aria-hidden="true" focusable="false"><path fill="#2f70a8" d="M0 250C300 210 620 250 900 226S1400 190 1600 214V700H0z"/><path fill="#3475ac" d="M0 330C260 300 520 330 860 308S1380 290 1600 300V700H0z"/><circle cx="1318" cy="262" r="172" fill="#ffd877"/><path fill="#1f5a52" d="M0 420C160 372 320 366 500 392S820 420 980 392 1330 350 1600 384V470H0z"/><path fill="#2c6a4a" d="M0 444C300 418 560 424 800 430S1300 416 1600 424V480H0z"/><g transform="translate(330 0)"><path fill="#b93f2a" d="M560 432v-34l20 -16 20 16v34z"/><path fill="#8e2c1c" d="M600 432v-34l36 0v34z"/><path fill="#fdf1da" d="M554 400l26 -22 26 22h34l-12 -14h-38l-10 -9 -30 24zM574 432v-18h12v18z"/><path fill="#dfe9f2" d="M646 432v-50a9 9 0 0 1 18 0v50z"/></g><path fill="#f3a73b" d="M0 440C300 430 700 438 1600 430V700H0z"/><path fill="#ffc94d" d="{rows}"/><path stroke="#c9801f" stroke-width="3" fill="none" d="{heads}"/><path fill="#fddf95" d="{ears}"/><path fill="#6b4a30" d="M1236 420h62v290h-62z"/><path fill="#8a6343" d="M1236 420h22v290h-22zM1228 408h78v18h-78z"/><path fill="#6b4a30" d="M0 0"/><path fill="#7b5638" d="M1298 490L1600 470v26L1298 518zM1298 594L1600 590v26L1298 622z" opacity=".95"/><g transform="translate(1166 160) scale(1.4)">{WREN}</g></svg>'''
I={ # tile icons: drawn, two tone
'pay':'<rect x="4" y="9" width="32" height="22" rx="3" fill="#17406d"/><path fill="#ffc94d" d="M4 14h32v5H4z"/><path fill="#fff" d="M9 24h9v3H9z"/>',
'permit':'<path fill="#17406d" d="M8 4h17l8 8v24H8z"/><path fill="#ffc94d" d="M25 4v8h8z"/><path stroke="#fff" stroke-width="2.6" stroke-linecap="round" fill="none" d="M14 19h12M14 25h12"/>',
'trash':'<path fill="#2c6a4a" d="M9 13h22l-2 23H11z"/><path fill="#17406d" d="M6 8h28v5H6zM15 4h10v4H15z"/><path stroke="#fff" stroke-width="2.4" d="M16 18v13M24 18v13"/>',
'park':'<path fill="#2c6a4a" d="M20 3l12 17h-6l8 11H6l8-11H8z"/><path fill="#8a6343" d="M18 31h4v6h-4z"/>',
'dog':'<path fill="#9a5430" d="M8 14l5-8 5 5h8l5 4v7l-7 2-3 5H11z"/><circle cx="21" cy="16" r="2" fill="#fff"/><path fill="#17406d" d="M9 28h15v6H9z"/><circle cx="17" cy="31" r="2" fill="#ffc94d"/>',
'water':'<path fill="#2a6ba3" d="M20 3c8 11 12 16 12 22a12 12 0 0 1-24 0C8 19 12 14 20 3z"/><path fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" d="M14 25a6 6 0 0 0 5 6"/>',
'vote':'<path fill="#17406d" d="M4 20h32v16H4z"/><path fill="#ffc94d" d="M12 4h16v18H12z"/><path stroke="#17406d" stroke-width="3" fill="none" d="M16 12l3 3 6-7"/><path stroke="#fff" stroke-width="2.6" d="M9 23h22"/>',
'report':'<path fill="#9c2415" d="M20 4l17 30H3z"/><path stroke="#fff" stroke-width="3.4" stroke-linecap="round" d="M20 15v9"/><circle cx="20" cy="29" r="2" fill="#fff"/>'}
VISIT='''<svg viewBox="0 0 560 360" aria-hidden="true" focusable="false"><path fill="#bcdcf0" d="M0 0h560v360H0z"/><circle cx="420" cy="84" r="40" fill="#fff6e2"/><path fill="#6ea9a0" d="M0 190C100 140 220 150 320 176S480 150 560 170v190H0z"/><path fill="#2c6a4a" d="M0 236c140-30 320-24 560-6v130H0z"/><path fill="#2a6ba3" d="M250 232c-30 30 60 40 40 70s-120 30-150 58h230c30-30 60-44 30-72s-90-30-70-56z"/><path stroke="#bcdcf0" stroke-width="3" stroke-linecap="round" d="M270 270h40M250 310h60M220 336h50"/><path fill="#8a6343" d="M150 246c60-46 200-46 270 0v12c-70-44-210-44-270 0z"/><path stroke="#6b4a30" stroke-width="6" d="M170 240v-34M220 222v-34M285 213v-34M350 222v-34M402 240v-34"/><path stroke="#6b4a30" stroke-width="6" fill="none" d="M164 206c60-34 184-34 244 0"/><path fill="#f3a73b" d="M66 250c-30 0-34-40-12-52-6-34 46-40 50-8 28 4 24 58-4 60z"/><path fill="#6b4a30" d="M78 250h10v36H78z"/><path fill="#1f5a52" d="M486 270l-28 0 18-34h-10l18-36h-8l20-38 20 38h-8l18 36h-10l18 34z"/></svg>'''
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Town of Wrenfield demo</title>
<meta name="claude:search" content="Working demo website for Wrenfield, an invented town, made by Townsfolk to show what a public website can do. Visitors search for a service, read plain language service pages, filter council meetings and open agendas, fill in a report a problem form and a permit form with steps, and nothing is sent. Lake blue and wheat gold, with a small wren on a fence post.">
<meta name="description" content="A demo website for an invented town, by Townsfolk."><meta name="robots" content="noindex"><link rel="icon" href="icon.svg" type="image/svg+xml"><style>{open(B+'demo.css').read()}</style></head><body>
<a class="skip" href="#main">Skip to main content</a>
<aside class="who" aria-label="About this demo"><div class="w"><span>This is a demo. Wrenfield is not a real town.</span><a href="../index.html">Back to Townsfolk</a></div></aside>
<section class="alert" aria-label="Alert"><div class="w"><b>River Road is closed until noon</b><span>Use Mill Road. School buses are on time.</span><a href="#n-river">Read the update</a></div></section>
<header><div class="w"><a class="logo" href="#home"><svg width="54" height="54" viewBox="0 0 54 54" aria-hidden="true"><circle cx="27" cy="27" r="27" fill="#17406d"/><path fill="#ffc94d" d="M.9 34c16-5 36-5 52.2 0a27 27 0 0 1-52.2 0z"/><g transform="translate(10 8) scale(.175)">{WREN.replace('id="wc"','id="wd"').replace('#wc','#wd')}</g></svg><span>Wrenfield<small>Town government</small></span></a>
<nav class="m" aria-label="Main"><ul><li><a href="#services">Services</a></li><li><a href="#meetings">Meetings</a></li><li><a href="#report">Report a problem</a></li><li><a href="#visit">Visit</a></li></ul></nav></div></header>
<main id="main" tabindex="-1" style="outline:none">
<div id="v-home"><div class="hero">{HERO}<div class="w"><h1 tabindex="-1">What do you need today?</h1><div class="find"><form id="q-f" role="search"><input id="q" type="text" role="combobox" aria-label="Search town services, meetings and news" aria-expanded="false" aria-controls="sug" aria-autocomplete="list" autocomplete="off" placeholder="Try “fence” or “trash day”"><button class="btn" type="submit">Search</button></form><ul class="sug" id="sug" role="listbox" aria-label="Suggestions" hidden></ul><p id="q-s" role="status" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"></p></div><p class="pop"><a href="#s-trash">Trash day</a><a href="#s-pay">Pay a water bill</a><a href="#s-permit">Build a fence</a></p></div></div>
<section class="sec" aria-labelledby="h-s"><div class="w"><h2 id="h-s">Do it online</h2><div class="tiles" id="tiles"></div></div></section>
<section class="sec" style="padding-top:0"><div class="w three"><div class="next" id="next"></div><div><h2>Town news</h2><ul class="list" id="news"></ul></div><div><h2>Coming up</h2><ul class="list" id="events"></ul></div></div></section>
<section class="sec visit" aria-labelledby="h-v" id="visit-s"><div class="w"><div style="display:grid;gap:16px;justify-items:start"><h2 id="h-v">Stay for the river, come back for the pie</h2><p>A two mile river walk, a Saturday market and a main street you can cross in five minutes. The trail from the Mill Road lot is paved and level.</p><a class="btn b" href="#visit">Plan a day in Wrenfield</a></div>{VISIT}</div></section></div>
<div id="v-page" hidden></div>
<noscript><p class="w" style="padding-block:40px">This demo needs JavaScript. Please write to {MAIL} and we will send you a tour.</p></noscript></main>
<footer><div class="w"><div><h2>Town Hall</h2><p>12 Oak Street, Wrenfield<br>Monday to Friday, 8:00 AM to 4:30 PM<br>Phone: 555-0142</p></div><div><h2>Need help with this site?</h2><p>Call 555-0142 and a person will do it with you. We can also send any page in large print.</p></div><div><h2>About this demo</h2><p>Every name, date and number here is made up. <a href="../index.html">Townsfolk</a> built it to show how we think.</p></div></div></footer>
<script>
{open(B+'demo.js').read().replace('/*ICONS*/',json.dumps(I))}
</script></body></html>'''
open(O+'demo/index.html','w').write(page); shutil.copy(O+'icon.svg',O+'demo/icon.svg')
open(O+'demo/icon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><circle cx="27" cy="27" r="27" fill="#17406d"/><path fill="#ffc94d" d="M.9 34c16-5 36-5 52.2 0a27 27 0 0 1-52.2 0z"/><g transform="translate(10 8) scale(.175)">{WREN}</g></svg>')
print('demo',len(page))
