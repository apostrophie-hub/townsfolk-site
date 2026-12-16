"""Paper, worn ink and torn edges for the Poor People's Campaign pages. All made here, no photos."""
import cv2,numpy as np,os
from PIL import Image
I='/home/claude/site/work/poor-peoples-campaign/img/'; r=np.random.default_rng(7)
def tile(n,s): 
    a=r.normal(0,1,(n,n)).astype(np.float32); k=int(s*4)|1; p=cv2.copyMakeBorder(a,k,k,k,k,cv2.BORDER_WRAP); p=cv2.GaussianBlur(p,(0,0),s)[k:-k,k:-k]; return (p-p.mean())/p.std()
def save(im,n,**k): im.save(I+n+'.webp',method=6,**k); print(n,im.size,os.path.getsize(I+n+'.webp')//1024,'KB')
# paper: fine grain, soft clouds, a few fibres. A dark layer with low alpha, so it works on any colour
N=420; g=.55*tile(N,.6)+.5*tile(N,2.2)+.45*tile(N,28); f=np.zeros((N,N),np.float32)
for _ in range(90):
    x,y=r.integers(0,N,2); a=r.uniform(0,np.pi); L=r.uniform(5,20); c=r.uniform(-.7,.7); P=np.array([[x+np.cos(a+c*t)*L*t,y+np.sin(a+c*t)*L*t] for t in np.linspace(0,1,8)])
    for dx in (-N,0,N):
        for dy in (-N,0,N): cv2.polylines(f,[np.round((P+[dx,dy])*8).astype(np.int32)],False,float(r.uniform(.4,1)),1,cv2.LINE_AA,3)
a=np.clip(.055+.030*g+.16*f,0,.34); im=Image.new('RGBA',(N,N),(70,52,34,0)); im.putalpha(Image.fromarray((np.round(a*255/4)*4).astype(np.uint8))); save(im,'paper',quality=50,alpha_quality=60)
# worn ink: mask for big type, mostly solid with specks, dry patches and wood grain
W,H=1400,700; g=r.normal(0,1,(H,W)).astype(np.float32); z=lambda s,sy=None:(lambda q:(q-q.mean())/q.std())(cv2.GaussianBlur(g,(0,0),s,sigmaY=sy or s)); big=z(60,34); sp=z(1.1); wood=z(26,.8); m=np.ones((H,W),np.float32)
m-=np.clip((sp+.55*big-2.35)*1.5,0,1); m-=np.clip((wood+.7*big-2.55)*.9,0,.8); m=np.clip(m,0,1); im=Image.new('RGBA',(W,H),(0,0,0,0)); im.putalpha(Image.fromarray((np.round(m*7)/7*255).astype(np.uint8))); save(im,'wear',lossless=True,quality=90)
# torn paper edge: mask strip, solid at the bottom
W,H=1800,36; x=np.arange(W); y=np.zeros(W)
for k,amp in ((2,4),(5,3),(11,2.4),(23,1.8),(61,1.2),(140,.9),(310,.7)): y+=amp*np.sin(2*np.pi*(k*x/W+r.random()))*r.uniform(.7,1.2)
y=14+y; yy=np.arange(H*4)[:,None]/4; m=np.clip((yy-y[None])*1.6,0,1); m=cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); im=Image.new('RGBA',(W,H),(0,0,0,0)); im.putalpha(Image.fromarray((m*255).astype(np.uint8))); save(im,'torn',quality=60,alpha_quality=70)
