"""Web files from the restored originals: covers, cards, prints, the red crowd."""
import cv2,numpy as np,os,sys
from PIL import Image
S='/home/claude/sr/'; I='/home/claude/site/work/poor-peoples-campaign/img/'
def sv(a,n,w,q): 
    im=Image.fromarray(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB)); h=round(im.height*w/im.width); im=im.resize((w,h),3) if im.width!=w else im; im.save(I+n+'.webp',quality=q,method=6); print(n,im.size,os.path.getsize(I+n+'.webp')//1024,'KB')
def load(n): 
    p=S+n+'3.png'; p=p if os.path.exists(p) else S+n+'2.png'; return cv2.imread(p if os.path.exists(p) else S+n+'1.png').astype(np.float32)
R=lambda n:np.load(S+f'R_{n}.npy').astype(np.float32).mean(0)
def grain(a,s=3.2,seed=1):
    """a little paper tooth, so enlarged areas do not look like plastic"""
    r=np.random.default_rng(seed); g=r.normal(0,1,a.shape[:2]).astype(np.float32); g=.65*g/g.std()+.55*(lambda b:b/b.std())(cv2.GaussianBlur(g,(0,0),1.3)); return a+(g*s)[:,:,None]
def curve(a,lo,hi,g=1): return 255*np.clip((a-lo)/(hi-lo),0,1)**g
def crop(a,x0,y0,x1,y1): h,w=a.shape[:2]; return a[round(y0*h):round(y1*h),round(x0*w):round(x1*w)]
def warm(a,ink=(24,26,30),pap=(221,233,240)):
    """black and white photograph as ink on warm paper"""
    l=cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255; i,p=np.array(ink,np.float32),np.array(pap,np.float32); return i+(p-i)*l[:,:,None]
def covers():
    a=load('rosa'); a=curve(a,6,246); sv(grain(crop(a,.004,.006,.997,.99),3),'rosa',2400,78); sv(crop(a,.004,.006,.997,.99),'rosa-m',1440,80); sv(grain(crop(a,.27,.04,.8,1),2.6),'rosa-s',1080,74)
    a=load('mlk'); a=curve(a,30,226,1.02); sv(grain(a,3),'faces',2400,72); sv(a,'faces-m',1440,76); sv(grain(crop(a,.18,0,.80,1),2.6),'faces-s',1080,70)
    a=cv2.imread(S+'hand1.png').astype(np.float32); a=curve(crop(a,.003,0,.994,1),14,212); a=warm(a,(26,24,24),(250,252,253)); sv(a,'hand',2240,82); sv(a,'hand-m',1440,82); sv(crop(a,.13,.10,.87,1),'hand-s',1080,76)
    a=R('kids'); a=cv2.resize(a,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_LANCZOS4); a=np.clip(a+.6*(a-cv2.GaussianBlur(a,(0,0),2)),0,255); a=warm(curve(crop(a,.004,.006,.996,.994),8,238)); sv(grain(a,3),'kids',2400,72); sv(a,'kids-m',1440,78); sv(grain(crop(a,.05,.0,.88,.97),2.6),'kids-s',1080,72)
def cards():
    for n,s,bw,lo,hi in (('faces',None,0,0,255),('cartoon','cartoon',1,20,240),('valley','valley',0,6,240),('singer','singer',0,6,240),('harvest','harvest',0,18,225),('keys','keys',0,8,244),('selma','selma',0,6,244),('mule','mule',1,14,236),('kids',None,0,0,255),('king','poster',1,20,235),('barber','barber',0,6,238),('endpov','endpov',0,8,240),('signs','signs',0,8,246)):
        if s is None: im=Image.open(I+n+'-m.webp').convert('RGB'); a=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR).astype(np.float32); a=crop(a,.12,0,.88,1) if n=='faces' else a
        elif not os.path.exists(S+f'R_{s}.npy'): continue
        else: a=curve(crop(R(s),.012,.016,.988,.984),lo,hi); a=warm(a) if bw else a
        h,w=a.shape[:2]; t=4/3
        if w/h>t: c=(w-h*t)/2; a=a[:,int(c):int(w-c)]
        else: c=(h-w/t)/2; a=a[int(c):int(h-c)]
        a=cv2.resize(a,(720,540),interpolation=cv2.INTER_LANCZOS4); sv(grain(a,4),'c-'+n,720,66)
def dots(l,p=5.0,ang=45):
    """newspaper dot screen for a 0..1 light map"""
    h,w=l.shape; y,x=np.mgrid[0:h,0:w].astype(np.float32); t=np.deg2rad(ang); u=(x*np.cos(t)+y*np.sin(t))*2*np.pi/p; v=(-x*np.sin(t)+y*np.cos(t))*2*np.pi/p; c=(np.cos(u)+np.cos(v))*.25+.5; return np.clip((l-(1-c))*3.2+.5,0,1)
def duo(l,stops):
    xs=[k[0] for k in stops]; return np.stack([np.interp(l,xs,[int(k[1][j:j+2],16) for k in stops]) for j in (5,3,1)],2).astype(np.float32)
def crowd():
    a=cv2.imread(S+'crowd1.png').astype(np.float32); o=cv2.resize(cv2.imread(S+'s_banner.png')[2:-2],(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32); m=np.zeros(a.shape[:2],np.float32); m[236:458,1398:1568]=1; m=cv2.GaussianBlur(m,(0,0),5)[:,:,None]; a=a*(1-m)+np.clip(o*1.12-14,0,255)*m
    g=cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB)[:,:,0].astype(np.float32)/255; lo,hi=np.percentile(g,1.5),np.percentile(g,99.2); g=np.clip((g-lo)/(hi-lo),0,1)**1.05; g0=g; g=cv2.resize(g,(2000,round(2000*g.shape[0]/g.shape[1])),interpolation=cv2.INTER_CUBIC); g=.62*g+.38*dots(g,5.6); d=[(0,'#2d0508'),(.45,'#8f1e27'),(1,'#efb2a4')]; sv(grain(duo(g,d),3),'crowd',2000,58); h=cv2.resize(g0,(1100,round(1100*g0.shape[0]/g0.shape[1])),interpolation=cv2.INTER_AREA); h=h[:,60:1100]; h=.62*h+.38*dots(h,4.6); sv(duo(h,d),'crowd-s',1040,50)
def news(src,n,W=840,p=5.2,lo=2,hi=98,g=1.0,spot=False,box=(.012,.016,.988,.984),un=1.0,clean=None):
    """a small photograph as a newspaper print: the true picture, no invented detail, one black dot screen, and red ink where the photo is red"""
    a=cv2.imread(S+src); a=a if clean is None else clean(a); a=crop(a,*box).astype(np.float32); h,w=a.shape[:2]; t=4/3
    if w/h>t: c=(w-h*t)/2; a=a[:,round(c):round(w-c)]
    else: c=(h-w/t)/2; a=a[round(c):round(h-c)]
    a=cv2.resize(a,(W,round(W*3/4)),interpolation=cv2.INTER_CUBIC); s=W/w; a=cv2.GaussianBlur(a,(0,0),s*.28); a=a+un*(a-cv2.GaussianBlur(a,(0,0),s*1.1)); a=np.clip(a,0,255)
    l=cv2.cvtColor(a/255,cv2.COLOR_BGR2GRAY); A,B=np.percentile(l,lo),np.percentile(l,hi); l=np.clip((l-A)/(B-A),0,1)**g; red=np.zeros_like(l)
    if spot: hsv=cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); hue=np.minimum(hsv[:,:,0],180-hsv[:,:,0]); red=np.clip((14-hue)/6,0,1)*np.clip((hsv[:,:,1]-135)/60,0,1)*np.clip((hsv[:,:,2]-70)/50,0,1); red=cv2.GaussianBlur(red,(0,0),s*.5); l=np.clip(l+red*.62,0,1)
    k=dots(.06+.9*l,p,45); k=cv2.GaussianBlur(k,(0,0),.6); k=.16*(np.round(l*9)/9)+.84*k; pap=np.array([214,229,238],np.float32); ink=np.array([26,28,32],np.float32); R_=np.array([52,44,172],np.float32); o=pap[None,None]*(1-red[:,:,None])+R_*red[:,:,None]; o=o*k[:,:,None]+ink*(1-k[:,:,None]); lv=14; q=np.round(np.clip(k,0,1)*lv)/lv; r8=np.round(red*10)/10; o=(pap*(1-r8[:,:,None])+R_*r8[:,:,None])*q[:,:,None]+ink*(1-q[:,:,None]); im=Image.fromarray(cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_BGR2RGB)); im.save(I+n+'.webp',lossless=True,quality=100,method=6); z=os.path.getsize(I+n+'.webp')//1024; im.save('/tmp/q.webp',quality=40,method=6); print(n,im.size,z,'KB lossless',os.path.getsize('/tmp/q.webp')//1024,'KB lossy')
def noplay(cx,cy,r):
    """lifts the old play button off a picture"""
    def f(a):
        sys.path.insert(0,S); from words import synth
        yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; d=np.hypot(xx-cx,yy-cy); g=a.min(2).astype(np.float32); m=((np.abs(d-r)<1.9)|((d<r*.62)&(g>cv2.medianBlur(a.min(2),9)+14))).astype(np.float32); return synth(a,m,0,a.shape[0],grow=2,cg=3,P=5,it=6)[0]
    return f
def sign(a):
    """the words on this sign are known, so they are lettered again in the same place"""
    from PIL import ImageDraw,ImageFont; import subprocess
    F=subprocess.run("fc-match -f '%{file}' 'TeX Gyre Heros:bold'",shell=True,capture_output=True,text=True).stdout; k=12; b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); im=Image.fromarray(cv2.cvtColor(b,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im); H,W=b.shape[:2]
    quad=[(.168*W,.652*H),(.737*W,.680*H),(.733*W,1.01*H),(.180*W,.985*H)]; d.polygon(quad,fill=(236,234,228)); L=Image.new('RGBA',im.size,(0,0,0,0)); e=ImageDraw.Draw(L)
    for t,cx,cy,w in (('END',.462,.757,.185),('POVERTY',.452,.895,.465)): f=ImageFont.truetype(F,100); f=ImageFont.truetype(F,int(100*w*W/f.getlength(t))); e.text((cx*W,cy*H),t,font=f,fill=(30,28,30,255),anchor='mm')
    L=L.rotate(-1.6,center=(.45*W,.83*H),resample=Image.BICUBIC); im.paste(L,(0,0),L); return cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR)
def prints():
    news('s_poster.png','c-king',p=5.8,un=.8); news('s_mule.png','c-mule',p=4.9,un=.75); news('s_barber.png','c-barber',p=4.9,spot=True,un=.8,g=.8); news('s_endpov.png','c-endpov',p=5.2,un=1.1,clean=sign); news('s_signs.png','c-signs',p=5.6,spot=True,un=.8); news('s_selma.png','c-selma',p=4.9,un=.8,g=.88,clean=noplay(60,42,10)); news('s_singer.png','c-singer',p=4.9,spot=True,un=.8,g=.78,clean=noplay(58,43,9.6)); news('s_valley.png','c-valley',p=4.9,un=.6)
V='/home/claude/v4/'
def rally():
    """the march photograph (1567 x 973). It is sharp already: a clean enlargement only, no invented detail in anybody's face"""
    a=cv2.imread(V+'rally.png').astype(np.float32); b=cv2.resize(a,(2400,1490),interpolation=cv2.INTER_LANCZOS4); b=np.clip(b+.45*(b-cv2.GaussianBlur(b,(0,0),1.6)),0,255); sv(grain(warm(curve(b,4,250)),2.6),'rally',2400,74)
    m=cv2.resize(a,(1440,894),interpolation=cv2.INTER_AREA); sv(warm(curve(m,4,250)),'rally-m',1440,76); c=crop(a,.14,0,.96,1); h,w=c.shape[:2]; c=c[:,:round(h*4/3)] if w/h>4/3 else c; sv(warm(curve(cv2.resize(c,(840,630),interpolation=cv2.INTER_AREA),4,250)),'c-rally',840,78)
def painting():
    """the painting, from the photograph of the signed print (1024 x 921)"""
    p=cv2.imread(V+'p.png'); H_,W_=p.shape[:2]; hf=cv2.imread(V+'r_high.png').astype(np.float32); rm=cv2.imread(V+'r_rema.png').astype(np.float32); cu=cv2.resize(p,(W_*4,H_*4),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    f=.68*hf+.32*rm; m=np.zeros((H_*4,W_*4),np.float32); cv2.ellipse(m,(int(484*4),int(152*4)),(int(56*4),int(72*4)),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),36)[:,:,None]; g=.62*hf+.38*cu; f=f*(1-m)+g*m
    cv2.imwrite(V+'full.png',np.clip(f,0,255).astype(np.uint8)); f=curve(f,10,246)
    # covers: the top three quarters, so tall and wide screens both keep her face and hands
    c=f[8*4:738*4,2*4:(W_-2)*4]; c=cv2.resize(c,(2880,round(2880*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA); sv(grain(c,2.2),'rosa',2880,72); sv(c,'rosa-m',1600,78)
    y0,x0=70,268; w=470; c=f[y0*4:round(y0+w*1.08)*4,x0*4:(x0+w)*4]; sv(c,'rosa-s',1080,76)
    # the same cut as the old file, for the slider
    s=2.51; X,Y=3+1.5*s,1+1.3*s; w,h=381*s,221*s; c=f[round(Y*4):round((Y+h)*4),round(X*4):round((X+w)*4)]; sv(c,'rosa-cmp',1600,80); print('cmp',c.shape)
    # the whole print with its margins and signatures
    o=cv2.imread('/mnt/user-data/uploads/ec6bfcae-image.png'); k=1600/1024; q=cv2.resize(o,(1600,1439),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); q=np.clip(q+.5*(q-cv2.GaussianBlur(q,(0,0),1.3)),0,255); u=cv2.resize(cv2.imread(V+'full.png').astype(np.float32),(round(W_*k),round(H_*k)),interpolation=cv2.INTER_AREA); x,y=round(25*k),round(25*k); q[y:y+u.shape[0],x:x+u.shape[1]]=u; sv(q,'print',1600,80)
if __name__=='__main__':
    for f in sys.argv[1:]: globals()[f]()
