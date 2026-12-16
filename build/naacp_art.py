"""Shared drawing parts for the NAACP North Carolina work. Page size is 1700 x 2200, the flattened 2018 cover."""
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
N='/home/claude/n/'; _F={}
def _font(w):
    if w not in _F: _F[w]=instancer.instantiateVariableFont(TTFont('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'),{'wght':w})
    return _F[w]
def letters(s,cap,w,width=None,track=0):
    """list of (path, x, advance) with the baseline at 0; width stretches the spacing to an exact measure"""
    f=_font(w); gs=f.getGlyphSet(); cm=f.getBestCmap(); k=cap/700; adv=[gs[cm[ord(c)]].width*k for c in s]; from fontTools.pens.boundsPen import BoundsPen
    def bb(c): p=BoundsPen(gs); gs[cm[ord(c)]].draw(p); return p.bounds or (0,0,0,0)
    l0=bb(s[0])[0]*k; r0=adv[-1]-bb(s[-1])[2]*k
    if width is not None: track=(width+l0+r0-sum(adv))/(len(s)-1)
    x=-l0; o=[]
    for c,a in zip(s,adv):
        p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')); gs[cm[ord(c)]].draw(TransformPen(p,(k,0,0,-k,x,0))); o.append((p.getCommands(),x,a,c)); x+=a+track
    return o,x-track-r0
def line(s,x,y,cap,w,width=None,track=0,anchor='middle',split=False,fill=None):
    o,W=letters(s,cap,w,width,track); x0=x-W/2 if anchor=='middle' else x; f=f' fill="{fill}"' if fill else ''
    if split: return f'<g transform="translate({x0:.1f} {y})"{f}>'+''.join(f'<path class="lt" data-c="{i}" d="{d}"/>' for i,(d,_,_,c) in enumerate(o) if c!=' ')+'</g>'
    return f'<path transform="translate({x0:.1f} {y})"{f} d="{"".join(d for d,_,_,_ in o)}"/>'
PH=(0,858,1700,1066)                                  # where the photograph sits on the cover
def cover(img='img/march.webp',split=False,cls=True):
    c=lambda n:f' class="{n}"' if cls else ''
    return dict(
     photo=f'<g{c("ph")}><svg x="{PH[0]}" y="{PH[1]}" width="{PH[2]}" height="{PH[3]}" viewBox="0 0 1594 1000" preserveAspectRatio="xMidYMid slice"><image href="{img}" width="1594" height="1040" y="-14"/></svg></g>',
     name=f'<g{c("nm")} fill="#111">'+line('NAACP',850,402,164,700,1078,split=split)+'</g>',
     state=f'<g{c("st")} fill="#222">'+line('NORTH CAROLINA',850,474,45,300,770)+'</g>',
     r1=f'<path{c("r1")} d="M640 500H1060" stroke="#222" stroke-width="2.4"/>',
     lines=f'<g{c("ln")} fill="#333">'+line('NC NAACP STATE CONFERENCE OF BRANCHES',850,552,24,300,1012)+line('34',451,590,24,300,None,3,'start')+line('TH',501,579,11.5,400,None,2,'start')+line('HUMANITARIAN BANQUET AWARD',899,590,24,300,700)+'</g>',
     r2=f'<path{c("r2")} d="M132 627H1568" stroke="#111" stroke-width="7"/>',
     theme=f'<g{c("th")} fill="#111">'+line('EQUIPPING THE RESISTORS',850,724,46,700,1060)+'</g>',
     date=f'<g{c("dt")} fill="#222">'+line('Saturday, January 27, 2018',850,782,27,300,540)+'</g>')
def cover_svg(img='img/march.webp',cls='cv',extra=''):
    return f'<svg class="{cls}" viewBox="0 0 1700 2200" aria-hidden="true" focusable="false"{extra}><path fill="#fff" d="M0 0H1700V2200H0z"/>'+''.join(cover(img,cls=False).values())+'</svg>'
SEAL=open(N+'seal.txt').read()
def seal(fill='#111',disc='#fff',r=400):
    return f'<circle cx="502" cy="500" r="{r}" fill="{disc}"/><path fill="{fill}" fill-rule="evenodd" d="{SEAL}"/>'
BOX={k:list(map(int,open(N+f'L_{k}.box').read().split(','))) for k in ('map','quote','top','dates','names','seal')}
BAND=(0,934,1700,526)
def old(k,base='img/',ext='.webp'):
    x0,y0,x1,y1=BOX[k]; return f'<image class="o-{k}" href="{base}a-{k}{ext}" x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" preserveAspectRatio="none"/>'
if __name__=='__main__':
    import subprocess,base64
    b='data:image/png;base64,'+base64.b64encode(open(N+'march.png','rb').read()).decode()
    open(N+'cv.svg','w').write(cover_svg(b).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1)); subprocess.run(['rsvg-convert','-w','900',N+'cv.svg','-o',N+'cv.png'])
