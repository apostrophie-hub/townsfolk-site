"""Shared builder for the case studies from our own family of companies: Garden Park, C'Real, On The Way To Winning."""
import re
exec(open('/home/claude/build/build.py').read())
PRE='../../'
def rel(h): return re.sub(r'(href|src)="(?!https?:|#|mailto:|\.\./)([^"]+)"',rf'\1="{PRE}\2"',h)
def face(name,file,w,style='normal'): return f'@font-face{{font-family:"{name}";src:url({PRE}fonts/{file}) format("woff");font-weight:{w};font-style:{style};font-display:swap}}'
def film(label,by='The film'): return f'<div class="film"><video muted loop playsinline preload="none" poster="img/film.jpg" width="1600" height="1000" data-l="film.mp4" data-s="film-s.mp4" aria-label="{label}"></video><button type="button" class="btn" hidden>Play the film</button></div>'
def facts(*r): return '<dl class="facts">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in r)+'</dl>'
CASES={'garden-park':('Garden Park Publishing','A light on in every window','The Garden Park Publishing website, with a brick house on an open book in a painted garden'),
'creal':('C’Real','Somebody here knows your usual','The C’Real corner shop, with a yellow awning and two people at the window'),
'on-the-way-to-winning':('On The Way To Winning','For everyone still on the way','The On The Way To Winning logo, black words over a sand colored W')}
def last(slug,h,p):
    more=''.join(f'<a href="../{k}/index.html"><img src="../{k}/img/card.jpg" alt="{a}" width="800" height="1000" loading="lazy"><div><h3>{n}</h3><p style="margin-top:6px">{t}</p></div></a>' for k,(n,t,a) in CASES.items() if k!=slug)
    return f'<section class="band home dark" aria-labelledby="h-last"><div class="in pair"><div><h2 id="h-last">{h}</h2><p class="lede">{p}</p><div class="btns" style="margin-top:28px"><a class="btn" href="{PRE}index.html#talk">Talk with us</a><a class="btn line" href="{PRE}index.html#work">See all of our work</a></div></div><div class="more2">{more}</div></div></section>'
def write(slug,title,desc,search,css,body,js,theme,preload='',darktop=True):
    hd=head(title,desc,search,css=open(B+'house.css').read()+css,pre=PRE)
    hd=hd.replace(f'{SITE}/img/share.jpg',f'{SITE}/work/{slug}/img/share.jpg').replace('content="#bfe3ea"',f'content="{theme}"').replace('<style>',preload+'<style>',1)
    page=hd+f'<div class="{"dark " if darktop else ""}ntop">{rel(top(slug))}</div>\n<main id="main" tabindex="-1" style="outline:none">\n{body}\n</main>{rel(foot(slug))}\n<script>{MENU}{{{open(B+"house_js.js").read()}{js}}}</script></body></html>'
    os.makedirs(O+f'work/{slug}',exist_ok=True); open(O+f'work/{slug}/index.html','w').write(page); print(slug,len(page))
