import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
from skimage.restoration import inpaint_biharmonic
F=subprocess.run("fc-match -f '%{file}' 'TeX Gyre Heros:bold'",shell=True,capture_output=True,text=True).stdout
def mask(text,W,H,x0,x1,yb,size,S=8):
    """letters drawn at 8 times the size, spaced so that they run from x0 to x1"""
    f=ImageFont.truetype(F,int(size*S)); w=f.getlength(text); tr=((x1-x0)*S-w)/(len(text)-1); im=Image.new('L',(W*S,H*S)); d=ImageDraw.Draw(im); x=x0*S
    for c in text: d.text((x,yb*S),c,font=f,fill=255,anchor='ls'); x+=f.getlength(c)+tr
    return np.asarray(im.resize((W,H),Image.BOX)).astype(np.float32)/255
def fit(o,text,xr,yr,sr):
    H,W=o.shape[:2]; g=o.min(2).astype(np.float32); hp=g-cv2.GaussianBlur(g,(0,0),4); best=(-9,)
    import itertools
    for sz in np.arange(*sr):
        for x0 in np.arange(xr[0]-2,xr[0]+2.1,1):
            for x1 in np.arange(xr[1]-2,xr[1]+2.1,1):
                for yb in np.arange(yr-1.5,yr+1.6,.5):
                    m=mask(text,W,H,x0,x1,yb,sz,4); hm=m-cv2.GaussianBlur(m,(0,0),4); s=float((hm*hp).sum()/np.sqrt((hm**2).sum()*(hp[int(yb-22):int(yb+8)]**2).sum())); 
                    if s>best[0]: best=(s,x0,x1,yb,sz)
    return best
def clean(o,m,grow=3):
    a=np.clip(m,0,1); k=cv2.dilate(a,np.ones((grow,grow),np.uint8)); hole=k>.12
    r=np.stack([inpaint_biharmonic(o[:,:,c].astype(np.float64)/255,hole) for c in range(3)],2); return (np.clip(r,0,1)*255).astype(np.uint8),hole
def synth(o,m,y0,y1,grow=3,cg=7,P=7,it=8,lum=.0):
    """remove the letters: smooth start, then repeat real brush marks from nearby (non-local patches). Colour is repaired over a wider area than light, because JPEG smears colour."""
    a=np.clip(m,0,1); hole=cv2.dilate(a,np.ones((grow,grow),np.uint8))>.12; wide=cv2.dilate(a,np.ones((cg,cg),np.uint8))>.12
    L=cv2.cvtColor(o.astype(np.float32)/255,cv2.COLOR_BGR2Lab).astype(np.float64); X=L.copy()
    X[:,:,0]=inpaint_biharmonic(L[:,:,0]/100,hole)*100
    for c in (1,2): X[:,:,c]=inpaint_biharmonic(L[:,:,c]/100,wide)*100
    X[:,:,0]=np.clip(X[:,:,0],np.percentile(L[y0:y1,:,0],3),np.percentile(L[y0:y1,:,0],99))
    r=P//2; W=np.array([1,1.6,1.6]); h,w=hole.shape; bad=cv2.dilate(wide.astype(np.uint8),np.ones((P,P),np.uint8))>0; bad[:r]=bad[-r:]=True; bad[:,:r]=bad[:,-r:]=True; bad[:max(0,y0)]=True; bad[y1:]=True
    sy,sx=np.where(~bad); near=cv2.dilate(wide.astype(np.uint8),np.ones((P,P),np.uint8))>0; qy,qx=np.where(near)
    off=[(dy,dx) for dy in range(-r,r+1) for dx in range(-r,r+1)]
    pat=lambda I,y,x: np.concatenate([(I[y+dy,x+dx]*W) for dy,dx in off],1).astype(np.float32)
    S=pat(L,sy,sx); S2=(S**2).sum(1)
    for k in range(it):
        Q=pat(X,qy,qx); nn=np.empty(len(Q),int)
        for i in range(0,len(Q),400):
            D=S2[None]-2*Q[i:i+400]@S.T; D=D+.02*((sy[None]-qy[i:i+400,None])**2+.15*(sx[None]-qx[i:i+400,None])**2)*1.0; nn[i:i+400]=D.argmin(1)
        acc=np.zeros_like(X); wt=np.zeros((h,w,1))
        for dy,dx in off:
            g=np.exp(-(dy*dy+dx*dx)/6); np.add.at(acc,(qy+dy,qx+dx),L[sy[nn]+dy,sx[nn]+dx]*g); np.add.at(wt,(qy+dy,qx+dx),g)
        N=acc/np.maximum(wt,1e-9); Y=X.copy(); Y[:,:,0][hole]=N[:,:,0][hole]; 
        for c in (1,2): Y[:,:,c][wide]=N[:,:,c][wide]
        X=Y*.75+X*.25
    f=cv2.GaussianBlur(hole.astype(np.float64),(0,0),.8)[:,:,None]
    return np.clip(cv2.cvtColor(X.astype(np.float32),cv2.COLOR_Lab2BGR)*255,0,255).astype(np.uint8),hole
