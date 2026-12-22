import cv2,sys,glob,numpy as np
for n in sys.argv[1:]:
    fs=sorted(glob.glob(f'fr_{n}/*.jpg')); p=[cv2.resize(cv2.imread(f,0),(240,300),interpolation=cv2.INTER_AREA).astype('int16') for f in fs]
    d=[float(np.abs(p[i]-p[i-1]).mean()) for i in range(1,len(p))]; seam=float(np.abs(p[-1]-p[0]).mean()); run=mx=0
    for x in d: run=run+1 if x<.02 else 0; mx=max(mx,run)
    print(n,len(fs),'max step %.2f at %d'%(max(d),d.index(max(d))),'still run',mx,'seam %.2f'%seam,'median %.2f'%float(np.median(d)))
