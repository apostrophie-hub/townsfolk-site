from words import *
o=cv2.imread('s_banner.png'); H,W=o.shape[:2]; g=o.min(2).astype(np.float32); d=g-cv2.medianBlur(g.astype(np.uint8),11)
m=np.zeros((H,W),np.float32)
for x0,x1,y0,y1 in ((166,276,24,36),(60,378,52,69)): m[y0:y1,x0:x1]=(d[y0:y1,x0:x1]>16)
m=cv2.dilate(m,np.ones((2,2),np.uint8))
# the form: put back pieces of the same crowd, joined softly
s=o.copy()
for tx,(sx,sy),w,flip in ((116,(4,83),80,1),(188,(38,81),76,0),(256,(2,79),70,1)):
    p=o[sy:sy+28,sx:sx+w].astype(float); p=p[:,::-1] if flip else p; k=np.ones((28,w)); k[:,0:6]=np.linspace(0,1,6); k=k[:,:,None]; s[83:111,tx:tx+w]=(s[83:111,tx:tx+w]*(1-k)+p*k).astype(np.uint8)
fm=np.zeros((H,W),np.float32); fm[85:109,119:321]=1; fm=cv2.GaussianBlur(cv2.dilate(fm,np.ones((3,3))),(0,0),.8)[:,:,None]; b=(o*(1-fm)+s*fm).astype(np.uint8)
c,h=synth(b,m,0,H,grow=1,cg=3,P=5,it=6); cv2.imwrite('n_banner.png',c); cv2.imwrite('vb.png',cv2.resize(c,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC))
