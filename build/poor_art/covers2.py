from PIL import Image
import numpy as np,os,cv2
I='/home/claude/site/work/poor-peoples-campaign/img/'
def ex(im,n,w,cols=48):
    im=im.resize((w,round(im.height*w/im.width)),3); a=np.array(im); rgb=Image.fromarray(a[...,:3]).quantize(cols,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB'); A=(np.round(a[...,3]/255*12)/12*255).astype(np.uint8); c=np.dstack([np.array(rgb),A]); c[A==0]=0
    o=Image.fromarray(c,'RGBA'); o.save(I+n+'.webp',lossless=True,quality=100,method=6); L=os.path.getsize(I+n+'.webp'); im.save('/tmp/q.webp',quality=72,alpha_quality=80,method=6); q=os.path.getsize('/tmp/q.webp')
    if q<L*.8: os.replace('/tmp/q.webp',I+n+'.webp')
    print(n,im.size,L//1024,'KB lossless',q//1024,'KB lossy')
K=Image.open('art_key.png'); ex(K,'art',2400); ex(Image.open('art_key_s.png').crop((0,0,1290,1450)),'art-s',1290)
H=Image.open('hand_key.png'); bb=H.getbbox(); print(bb); H=H.crop((0,0,3000,1120)); ex(H,'hand',2400); ex(H.crop((640,150,2360,1120)),'hand-s',1290)
a=np.load('march.npy')
def mk(A,n,w,lv):
    A=cv2.resize(A,(w,round(A.shape[0]*w/A.shape[1])),interpolation=cv2.INTER_AREA); A=np.clip((A.astype(float)-127.5)*1.5+127.5,0,255); A=(np.round(A/255*lv)/lv*255).astype(np.uint8); im=Image.new('RGBA',(A.shape[1],A.shape[0]),(0,0,0,0)); im.putalpha(Image.fromarray(A)); im.save(I+n+'.webp',lossless=True,method=6); print(n,im.size,os.path.getsize(I+n+'.webp')//1024,'KB')
mk(a,'march',4600,4); mk(a,'march-s',3000,4); mk(a,'march-l',1500,3)
for n in('tents','wagon','dome','song','house','water','bread','dove','mic'): mk(255-cv2.imread(f'b_{n}.png',0),n,1000,4)
mk(255-cv2.imread('b_bus.png',0),'bus',1600,4)
# riders at full size, and the logo with clean edges
from blocks import *
import blocks; blocks.RID.clear(); b_bus(True); mk((np.clip(np.hstack(blocks.RID),0,1)*255).astype(np.uint8),'riders',1050,4)
if 1: g=np.array(Image.open('e5-006.png').convert('L')).astype(np.float32); g=cv2.resize(g,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); g=cv2.GaussianBlur(g,(0,0),1.3); A=np.clip((137-g)/26+.5,0,1); A=(np.round(A*6)/6*255).astype(np.uint8); A=cv2.resize(A,(720,325),interpolation=cv2.INTER_AREA); im=Image.new('RGBA',(720,325),(0,0,0,0)); im.putalpha(Image.fromarray(A)); im.save(I+'logo.webp',lossless=True,method=6); print('logo',os.path.getsize(I+'logo.webp')//1024)
