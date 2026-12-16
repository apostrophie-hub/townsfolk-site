import cv2,numpy as np,glob,os
from two import *
L=[('mlk','o_mlk.png',80),('hand','o_hand.png',90),('kids','o_kids.png',88)]+[(os.path.basename(f)[2:-4],f,72) for f in sorted(glob.glob('s_*.png')) if 'barber2' not in f]
for n,f,q in L:
    if os.path.exists(f'R_{n}.npy'): continue
    o=cv2.imread(f); d=spin(o,q); r=np.stack([lowfix(ens(d,m,2),o) for m in ('high-fidelity-4x','remacri-4x','upscayl-standard-4x')]).astype(np.uint8); np.save(f'R_{n}.npy',r); print(n,flush=True)
