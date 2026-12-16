import cv2,numpy as np,os,time
from two import *
while not os.path.exists('R_valley.npy'): time.sleep(5)
def tone(m):
    """a drawing has one colour of chalk: keep its light and dark, and one steady warm tint"""
    L=cv2.cvtColor(m.astype(np.float32)/255,cv2.COLOR_BGR2Lab); l=L[:,:,0]; b=cv2.GaussianBlur(L,(0,0),60); L[:,:,1]=.75*L[:,:,1].mean()+.25*b[:,:,1]; L[:,:,2]=3.5+5.5*(l/100); return np.clip(cv2.cvtColor(L,cv2.COLOR_Lab2BGR)*255,0,255)
K={'rosa':cv2.imread('rosa1.png'),'mlk':tone(np.load('R_mlk.npy').astype(np.float32).mean(0)).astype(np.uint8),'kids':np.load('R_kids.npy').astype(np.float32).mean(0).astype(np.uint8)}
for n,m in K.items():
    if os.path.exists(n+'2.png'): continue
    s=cv2.addWeighted(m,1.25,cv2.GaussianBlur(m,(0,0),1.6),-.25,0); r=up(s,'high-fidelity-4x',tile=192,pad=12); W=2880; H=round(m.shape[0]*W/m.shape[1]); r=cv2.resize(r,(W,H),interpolation=cv2.INTER_AREA); base=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); cv2.imwrite(n+'2.png',np.clip(.8*lowfix(r,m,2)+.2*base,0,255).astype(np.uint8)); print(n,flush=True)
