import re,html,shutil,os,json
B='/home/claude/build/'; O='/home/claude/site/'
BRAND='Townsfolk'; LEGAL='Apostrophie Ventures LLC'; MAIL='lauren@apostrophie.org'; SITE='https://townsfolk.apostrophie.org'
scene=open(B+'scene.svg').read(); scene_dusk=open(B+'scene_dusk.svg').read()
_w=json.load(open(B+'logo2.json'))
def wordmark(cls='wm'):
    return f'<svg class="{cls}" viewBox="{_w["vb"]}" aria-hidden="true" focusable="false"><path fill="var(--wm,#0f3d36)" d="{_w["ink"]}"/><path fill="var(--wa,#ff4a1c)" d="{_w["a"]}"/><path fill="var(--wb,#2f8058)" d="{_w["b"]}"/></svg>'
def _fig(cx,c): return f'<circle cx="{cx}" cy="24" r="6.6" fill="none" stroke="{c}" stroke-width="5"/><path fill="{c}" d="M{cx-10.5} 49V46.5a10.5 10.5 0 0 1 21 0V49z"/>'
FIG=_fig(20.5,'#ff4a1c')+_fig(43.5,'#ffd38a')
def mark(cls='mk',tile='var(--tile,#0f3d36)'):
    return f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="14" fill="{tile}"/>{FIG}</svg>'
ICON=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0f3d36"/>{FIG}</svg>'
def logo(): return wordmark()
SECTORS=[('towns','Towns and counties'),('schools','Schools'),('libraries','Libraries'),('museums','Museums and heritage'),('visitors','Tourism and main streets'),('agencies','Community agencies')]
def head(title,desc,search,extra='',css='',pre=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#bfe3ea">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/img/share.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}icon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}fonts/national-park.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}site.css">
{extra}<style>{css}</style>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
'''
def top(cur=''):
    L=[('index.html#who','Who we serve'),('index.html#work','Our work'),('index.html#how','How we work'),('evaluate.html','For evaluators')]
    def h(u): return u.replace('index.html#','#') if cur=='home' and u.startswith('index.html#') else u
    return f'''<header class="top"><a class="logo" href="{'#main' if cur=='home' else 'index.html'}" aria-label="{BRAND}, home">{logo()}</a>
<button class="btn line burger" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Main">{''.join(f'<a href="{h(u)}"{" aria-current=page" if cur==k else ""}>{k}</a>' for u,k in L)}<a class="btn" href="{h('index.html#talk')}">Talk with us</a></nav></header>'''
def foot(cur=''):
    h=lambda u:u.replace('index.html#','#') if cur=='home' else u
    return f'''<footer class="dark"><div class="in">
<div><a class="logo" href="{'#main' if cur=='home' else 'index.html'}" aria-label="{BRAND}, home">{logo()}</a><p style="margin-top:16px;max-width:36ch">Websites the whole town can use. For towns, schools, libraries and the groups that serve them, anywhere in the United States.</p></div>
<nav aria-label="Who we serve"><h2>We build for</h2><ul>{''.join(f'<li><a href="{k}.html">{t}</a></li>' for k,t in SECTORS)}<li><a href="work/terrance-ruth/index.html">Candidates for office</a></li><li><a href="work/naacp-north-carolina/index.html">Movements and advocacy groups</a></li></ul></nav>
<nav aria-label="Pages"><h2>On this site</h2><ul><li><a href="{h('index.html#how')}">How we work</a></li><li><a href="{h('index.html#everyone')}">Accessibility</a></li><li><a href="{h('index.html#work')}">Our work</a></li><li><a href="{h('index.html#talk')}">Talk with us</a></li></ul></nav>
<nav aria-label="For buyers"><h2>For buyers</h2><ul><li><a href="evaluate.html">Answers for evaluators</a></li><li><a href="evaluate.html#ten">Ten questions for any vendor</a></li><li><a href="capability.html">Capability statement</a></li><li><a href="evaluate.html#this-site">Accessibility of this site</a></li></ul></nav>
<div class="fine"><p>This site sets no cookies and has no trackers. The headlines are set in National Park, a typeface drawn from the carved wooden signs in our national parks. The text is set in Atkinson Hyperlegible, made by the Braille Institute for readers with low vision.</p><p>{BRAND} is the public web studio of {LEGAL}, based in metro Atlanta, Georgia. <a href="mailto:{MAIL}">Email us</a>.</p></div>
</div></footer>'''
MENU="{const b=document.querySelector('.burger'),m=document.getElementById('menu');b.onclick=()=>{const o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'Close':'Menu'};m.addEventListener('click',e=>{if(e.target.closest('a')&&m.classList.contains('open'))b.click()});addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('open')){b.click();b.focus()}})}"
