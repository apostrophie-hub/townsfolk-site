"""Two covers cut as block prints, in color plates. Nothing here is traced from another artist's work."""
import sys
from march import *
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
NIGHT,PAPER,HAND,LILAC,INDIGO,PEACH=[hx(c) for c in('#15142b','#eaecf5','#f0743a','#c9cdea','#33336a','#ffd3b8')]
def sheet(w,h): s=Sheet(w,h); s.paint=np.zeros((h,w,3),np.float32); s.paint[:]=PAPER; return s
def flat(s,m,col): A=(m.astype(np.float32)/255)[...,None]; s.paint=s.paint*(1-A)+A*np.array(col,np.float32); s.cov=np.maximum(s.cov,m)
def rrect(x0,y0,x1,y1,r): 
    P=[]
    for cx,cy,a in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)): P+= [(cx+r*math.cos(math.radians(a+t)),cy+r*math.sin(math.radians(a+t))) for t in range(0,91,10)]
    return np.array(P)
def out(s,fn,alpha=True):
    I=np.clip(s.ink,0,1)[...,None]; rgb=s.paint*(1-I)+np.array(NIGHT,np.float32)*I; a=np.maximum(s.cov.astype(np.float32),s.ink*255) if alpha else np.full(s.ink.shape,255.); im=np.dstack([rgb,a]).clip(0,255).astype(np.uint8); Image.fromarray(im,'RGBA').save(fn); return im
BR=[.98,.30]
def scene(W,H,wins,who,board,seat):
    """wins: (x0,x1,y0,y1) of the windows. who: (x,y,k) of the head. board: (x,y,w,h,rot). seat: top of the seat backs"""
    s=sheet(W,H); u=.8 if W>2000 else H/1500
    # the wall of the bus, with window holes
    m=np.full((H,W),255,np.uint8)
    for x0,x1,y0,y1 in wins: cv2.fillPoly(m,[np.round(rrect(x0,y0,x1,y1,46*u)*16).astype(np.int32)],0,cv2.LINE_AA,4)
    s.cur=INDIGO; s.add(m,r=26*u,pitch=15*u,ang=90,bend=.8,t0=.34,gain=1.0,mx=.5,gap=0,edge=5); s.cov=m.copy(); s.ink*=m/255.
    yb=max(w[3] for w in wins); yt=min(w[2] for w in wins)
    for x0,x1,y0,y1 in wins:   # window frames
        s.cur=LILAC; f=s.mask([rrect(x0-22*u,y0-22*u,x1+22*u,y1+22*u,62*u)]); h_=s.mask([rrect(x0,y0,x1,y1,46*u)]); s.add(cv2.subtract(f,h_),r=12*u,pitch=8*u,ang=45,t0=.18,gap=4); s.cov=np.maximum(s.cov,cv2.subtract(f,h_)); s.ink*=1-h_/255.; s.cov=cv2.subtract(s.cov,h_)
    # rail and straps
    s.cur=HAND; s.add(s.mask([caps((-40,yt-92*u),(W+40,yt-92*u),15*u,15*u,3)]),r=13*u,pitch=9*u,ang=90,t0=.2,gap=6)
    for x in np.arange(150*u,W,330*u):
        s.cur=LILAC; s.add(s.mask([[(x-9*u,yt-84*u),(x+9*u,yt-84*u),(x+12*u,yt+60*u),(x-12*u,yt+60*u)]]),r=8*u,pitch=8*u,ang=0,t0=.1,gap=4); t=np.linspace(0,2*math.pi,33)[:-1]; R=lambda q:s.mask([[(x+q*math.cos(a),yt+(60+46)*u+q*1.06*math.sin(a)) for a in t]]); s.cur=LILAC; s.add(cv2.subtract(R(52*u),R(34*u)),r=9*u,pitch=8*u,ang=70,t0=.1,gap=4); hole=R(30*u)
    # seat backs
    for x0 in np.arange(-260*u,W,560*u):
        s.cur=INDIGO; s.add(s.mask([rrect(x0,seat,x0+520*u,H+200,74*u)]),r=64*u,pitch=15*u,ang=84,bend=.9,t0=.26,mx=.6,gap=9); s.cur=LILAC; s.add(s.mask([rrect(x0+10*u,seat-16*u,x0+510*u,seat+26*u,20*u)]),r=16*u,pitch=9*u,ang=90,t0=.1,gap=7)
    x,y,k=who
    s.cur=LILAC; coat(s,(x,y),k,ang=64,kind='lapel',tone=.10,wide=1.05)
    s.cur=PEACH; CR=s.paint.copy(); head(s,(x,y),k,'b','bun',tone=.16)
    # headwrap in the second color
    U=lambda q:T(q,np.array([x,y],float),k); s.cur=HAND
    s.add(s.mask([U(spl([(.655,.075),(.735,.185),(.70,.265),(.52,.31),(.41,.41),(.30,.58),(.12,.64),(-.05,.50),(-.09,.18),(.02,-.10),(.25,-.22),(.50,-.14)]))]),r=k*.24,pitch=k*.05,ang=34,bend=.8,t0=.10,mx=.84,gap=k*.026)
    s.add(s.mask([U(spl([(-.02,.30),(-.18,.14),(-.36,.12),(-.40,.30),(-.26,.42),(-.36,.58),(-.22,.68),(-.06,.52)]))]),r=k*.12,pitch=k*.045,ang=70,bend=.9,t0=.10,mx=.84,gap=k*.026)
    for q,w in(([(.66,.11),(.38,.20),(.06,.50)],.022),([(.54,-.09),(.26,.02),(-.01,.30)],.022)): s.cut(U(q),k*w)
    e=U([(.385,.735)])[0]; t=np.linspace(0,2*math.pi,25)[:-1]; s.cur=HAND; s.add(s.mask([[(e[0]+k*.075*math.cos(a),e[1]+k*.10*math.sin(a)) for a in t]]),r=k*.05,pitch=k*.03,ang=90,t0=.1,gap=k*.012); s.ink*=1-s.mask([[(e[0]+k*.042*math.cos(a),e[1]+k*.064*math.sin(a)) for a in t]])/255.*0
    # the sign that she paints
    bx,by,bw,bh,ro=board; R=math.radians(ro); C=np.array([bx,by],float); Q=T([(-bw/2,-bh/2),(bw/2,-bh/2),(bw/2,bh/2),(-bw/2,bh/2)],C,1,1,R); s.cur=PAPER; mk=s.mask([Q]); s.add(mk,style='solid',gap=k*.03,r=4); In=s.mask([T([(-bw/2+k*.025,-bh/2+k*.025),(bw/2-k*.025,-bh/2+k*.025),(bw/2-k*.025,bh/2-k*.025),(-bw/2+k*.025,bh/2-k*.025)],C,1,1,R)]); s.ink*=1-In/255.
    W0,H0=int(bw),int(bh); loc=np.zeros((H0,W0),np.uint8); a=word('HOPE',bh*.66,bw*.86); yy=int((H0-a.shape[0])/2); xx=int((W0-a.shape[1])/2); loc[yy:yy+a.shape[0],xx:xx+a.shape[1]]=a; cutx=xx+int(a.shape[1]*.80)
    M=cv2.getRotationMatrix2D((W0/2,H0/2),-ro,1); M[:,2]+=C-[W0/2,H0/2]; L=cv2.warpAffine(loc,M,(W,H),flags=cv2.INTER_LINEAR); L=(np.clip((L/255.+s.F*.07-.5)*4+.5,0,1)*(L>6)*255).astype(np.uint8); A=(L/255.)[...,None]; s.paint=s.paint*(1-A)+A*np.array(HAND,np.float32)
    tip=T([(-bw/2+xx+a.shape[1]*1.005,-bh/2+yy+a.shape[0]*.93)],C,1,1,R)[0]
    # brush and arm
    d=np.array([.80,-.86]); d/=np.linalg.norm(d); d=np.array([.10,-.995]); h=tip+d*k*BR[0]; n=np.array([-d[1],d[0]])
    s.cur=LILAC; s.add(s.mask([caps(tip+d*k*.16,tip+d*k*(BR[0]+.42),k*.026,k*.017,4)]),r=k*.02,pitch=k*.03,ang=20,t0=.1,gap=k*.014); s.cur=HAND; s.add(s.mask([spl([tip,tip+d*k*.07+n*k*.045,tip+d*k*.17+n*k*.038,tip+d*k*.17-n*k*.038,tip+d*k*.07-n*k*.045])]),r=k*.03,pitch=k*.022,ang=math.degrees(math.atan2(d[1],d[0]))+90,t0=.0,mx=.8,gap=k*.014)
    H1=(h-np.array([x,y]))/k; B=np.array([.18+(H1[0]-.18)*.50,1.62+(H1[1]-1.62)*.50+BR[1]])
    s.cur=PEACH; arm(s,(x,y),k,(.18,1.62),tuple(B),tuple(H1),ra=.23,rb=.19,rc=.10,tone=.14)
    # sleeve
    s.cur=LILAC; pa=lambda q:U([q])[0]; w_=B+(H1-B)*.42; s.add(s.mask([caps(pa((.18,1.62)),pa(B),k*.25,k*.215),caps(pa(B),pa(w_),k*.215,k*.18)]),r=k*.2,pitch=k*.05,ang=48,bend=.8,t0=.18,mx=.74,tone=.08,gap=k*.03); g=(H1-B)/np.linalg.norm(H1-B); nn=np.array([-g[1],g[0]]); s.add(s.mask([caps(pa(w_+nn*.12),pa(w_-nn*.12),k*.075,k*.075)]),r=k*.06,pitch=k*.035,ang=90,t0=.05,gap=k*.02)
    return s

SK1,SK2=hx('#c98a63'),hx('#ffd3b8')
def hands(W=3000,H=1180,ox=0,oy=0,z=1.):
    """a handshake, built from the same parts as the people"""
    s=sheet(W,H); V=lambda q:[(ox+(a-1500)*z+W/2,oy+b*z) for a,b in q]; p=15*z; g=11*z
    def limb(a,b,ra,rb,col,ang,**kw): s.cur=col; a,b=V([a,b]); s.add(s.mask([caps(a,b,ra*z,rb*z,14)]),**{**dict(r=max(ra,rb)*.95*z,pitch=p,ang=ang,bend=.9,t0=.16,gain=1.15,mx=.76,gap=g),**kw})
    def shape(P,col,ang,r,**kw): s.cur=col; s.add(s.mask([spl(V(P))]),**{**dict(r=r*z,pitch=p,ang=ang,bend=.9,t0=.16,gain=1.15,mx=.76,gap=g),**kw})
    def finger(P,R,col,nail=None,tone=0):
        s.cur=col; Q=V(P); ms=[caps(Q[i],Q[i+1],R[i]*z,R[i+1]*z,12) for i in range(len(Q)-1)]; d=np.array(Q[-1])-np.array(Q[-2]); s.add(s.mask(ms),r=R[0]*1.0*z,pitch=p*.92,ang=math.degrees(math.atan2(d[1],d[0]))+8,bend=.75,t0=.16,gain=1.2,mx=.78,gap=g,tone=tone)
        for i in range(1,len(Q)-1):
            v=np.array(Q[i+1])-np.array(Q[i-1]); v/=np.linalg.norm(v); n=np.array([-v[1],v[0]])
            for o in(-12,4,18): c=np.array(Q[i])+v*o*z; s.cut([c+n*R[i]*.62*z,c+v*7*z,c-n*R[i]*.62*z],7*z,1)
        if nail:
            v=d/np.linalg.norm(d); n=np.array([-v[1],v[0]]); c=np.array(Q[-1])+v*R[-1]*.28*z+n*nail*R[-1]*.12*z; e=R[-1]*z; N=[c-v*e*.52+n*e*.40,c+v*e*.18+n*e*.50,c+v*e*.62+n*e*.22,c+v*e*.62-n*e*.22,c+v*e*.18-n*e*.50,c-v*e*.52-n*e*.40]; m=s.mask([spl(N)]); s.ink=np.maximum(s.ink,cv2.dilate(m,np.ones((int(7*z),)*2,np.uint8))/255.); s.ink*=1-m/255.; s.cut([c-v*e*.30+n*e*.2,c+v*e*.3+n*e*.24],6*z,1)
    def sleeve(a,b,ra,rb,col,ang,bw=120):
        A,B=np.array(a,float),np.array(b,float); v=(B-A)/np.linalg.norm(B-A); n=np.array([-v[1],v[0]]); s.cur=col
        E_=B+v*62; s.add(s.mask([V([A+n*ra,A-n*ra,E_-n*rb,E_+n*rb])]),r=200*z,pitch=p,ang=ang,bend=.9,t0=.16,gain=1.15,mx=.74,gap=g)
        R_=rb+16; arc=lambda o:[B+v*(o+46*(1-t*t))+n*R_*t for t in np.linspace(-1,1,15)]; P=arc(-10)+arc(bw)[::-1]; s.add(s.mask([V(P)]),r=70*z,pitch=p*.86,ang=ang+90 if False else ang,bend=.9,t0=.02,gain=1.2,mx=.8,gap=g)
        for o in(22,bw-22): s.cut(V([tuple(B+v*(o+46*(1-t*t))+n*R_*t*.97) for t in np.linspace(-1,1,9)]),6*z,1)
    # the person on the right: sleeve, wrist, heel of the hand
    limb((3150,210),(2080,505),215,150,SK2,74,tone=.06)
    sleeve((3240,185),(2420,410),262,206,HAND,74)
    shape([(2120,360),(2190,640),(2010,800),(1800,830),(1560,780),(1420,640),(1460,480),(1660,380),(1900,340)],SK2,70,150,tone=.06)
    # the person on the left: sleeve, wrist, back of the hand
    limb((-160,250),(960,520),215,152,SK1,104,tone=.02)
    sleeve((-240,226),(600,428),268,210,LILAC,104)
    shape([(870,380),(1060,352),(1260,372),(1440,420),(1580,500),(1640,600),(1600,720),(1480,800),(1330,820),(1180,780),(1010,690),(880,660)],SK1,112,170,tone=.02)
    for q in([(1010,470),(1230,500),(1480,580)],[(1000,540),(1220,590),(1440,680)],[(1010,610),(1190,670),(1360,760)]): s.cut(V(q),10*z,1)
    # fingers of the left hand go over the right hand
    finger([(1430,792),(1560,892),(1640,948)],[64,56,50],SK1,tone=.0)
    finger([(1500,722),(1680,850),(1800,908)],[72,64,56],SK1)
    finger([(1560,632),(1780,760),(1930,816)],[78,68,60],SK1)
    finger([(1590,530),(1830,650),(2000,692)],[78,68,60],SK1,tone=.03)
    # fingertips of the right hand come round from behind
    for (a,b),(c,d),r_ in(((1120,770),(1060,700),54),((1235,826),(1172,752),58),((1352,862),(1292,786),58)): finger([(a+26,b+30),(a,b),(c,d)],[r_,r_,r_*.95],SK2,nail=1,tone=.06)
    # thumbs
    finger([(1180,372),(1390,300),(1570,300)],[86,74,60],SK1,tone=.04)
    finger([(1900,372),(1660,340),(1460,408)],[96,84,70],SK2,nail=-1,tone=.07)
    return s
def comp(im,W,H,strip=None,sun=None,bg=PAPER):
    g=np.zeros((H,W,3),np.float32); g[:]=bg; yy,xx=np.mgrid[0:H,0:W]
    if sun: g=g*(1-(q:=np.clip(sun[2]-np.hypot(xx-sun[0],yy-sun[1]),0,1)[...,None]))+q*np.array(HAND,np.float32)
    if strip is not None:
        h,y,x=strip; m=cv2.resize(255-cv2.imread('march.png',0),(round(h*6400/1500),h),interpolation=cv2.INTER_AREA); m=np.hstack([m,m,m])[:,x:x+W]; M=np.zeros((H,W),np.float32); M[y:y+h]=m/255.; M=M[...,None]; g=g*(1-M)+np.array(INDIGO,np.float32)*M
    a=im[...,3:].astype(np.float32)/255; return (g*(1-a)+im[...,:3]*a).clip(0,255).astype(np.uint8)
WIDE=dict(W=2880,H=1240,wins=[(-140,430,186,748),(530,1270,186,748),(1370,3060,186,748)],who=(850,226,372),board=(1848,900,560,268,-4),seat=836)
TALL=dict(W=1290,H=1500,wins=[(-420,330,190,830),(420,1500,190,830)],who=(285,290,400),board=(850,1262,560,310,-5),seat=930)
SUNW,SUNT=(2230,520,270),(1010,560,235)
if __name__=='__main__':
    w=sys.argv[1:]
    if not w or 'art' in w:
        s=scene(**WIDE); im=out(s,'art_key.png'); Image.fromarray(comp(im,2880,1240,(500,268,300),SUNW)).resize((1500,646),3).save('s1.jpg',quality=86)
        s=scene(**TALL); im=out(s,'art_key_s.png'); Image.fromarray(comp(im,1290,1500,(560,300,300),SUNT)).resize((700,814),3).save('s2.jpg',quality=86)
    if not w or 'hand' in w:
        s=hands(); im=out(s,'hand_key.png'); Image.fromarray(comp(im,3000,1180)).resize((1500,590),3).save('s3.jpg',quality=88)
