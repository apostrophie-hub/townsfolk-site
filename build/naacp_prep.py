"""Prepares the pictures and fonts for the NAACP North Carolina case study. Inputs: /home/claude/n (recovered from the client files)."""
import cv2, numpy as np, re, io, subprocess, shutil
from PIL import Image, ImageOps
FB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'; N='/home/claude/n/'; O='/home/claude/site/work/naacp-north-carolina/'; I=O+'img/'
def save(a,fn,q=84): Image.fromarray(a).save(I+fn,quality=q,method=6); print(fn,a.shape)
# ---- the cover photograph: the stored copy, sharpened with the detail that survives in the portfolio mockup
b=cv2.imread(N+'indd/k1a9.jpg',0); b=b[:400]                       # the last rows of the stored copy are missing
H,W=b.shape; S=2.6; w,h=round(W*S),round(H*S); B=cv2.resize(b,(w,h),interpolation=cv2.INTER_LANCZOS4)
f=cv2.cvtColor(cv2.imread(N+'flat.png'),cv2.COLOR_BGR2GRAY); p=f[868:1915,6:1700]
sift=cv2.SIFT_create(6000); k1,d1=sift.detectAndCompute(p,None); k2,d2=sift.detectAndCompute(B,None)
m=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,k=2) if x.distance<.72*y.distance]
M,ok=cv2.findHomography(np.float32([k1[x.queryIdx].pt for x in m]),np.float32([k2[x.trainIdx].pt for x in m]),cv2.RANSAC,4); print('match',len(m),int(ok.sum()))
A=cv2.warpPerspective(p,M,(w,h)); cov=cv2.warpPerspective(np.full(p.shape,255,np.uint8),M,(w,h)); cov=cv2.erode(cov,np.ones((25,25)))
# match tone, then use the mockup only where it is the sharper of the two
def loc(g,s): return cv2.GaussianBlur(g.astype(np.float32),(0,0),s)
ma,mb=loc(A,24),loc(B,24); sa=np.sqrt(np.maximum(loc((A-ma)**2,24),9)); sb=np.sqrt(np.maximum(loc((B-mb)**2,24),9)); A2=(A-ma)/sa*sb+mb
ea=loc(np.abs(cv2.Laplacian(A2,cv2.CV_32F)),22); eb=loc(np.abs(cv2.Laplacian(B.astype(np.float32),cv2.CV_32F)),22)
al=np.clip((ea/eb-1.0)*3,0,1)*(cov/255.); al=loc(al,16); al[:, :]=np.clip(al,0,.85)
X=A2*al+B*(1-al); X=X+(X-loc(X,1.6))*.55; rng=np.random.default_rng(7); g=loc(rng.normal(0,1,(h,w)),.7); X=X+g/g.std()*3.2
X=np.clip(X,0,255).astype(np.uint8); cv2.imwrite(N+'march.png',X); save(X,'march.webp',80)
# ---- the website photograph: take the old lettering off, so that live type can sit on it
c=Image.open(N+'port/hero-005.jpg').convert('RGB') if False else None
c=cv2.imread(N+'port/i4-001.jpg'); g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY); H,W=g.shape
boxes=[(478,420,1102,492,236),(128,512,1462,552,196),(652,570,930,668,214)]     # heading, line, button (x0,y0,x1,y1,level)
mk=np.zeros_like(g)
for x0,y0,x1,y1,l in boxes:
    r=(g[y0:y1,x0:x1]>l).astype(np.uint8)*255
    mk[y0:y1,x0:x1]=cv2.dilate(r,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)) if l!=196 else np.ones((5,5),np.uint8))
r=cv2.inpaint(g,mk,4,cv2.INPAINT_TELEA).astype(np.float32)
# give the filled areas the grain and contrast of the crowd around them
t=np.roll(g.astype(np.float32),(262,37),(0,1)); hi=t-cv2.GaussianBlur(t,(0,0),7); a=cv2.GaussianBlur(mk.astype(np.float32)/255,(0,0),1.2); r=r+hi*a*.85
r=np.clip(r,0,255).astype(np.uint8); cv2.imwrite(N+'crowd0.png',r)
B=cv2.resize(r,None,fx=1.25,fy=1.25,interpolation=cv2.INTER_LANCZOS4).astype(np.float32); B=B+(B-loc(B,1.2))*.35; B=np.clip(B,0,255).astype(np.uint8); cv2.imwrite(N+'crowd.png',B); save(B,'crowd.webp',72)
# ---- the seal in one color, as a vector
s=np.array(Image.open(N+'port/i2-000.png').convert('L')); al=np.array(Image.open(N+'port/i2-001.png').convert('L')); s=255-((255-s.astype(np.float32))*(al/255.))
u=cv2.resize(s,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC); u=cv2.GaussianBlur(u,(0,0),3.2); bw=(u<128).astype(np.uint8)*255
cs,hi=cv2.findContours(bw,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); d=[]
for c_ in cs:
    if cv2.contourArea(c_)<60: continue
    c_=cv2.approxPolyDP(c_,1.15,True)[:,0,:]/8*2.5
    if len(c_)<3: continue
    d.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in c_)+'z')
open(N+'seal.txt','w').write(''.join(d)); print('seal',len(d),len(''.join(d)))
# ---- the founders: eight portraits from the grid in the 2018 file, the seal goes back in as a vector
k=np.array(Image.open(N+'indd/k0a9.jpg').convert('L'))
g2=k.astype(np.float32); row=(g2[:, :].mean(1)>243); col=(g2.mean(0)>243); print('rows',np.flatnonzero(np.diff(row.astype(int))),'cols',np.flatnonzero(np.diff(col.astype(int))))
cells=[(2,115),(122,355),(362,475)]; K=np.array(Image.open(N+'indd/k0a9.jpg').convert('RGB')); n=0
for r_ in range(3):
    for q in range(3):
        if r_==q==1: continue
        (y0,y1),(x0,x1)=cells[r_],cells[q]; e=3 if (r_,q)==(2,1) else 1; x0+=(8 if (r_,q)==(2,1) else 0); x1-=(6 if (r_,q)==(2,1) else 0)
        p=K[y0+e:y1-1,x0+1:x1-1]; p=cv2.resize(p,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_LANCZOS4).astype(np.float32); p=p+(p-cv2.GaussianBlur(p,(0,0),1.5))*.4
        Image.fromarray(np.clip(p,0,255).astype(np.uint8)).save(I+f'f{n}.webp',quality=80,method=6); n+=1
hall=np.array(Image.open(N+'indd/T67f.png').convert('L'))[:250]; hall=cv2.resize(hall,None,fx=2.2,fy=2.2,interpolation=cv2.INTER_LANCZOS4); save(hall,'hall.webp',78)
# ---- the 2017 cover in layers, and a few of its pages
s=open(N+'b1.svg').read(); i=s.index('</defs>')+7; hd,body,ft=s[:i],s[i:s.rindex('</svg>')],'</svg>'
def kids(b):
    o=[];d=0;st=None
    for m in re.finditer(r'<(/?)(\w+)[^>]*?(/?)>',b):
        if m[1]: d-=1; 
        if d==0 and not m[1]: st=m.start()
        if not m[1] and not m[3]: d+=1
        if d==0 and (m[1] or m[3]): o.append(b[st:m.end()])
    return o
L={k:[] for k in ('band','map','quote','top','dates','names','seal')}
for k_ in kids(body):
    y=re.search(r'glyph-(\d)-\d+" x="[\d.]+" y="([\d.]+)',k_)
    if 'source-5"' in k_: L['band'].append(k_)
    elif y: g_=y[1]; L['quote' if g_=='5' else 'names' if g_ in '23' else 'dates' if g_=='4' else 'top'].append(k_)
    elif 'source-7"' in k_: L['seal'].append(k_)
    elif 'mask-1' in k_ or re.search(r'source-(2|3|4|5)\d"',k_): L['map'].append(k_)
    elif 'rgb(100%, 100%, 100%)' in k_: L['seal'].append(k_)
    else: L['top'].append(k_)
for k_,v in L.items():
    open(N+f'L_{k_}.svg','w').write(hd+''.join(v)+ft); subprocess.run(['rsvg-convert','-w','1700',N+f'L_{k_}.svg','-o',N+f'L_{k_}.png'],check=True); im=Image.open(N+f'L_{k_}.png').convert('RGBA'); print(k_,len(v),im.getbbox())
    if k_!='band': bb=im.getbbox(); c_=im.crop(bb); c_.resize((round(c_.width*.62),round(c_.height*.62)),3).save(I+f'a-{k_}.webp',quality=80,method=6); open(N+f'L_{k_}.box','w').write(','.join(map(str,bb)))

# ---- 2017 pages and the mockup photograph
U='/mnt/user-data/uploads/598f20b6-2017_Humanitarian_Program_3-28_28pgs._7927987074876709737.pdf'
subprocess.run(['pdftoppm','-r','120','-png',U,N+'q'],check=True)
half={'b-founders':(2,0),'b-letter':(2,1),'b-honoree':(4,0),'b-past':(4,1),'b-program':(5,0),'b-award':(5,1),'b-year':(12,0),'b-year2':(12,1)}
subprocess.run(['pdftoppm','-r','120','-f','1','-l','1','-png',U,N+'q1'],check=True)
Image.open(N+'q-01.png').convert('RGB').resize((560,725),3).save(I+'b-cover.webp',quality=76,method=6)
for n_,(p_,h_) in half.items():
    im=Image.open(N+f'q-{p_:02d}.png').convert('RGB'); w2=im.width//2; im=im.crop((h_*w2,0,(h_+1)*w2,im.height)); im=im.resize((560,round(im.height*560/im.width)),3); im.save(I+n_+'.webp',quality=72,method=6)
mk_=Image.open('/home/claude/n/port/h-06.png').convert('RGB').resize((2000,1125),3); mk_.save(I+'mock.webp',quality=80,method=6)

# ---- the typeface in the 2018 file: Montserrat, cut down to the letters that the page needs
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
G_='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/'; f_=TTFont(G_+'Montserrat[wght].ttf')
o_=subset.Options(); o_.layout_features=['kern','liga','mark','mkmk','ccmp','locl','tnum','lnum']; o_.name_IDs=['*']; o_.notdef_outline=True; o_.glyph_names=False
sb=subset.Subsetter(o_); sb.populate(unicodes=list(range(32,127))+[0xa0,0xb7,0xe9,0xd7,0x2013,0x2018,0x2019,0x201c,0x201d,0x2022,0x2026]); sb.subset(f_)
f_=instancer.instantiateVariableFont(f_,{'wght':(200,800)}); f_.flavor='woff'; f_.save(O+'fonts/montserrat.woff'); shutil.copy(G_+'OFL.txt',O+'fonts/OFL-Montserrat.txt')
g_=TTFont(O+'fonts/montserrat.woff'); print('font',g_.getGlyphOrder()[:2],[k for k in g_.getGlyphOrder() if not g_['gvar'].variations.get(k)][:8])

z_=cv2.imread(N+'march.png',0); z_=z_[232:232+420,548:548+420]; z_=cv2.resize(z_,(900,900),interpolation=cv2.INTER_LANCZOS4); save(z_,'pennant.webp',78)
