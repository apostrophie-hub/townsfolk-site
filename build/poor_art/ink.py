"""Linocut engine. Shapes are drawn as masks, given a soft relief, then cut with lines that follow the form.
ink(): returns 0..1 ink. People are built from parts. All figures are invented."""
import cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
ANT=None
import subprocess
def ff(n): return subprocess.run(f"fc-match -f '%{{file}}' '{n}'",shell=True,capture_output=True,text=True).stdout
ANT=ff('Anton'); rng=np.random.default_rng(1968)
def spl(P,closed=True,n=14):
    P=np.array(P,float); N=len(P); out=[]
    R=range(N if closed else N-1)
    for i in R:
        p0,p1,p2,p3=[P[(i+k)%N] if closed else P[min(max(i+k,0),N-1)] for k in(-1,0,1,2)]
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return np.array(out)
class Sheet:
    def __init__(s,w,h): s.w,s.h=w,h; s.ink=np.zeros((h,w),np.float32); s.X,s.Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); n=rng.normal(0,1,(h//10+2,w//10+2)).astype(np.float32); s.N=cv2.resize(cv2.GaussianBlur(n,(0,0),1.1),(w,h),interpolation=cv2.INTER_CUBIC)*2; n=rng.normal(0,1,(h//3+2,w//3+2)).astype(np.float32); s.F=cv2.resize(cv2.GaussianBlur(n,(0,0),.9),(w,h),interpolation=cv2.INTER_CUBIC)*2; s.cov=np.zeros((h,w),np.uint8); s.paint=None; s.cur=(255,255,255)
    def mask(s,polys):
        m=np.zeros((s.h,s.w),np.uint8)
        for p in polys: cv2.fillPoly(m,[np.round(np.array(p)*16).astype(np.int32)],255,cv2.LINE_AA,4)
        return m
    def box(s,m,pad):
        ys,xs=np.where(m.max(1)>0)[0],np.where(m.max(0)>0)[0]
        if len(ys)==0: return None
        return max(0,ys[0]-pad),min(s.h,ys[-1]+pad+1),max(0,xs[0]-pad),min(s.w,xs[-1]+pad+1)
    def add(s,m,r=40,pitch=9,ang=90,bend=1.,light=(.75,-.65),t0=.12,gain=1.25,mx=.8,edge=3,gap=6,tone=0,style='line',relief=None):
        """m mask 0..255. r = roundness of the relief, pitch = distance between cuts, ang = direction of the cuts"""
        gap=int(gap); b=s.box(m,int(gap+r)+6)
        if b is None: return
        y0,y1,x0,x1=b; M=m[y0:y1,x0:x1]; bi=(M>127).astype(np.uint8); d=cv2.distanceTransform(cv2.copyMakeBorder(bi,1,1,1,1,cv2.BORDER_REPLICATE),cv2.DIST_L2,5)[1:-1,1:-1]
        q=np.clip(d/r,0,1); hgt=np.sqrt(np.clip(1-(1-q)**2,0,1))*r
        if relief is not None: hgt=hgt+relief[y0:y1,x0:x1]
        hgt=cv2.GaussianBlur(hgt,(0,0),max(1.2,r*.10)); gx,gy=cv2.Sobel(hgt,5,1,0,ksize=3)/8,cv2.Sobel(hgt,5,0,1,ksize=3)/8
        nz=1/np.sqrt(1+gx*gx+gy*gy); L=np.array([light[0],light[1],.45]); L=L/np.linalg.norm(L); sh=(-gx*L[0]-gy*L[1]+L[2])*nz
        sh=np.clip(sh+tone,0,1); X,Y=s.X[y0:y1,x0:x1],s.Y[y0:y1,x0:x1]; N=s.N[y0:y1,x0:x1]; F=s.F[y0:y1,x0:x1]
        a=math.radians(ang); u=X*math.cos(a)+Y*math.sin(a)+bend*hgt+N*pitch*.16
        if style=='line': tr=np.abs((u/pitch)%1-.5)*2
        elif style=='curl':
            c=pitch*1.75; tr=np.full(X.shape,9.,np.float32)
            for oy in(0,1):
                rw=np.floor(Y/c/.86/2+oy*.5)*2+(1-oy) if False else np.round((Y/(c*.86)-oy)/2)*2+oy; cy=rw*c*.86; cx=(np.round(X/c-(rw%2)*.5)+(rw%2)*.5)*c
                dx,dy=X-cx+N*2,Y-cy+N*2; rr=np.hypot(dx,dy); an=np.arctan2(dy,dx); ring=np.abs(rr-c*.30)/(c*.20); tr=np.minimum(tr,np.where(np.cos(an-1.0-N*1.5)>-.55,ring,9.))
        else: tr=np.ones_like(X)*2
        w=np.clip((sh-t0)*gain,0,mx)+F*.05; cut=np.clip((w-tr)*pitch*.5*1.0+.5,0,1) if style!='solid' else np.zeros_like(X)
        cut[w<.07]=0; cut*=np.clip((d-edge)/1.5,0,1)
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*gap+1,2*gap+1)); D=cv2.dilate(M,k).astype(np.float32)/255; A=M.astype(np.float32)/255
        I=s.ink[y0:y1,x0:x1]; I*=1-D; I+=A*(1-cut);
        if s.paint is not None and s.cur is not None:
            Pp=s.paint[y0:y1,x0:x1]; Pp*=(1-A)[...,None]; Pp+=A[...,None]*np.array(s.cur,np.float32)
        s.cov[y0:y1,x0:x1]=np.maximum(s.cov[y0:y1,x0:x1],M)
    def cut(s,pts,w0,w1=None,closed=False):
        """a single gouge stroke, thick in the middle"""
        p=spl(pts,False,10) if len(pts)>2 else np.linspace(pts[0],pts[1],24)
        L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]); q=np.linspace(0,L[-1],int(L[-1]/1.6)+3); p=np.stack([np.interp(q,L,p[:,0]),np.interp(q,L,p[:,1])],1); n=len(p); m=np.zeros((s.h,s.w),np.uint8)
        w1=w1 or .6; 
        x0,y0=np.maximum(p.min(0).astype(int)-int(w0)-4,0); x1,y1=p.max(0).astype(int)+int(w0)+5; m=np.zeros((max(1,y1-y0),max(1,x1-x0)),np.uint8)
        for i in range(n): t=i/(n-1); r=max(.5,w0*.5*(math.sin(math.pi*min(1,max(0,t)))**.6)+w1*.3); cv2.circle(m,(int((p[i][0]-x0)*16),int((p[i][1]-y0)*16)),int(r*16),255,-1,cv2.LINE_AA,4)
        yy1,xx1=min(y1,s.h),min(x1,s.w)
        if yy1<=y0 or xx1<=x0: return
        s.ink[y0:yy1,x0:xx1]*=1-m[:yy1-y0,:xx1-x0].astype(np.float32)/255
    def blot(s,pts,close=True):
        m=s.mask([spl(pts)]) ; s.ink=np.maximum(s.ink,m/255.)
    def chatter(s,amt=.5,pitch=13,ang=8,reach=60):
        """ridges that the gouge leaves in the cleared ground, close to the shapes"""
        d=cv2.distanceTransform((s.cov<127).astype(np.uint8),cv2.DIST_L2,5); a=math.radians(ang); u=s.X*math.sin(a)+s.Y*math.cos(a)+s.N*pitch*.5; tr=np.abs((u/pitch)%1-.5)*2
        den=s.N*.5+s.F*.35+np.clip(1-d/reach,0,1)*.5; on=(den>1.0-amt*.5)&(d>9); w=np.clip((den-(1.0-amt*.5))*.5,0,.2); s.ink=np.maximum(s.ink,np.clip((w-tr)*pitch*.5+.1,0,1)*on)
def T(p,o,k,fl=1,rot=0):
    p=np.array(p,float)*[fl,1]; c,q=math.cos(rot),math.sin(rot); p=p@np.array([[c,q],[-q,c]]); return p*k+o
def caps(a,b,ra,rb,n=12):
    a,b=np.array(a,float),np.array(b,float); d=b-a; t=math.atan2(d[1],d[0]); P=[]
    for i in range(n+1): w=t+math.pi/2+math.pi*i/n; P.append(a+ra*np.array([math.cos(w),math.sin(w)]))
    for i in range(n+1): w=t-math.pi/2+math.pi*i/n; P.append(b+rb*np.array([math.cos(w),math.sin(w)]))
    return np.array(P)
FACE=dict(
 a=[(.60,.05),(.735,.20),(.775,.345),(.755,.42),(.80,.50),(.872,.59),(.865,.63),(.805,.655),(.838,.70),(.812,.737),(.832,.785),(.79,.83),(.80,.895),(.735,.965),(.60,.93),(.47,.86)],
 b=[(.58,.05),(.715,.19),(.758,.33),(.742,.415),(.775,.49),(.838,.572),(.828,.615),(.782,.645),(.822,.69),(.80,.732),(.815,.775),(.77,.82),(.772,.885),(.70,.95),(.57,.91),(.45,.84)],
 s=[(.60,.05),(.735,.20),(.775,.345),(.755,.42),(.80,.50),(.868,.585),(.858,.625),(.80,.645),(.838,.672),(.835,.70),(.745,.735),(.715,.775),(.735,.82),(.80,.85),(.812,.88),(.765,.92),(.765,.985),(.70,1.04),(.57,.985),(.46,.88)],
 c=[(.58,.06),(.73,.18),(.775,.34),(.74,.44),(.765,.51),(.815,.575),(.80,.615),(.765,.65),(.795,.695),(.775,.735),(.79,.775),(.755,.82),(.75,.88),(.67,.94),(.55,.90),(.44,.83)])
BACK=[(.47,.93),(.485,1.16),(.14,1.22),(.135,.98),(.06,.80),(.005,.52),(.05,.24),(.25,.05),(.43,.0)]
def head(s,o,k,f='a',hair='short',tone=0,fl=1,rot=0,age=0):
    o=np.array(o,float); P=T(spl(FACE[f]+BACK),o,k,fl,rot); U=lambda q:T(q,o,k,fl,rot); pt=max(4.2,k*.034); g=max(3,k*.03)
    if hair=='afro': c=np.array([.30,.28]); R=[(c[0]+(.56+.035*math.sin(i*5.1)+.03*math.cos(i*3.3))*math.cos(i/26*2*math.pi),c[1]+(.52+.03*math.sin(i*4.3))*math.sin(i/26*2*math.pi)) for i in range(26)]; s.add(s.mask([U(spl(R,n=5))]),r=k*.42,pitch=pt*1.15,style='curl',t0=.34,gain=1.3,mx=.8,edge=3,gap=g)
    if hair=='long': s.add(s.mask([U(spl([(.50,-.05),(.16,.0),(-.07,.28),(-.10,.75),(-.20,1.35),(.08,1.55),(.36,1.40),(.36,.8),(.45,.35)]))]),r=k*.2,pitch=pt,ang=4,bend=.6,t0=.28,gap=g)
    if hair=='bun': s.add(s.mask([U(spl([(-.10,.14),(-.26,.20),(-.30,.38),(-.17,.52),(.02,.48),(.05,.26)]))]),r=k*.15,pitch=pt,ang=60,t0=.25,gap=g)
    if hair=='braids':
        for j in range(4): a0=np.array([.06+.085*j,.62]); s.add(s.mask([U(caps(a0,a0+[-.16+.03*j,.95+.05*(j%2)],.058,.036))]),r=k*.05,pitch=pt*1.5,ang=70,bend=.4,t0=.2,gap=max(2,g*.5))
    rel=np.zeros((s.h,s.w),np.float32)
    def bump(x,y,r,a): q=U([(x,y)])[0]; rel[:]+=a*k*np.exp(-((s.X-q[0])**2+(s.Y-q[1])**2)/(2*(r*k)**2))
    bump(.66,.47,.05,-.045); bump(.60,.60,.09,.05); bump(.52,.72,.10,-.03); bump(.80,.57,.035,.03); bump(.70,.30,.07,.02)
    s.add(s.mask([P]),r=k*.30,pitch=pt,ang=74 if fl>0 else 106,bend=.75,t0=.20+tone*0,gain=1.15,mx=.74,tone=tone,edge=2.2,gap=g,relief=rel)
    I=s.ink  # features: brow, lid, nostril, lips, ear
    def bl(q,w):
        p=U(spl(q,False,8)); 
        for i in range(len(p)-1): t=i/(len(p)-2); cv2.line(I,tuple(int(v*16) for v in p[i]),tuple(int(v*16) for v in p[i+1]),1.,max(1,int(round(w*k*(.35+.65*math.sin(math.pi*t))))),cv2.LINE_AA,4)
    def wh(q,w): s.cut(U(q),w*k,.8)
    wh([(.60,.475),(.67,.455),(.725,.475)],.030); bl([(.585,.40),(.66,.375),(.745,.40)],.034); bl([(.60,.455),(.67,.437),(.735,.462)],.022); bl([(.695,.463),(.70,.49)],.030)
    bl([(.80,.612),(.775,.60),(.765,.635)],.022); (bl([(.705,.735),(.76,.733),(.806,.737)],.018),wh([(.735,.775),(.79,.772)],.018)) if f!='s' else wh([(.745,.845),(.785,.85)],.014)
    if age: wh([(.66,.60),(.64,.68),(.655,.76)],.016); wh([(.50,.43),(.56,.45)],.012); wh([(.50,.47),(.56,.475)],.012); wh([(.60,.17),(.67,.20),(.71,.25)],.012)
    ear=spl([(.335,.46),(.40,.43),(.445,.49),(.43,.58),(.375,.67),(.335,.60)]); 
    cap=lambda q,**kw: s.add(s.mask([U(spl(q))]),**{**dict(r=k*.22,pitch=pt,ang=20,bend=.7,t0=.30,gap=max(2,g*.8)),**kw})
    if hair in('short','gray','beard','afro'): cap([(.62,.045),(.655,.16),(.60,.24),(.50,.27),(.45,.40),(.40,.46),(.32,.50),(.27,.62),(.20,.80),(.10,.86),(.03,.68),(-.015,.48),(.03,.20),(.24,.0),(.45,-.04)],style='curl',pitch=pt*.95,t0=.02 if hair=='gray' else .34,mx=1.2 if hair=='gray' else .8,gap=1 if hair=='afro' else g*.8)
    if hair in('long','bun','braids'): cap([(.63,.04),(.69,.15),(.64,.20),(.53,.30),(.46,.46),(.38,.62),(.28,.74),(.12,.84),(.01,.70),(-.03,.46),(.02,.18),(.24,-.03),(.46,-.06)],ang=-28 if fl>0 else 28,t0=.24)
    if hair=='afro': pass
    if hair=='wrap': cap([(.66,.06),(.735,.17),(.71,.26),(.52,.31),(.40,.42),(.27,.60),(.09,.62),(-.05,.46),(-.08,.18),(.02,-.12),(.26,-.26),(.52,-.16)],ang=32,t0=.12,mx=.8,pitch=pt*1.5); s.cut(U([(.66,.10),(.40,.18),(.10,.50)]),k*.022); s.cut(U([(.52,-.10),(.26,.0),(.0,.30)]),k*.022)
    if hair=='hijab': cap([(.64,.03),(.745,.17),(.72,.22),(.57,.30),(.50,.50),(.52,.80),(.66,.985),(.62,1.14),(.72,1.45),(.30,1.65),(-.22,1.55),(-.10,1.0),(-.08,.45),(.02,.12),(.26,-.06)],ang=62,t0=.14,mx=.78,pitch=pt*1.35,r=k*.3)
    if hair=='hat': cap([(.63,.16),(.60,-.10),(.48,-.24),(.16,-.24),(.04,-.08),(.0,.20)],ang=8,t0=.20); cap([(1.02,.17),(.80,.10),(.30,.09),(-.22,.17),(-.30,.25),(.0,.27),(.45,.25),(.86,.25)],r=k*.06,ang=4,t0=.2); s.cut(U([(.02,.085),(.30,.04),(.62,.06)]),k*.02)
    if hair=='cap': cap([(.71,.17),(.62,-.02),(.40,-.12),(.14,-.06),(.0,.14),(-.02,.36),(.30,.31)],ang=58,t0=.18); cap([(.66,.12),(.84,.14),(1.0,.215),(.98,.25),(.80,.235),(.62,.25)],r=k*.05,t0=.1)
    if hair=='hard': cap([(.72,.13),(.66,-.08),(.46,-.22),(.20,-.21),(.0,-.06),(-.06,.18),(.0,.24),(.40,.20)],ang=-30,t0=.02,mx=.92,pitch=pt*1.2); cap([(.64,.11),(.88,.16),(.97,.225),(.70,.225),(.20,.26),(-.07,.27),(-.06,.20),(.30,.17)],r=k*.05,t0=.05)
    if hair=='kufi': cap([(.655,.12),(.63,-.07),(.42,-.15),(.16,-.10),(.02,.06),(.0,.28),(.30,.21)],ang=90,t0=.08,pitch=pt*1.6,mx=.7); s.cut(U([(.62,.04),(.34,.02),(.04,.16)]),k*.02)
    if hair=='cowboy': cap([(.62,.10),(.62,-.16),(.48,-.30),(.34,-.22),(.18,-.30),(.04,-.10),(.02,.18)],ang=70,t0=.14); cap([(1.08,.02),(.94,.17),(.62,.20),(.10,.23),(-.24,.17),(-.38,.0),(-.28,.22),(.06,.32),(.60,.28),(.96,.24)],r=k*.06,ang=4,t0=.12)
    if hair not in('hijab','hat','wrap'):
        m=s.mask([U(ear)]); s.add(m,r=k*.05,pitch=pt*.9,ang=20,t0=.05,mx=.7,tone=tone,gap=max(1,int(g*.4)))
    if hair=='beard' or age==2: cap([(.455,.60),(.50,.72),(.62,.735),(.72,.765),(.80,.80),(.82,.90),(.74,1.02),(.58,1.03),(.44,.92),(.40,.74)],style='curl',t0=.06,mx=.85,pitch=pt*.9)
def coat(s,o,k,fl=1,ang=80,wide=1.,tone=0,kind='lapel',pitch=None,bend=.9):
    U=lambda q:T(np.array(q,float)*[wide,1],np.array(o,float),k,fl); pt=pitch or max(5,k*.05); g=max(3,int(k*.035))
    s.add(s.mask([U(spl([(.12,.99),(-.16,1.10),(-.46,1.32),(-.62,1.85),(-.68,2.9),(-.72,6.5),(1.22,6.5),(1.16,3.2),(1.08,2.1),(.95,1.55),(.74,1.20),(.50,1.05),(.30,1.12)]))]),r=k*.55,pitch=pt,ang=ang,bend=bend,t0=.22,gain=1.1,mx=.72,tone=tone,gap=g)
    kw=dict(r=k*.10,pitch=pt*.9,bend=.6,t0=.16,mx=.8,gap=g)
    if kind=='lapel': s.add(s.mask([U(spl([(.46,1.04),(.62,1.12),(.80,1.45),(.90,2.1),(.74,1.95),(.60,1.55)]))]),ang=30,**kw); s.add(s.mask([U(spl([(.40,1.05),(.24,1.10),(.22,1.32),(.46,1.75),(.80,2.35),(.66,1.8),(.50,1.4)]))]),ang=-25,**kw); s.cut(U([(.83,2.4),(.88,3.3),(.90,4.4)]),k*.022)
    if kind=='hood': s.add(s.mask([U(spl([(.52,1.03),(.40,1.18),(.10,1.16),(-.10,.92),(-.22,1.02),(-.24,1.32),(.02,1.56),(.44,1.50),(.66,1.22)]))]),ang=70,**kw); s.cut(U([(.52,1.5),(.56,1.8),(.55,2.1)]),k*.03); s.cut(U([(.64,1.45),(.70,1.75),(.70,2.0)]),k*.03)
    if kind=='stole':
        for q in([(.22,1.08),(.40,1.06),(.62,1.5),(.72,2.2),(.74,4.8),(.46,4.8),(.44,2.3),(.34,1.6)],[(.50,1.06),(.64,1.12),(.88,1.5),(1.0,2.2),(1.04,4.8),(.84,4.8),(.80,2.3),(.70,1.6)]): s.add(s.mask([U(spl(q,n=6))]),r=k*.03,pitch=pt*3,ang=90,bend=.2,t0=.0,gain=2,mx=.93,gap=g)
    if kind=='scarf': s.add(s.mask([U(spl([(.10,1.02),(.06,1.24),(.34,1.36),(.64,1.26),(.60,1.02),(.34,1.12)]))]),ang=50,**{**kw,'t0':.05}); s.add(s.mask([U(spl([(.50,1.26),(.70,1.26),(.78,1.8),(.80,2.5),(.56,2.5),(.56,1.8)]))]),ang=95,**{**kw,'t0':.05})
    if kind=='strap': 
        for q in([(.20,1.12),(.34,1.10),(.60,1.75),(.66,2.4),(.50,2.4),(.42,1.8)],): s.add(s.mask([U(spl(q,n=6))]),ang=88,**kw)
        s.cut(U([(.70,1.5),(.86,2.2),(.92,3.4)]),k*.022)
    if kind=='collar': s.add(s.mask([U(spl([(.12,1.0),(.10,1.14),(.36,1.24),(.62,1.22),(.56,1.04),(.34,1.10)]))]),ang=20,**{**kw,'t0':-.4,'gain':2}); s.cut(U([(.60,1.3),(.72,2.0),(.80,3.2)]),k*.025)
def arm(s,o,k,A,B,C,fl=1,ra=.19,rb=.155,rc=.105,ang=20,tone=0,fist=True):
    U=lambda q:T(q,np.array(o,float),k,fl); pt=max(5,k*.05); A,B,C=[np.array(q,float) for q in(A,B,C)]; g=max(3,int(k*.03))
    d=math.degrees(math.atan2(B[1]-A[1],(B[0]-A[0])*fl)); e=math.degrees(math.atan2(C[1]-B[1],(C[0]-B[0])*fl))
    if fist:
        h=(C-B)/np.linalg.norm(C-B); n=np.array([-h[1],h[0]]); c=C+h*.12; F=[c+h*(.15*math.cos(t))+n*(.135*math.sin(t)) for t in np.linspace(0,2*math.pi,12,endpoint=False)]
        s.add(s.mask([U(spl(F)),U(caps(C-h*.1,C+h*.08,.085,.085))]),r=k*.10,pitch=pt*.8,ang=e,bend=.5,t0=.12,mx=.7,tone=tone,gap=g)
        for j in(-.5,0,.5): s.cut(U([c+h*.15+n*.09*j*1.6,c+h*.03+n*.10*j*1.6]),k*.016)
    s.add(s.mask([U(caps(A,B,ra,rb)),U(caps(B,C,rb,rc))]),r=k*.17,pitch=pt,ang=e,bend=.8,t0=.2,mx=.72,tone=tone,gap=g)
def word(t,h,maxw=None):
    f=ImageFont.truetype(ANT,int(h*1.32)); b=f.getbbox(t); im=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8),0); ImageDraw.Draw(im).text((4-b[0],4-b[1]),t,font=f,fill=255); a=np.array(im)
    if maxw and a.shape[1]>maxw: a=cv2.resize(a,(int(maxw),a.shape[0]),interpolation=cv2.INTER_AREA)
    return a
def sign(s,c,w,h,lines,rot=0,inv=False,pole=None,k=100):
    """a placard. inv=True: ink ground with cut letters"""
    c=np.array(c,float); R=math.radians(rot)
    if pole is not None: s.add(s.mask([caps(c,pole,k*.045,k*.045,3)]),r=k*.05,pitch=k*.09,ang=0,t0=.3,gap=max(2,int(k*.02)))
    j=lambda:rng.uniform(-.012,.012)*w; q=[(-w/2+j(),-h/2+j()),(w/2+j(),-h/2+j()),(w/2+j(),h/2+j()),(-w/2+j(),h/2+j())]; P=T(q,c,1,1,R); m=s.mask([P]); s.add(m,style='solid',gap=max(3,int(k*.035)),r=4)
    H=h*.82/len(lines); lay=np.zeros((s.h,s.w),np.float32); W,HH=int(w),int(h); loc=np.zeros((HH,W),np.uint8)
    for i,l in enumerate(lines):
        a=word(l,H*.80,w*.86); y=int(h*.09+H*i+(H-a.shape[0])/2); x=int((w-a.shape[1])/2); y2=min(HH,y+a.shape[0]); loc[max(0,y):y2,x:x+a.shape[1]]=a[max(0,-y):y2-y]
    if not inv:
        e=max(3,int(k*.035)); v=np.zeros_like(loc); v[e:-e,e:-e]=255; loc=cv2.subtract(v,loc)
    M=cv2.getRotationMatrix2D((W/2,HH/2),-rot,1); M[:,2]+=c-[W/2,HH/2]; lay=cv2.warpAffine(loc,M,(s.w,s.h),flags=cv2.INTER_LINEAR).astype(np.float32)/255
    lay=np.clip((lay+s.F*.06-.5)*3+.5,0,1)*(lay>0.02); s.ink=s.ink*(1-lay)
def flag(s,p,k,w=1.6,h=.95,pole=None,ph=0):
    p=np.array(p,float)
    if pole is not None: s.add(s.mask([caps(p+[0,-k*.12],pole,k*.035,k*.035,3)]),style='solid',gap=2)
    xs=np.linspace(0,1,9); top=[(-x*w,.13*math.sin(x*5+ph)*x**.5) for x in xs]; bot=[(-x*w,h+.13*math.sin(x*5+ph+.5)*x**.5) for x in xs[::-1]]; P=T(np.vstack([spl(top,False,6),spl(bot,False,6)]),p,k)
    rel=np.sin((p[0]-s.X)/(k*w)*5*1.0+ph+1.2)*k*.13; s.add(s.mask([P]),r=k*.04,pitch=max(5,k*.075),ang=90,bend=1.1,t0=.30,gain=1.5,mx=.85,gap=max(3,int(k*.03)),relief=rel.astype(np.float32))
def save(s,fn,w=None,g=1.): 
    a=np.clip(s.ink,0,1); a=(a*255).astype(np.uint8)
    if w: a=cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.imwrite(fn,255-a); return a
