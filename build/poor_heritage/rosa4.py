"""The painting from the photograph of the signed print (1024 x 921). Real detail this time, so the tools only have to finish it."""
import sys,os; sys.path.insert(0,'/home/claude/sr'); os.chdir('/home/claude/sr')
import cv2,numpy as np
from two import spin,ens,lowfix
from sr import up
a=cv2.imread('/mnt/user-data/uploads/ec6bfcae-image.png'); p=a[25:889,25:997]; cv2.imwrite('/home/claude/v4/p.png',p); d=spin(p,90)
f=p[50:260,370:580]; V={m:lowfix(ens(spin(f,90),m,2),f) for m in('high-fidelity-4x','remacri-4x','upscayl-standard-4x')}
c=cv2.resize(f,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC).astype(np.float32)
cv2.imwrite('/home/claude/v4/f.jpg',np.vstack([np.hstack([c,V['high-fidelity-4x']]),np.hstack([V['remacri-4x'],V['upscayl-standard-4x']])]).astype(np.uint8),[1,92]); print('face',flush=True)
for m in('high-fidelity-4x','remacri-4x'): r=lowfix(up(d,m,tile=216,pad=12),p); cv2.imwrite(f'/home/claude/v4/r_{m[:4]}.png',r.astype(np.uint8)); print(m,flush=True)
