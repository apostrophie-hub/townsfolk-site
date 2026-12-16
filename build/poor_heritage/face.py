"""The second pass sharpens brush marks but hurts her face. Her face and hands come from the gentle pass, which stays closest to the file."""
import cv2,numpy as np
from two import lowfix
o=cv2.imread('n_rosa7.png'); abc=np.load('rosa_abc.npy').astype(np.float32); W,H=2880,1680
def big(a): a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4); return np.clip(a+.55*(a-cv2.GaussianBlur(a,(0,0),2.2)),0,255)
rem=lowfix(abc[1],o); std=lowfix(abc[2],o); cub=cv2.resize(o,(1536,896),interpolation=cv2.INTER_CUBIC).astype(np.float32)
V={'remacri':rem,'mix':.6*rem+.4*std,'soft':.65*rem+.35*cub,'cubic':cub}
out=[]
for k,a in V.items(): b=big(a)[300:660,1260:1600]; b=cv2.resize(b,None,fx=1.6,fy=1.6).astype(np.uint8); cv2.putText(b,k,(10,30),0,1,(0,0,255),2); out.append(b)
cv2.imwrite('v.jpg',np.hstack(out))
r=cv2.imread('rosa2.png').astype(np.float32); m=np.zeros((H,W),np.float32); cv2.ellipse(m,(1415,480),(205,250),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),34)[:,:,None]
a=big(rem); a=a+.5*(a-cv2.GaussianBlur(a,(0,0),6)); s=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32),(0,0),1.1); s=s/s.std()*3.2; a=a+s[:,:,None]
f=r*(1-m)+np.clip(a,0,255)*m; cv2.imwrite('rosa3.png',np.clip(f,0,255).astype(np.uint8))
A=f[60:860,1000:1900]; B=f[1150:1650,1200:2000]; B=cv2.resize(B,(900,562)); cv2.imwrite('v.jpg',np.clip(np.vstack([A,B]),0,255).astype(np.uint8),[1,92])
