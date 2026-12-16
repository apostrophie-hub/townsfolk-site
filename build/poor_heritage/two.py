import cv2,numpy as np,sys
from sr import up
def spin(o,q=72,n=8):
    """takes JPEG blocks out: save it again at 16 shifted positions and average"""
    a=np.zeros(o.shape,np.float64); k=0
    for dy in range(0,n,2):
        for dx in range(0,n,2):
            p=cv2.copyMakeBorder(o,dy,16,dx,16,cv2.BORDER_REFLECT_101); e=cv2.imdecode(cv2.imencode('.jpg',p,[1,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])[1],1); a+=e[dy:dy+o.shape[0],dx:dx+o.shape[1]]; k+=1
    return np.clip(a/k,0,255).round().astype(np.uint8)
def ens(o,m,n=4):
    r=0
    for k in range(n):
        f={0:None,1:1,2:0,3:-1}[k]; x=o if f is None else cv2.flip(o,f); y=up(np.ascontiguousarray(x),m); r=r+(y if f is None else cv2.flip(y,f))
    return r/n
def lowfix(r,o,s=3.0):
    """keeps the colours of the source: only the fine detail comes from the model"""
    d=cv2.resize(o,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32); g=lambda x:cv2.GaussianBlur(x.astype(np.float32),(0,0),4*s); return np.clip(r+g(d)-g(r),0,255)
