import cv2,numpy as np,subprocess
src='/home/claude/apostrophie-hub/contrarian-site/work/creal/film.mp4'
v=cv2.VideoCapture(src); n=int(v.get(7)); k=0
import os; os.makedirs('fr_cland',exist_ok=True)
pipes=[]
for w,h,crf,mr,out in((1600,1000,23,3200,'creal_film.mp4'),(1280,800,24,1700,'creal_film_s.mp4')):
    pipes.append(subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1600x1000','-r','30','-i','-','-vf',f'scale={w}:{h}:flags=lanczos','-c:v','libx264','-preset','medium','-crf',str(crf),'-maxrate',f'{mr}k','-bufsize',f'{2*mr}k','-g','60','-keyint_min','30','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE))
K=cv2.getStructuringElement(cv2.MORPH_RECT,(11,11)); ch=0
while True:
    ok,f=v.read()
    if not ok: break
    if 568<=k<=664:
        r=f[892:938,40:300]; o=np.repeat(cv2.blur(f[946:962,40:300],(9,9))[8:9],46,axis=0)
        w=cv2.morphologyEx(r,cv2.MORPH_OPEN,K); m=r.copy()
        for y in range(46):
            br=np.where(w[y,:,1]>95)[0]; e=(br.max()+4) if len(br) else 0
            if e<258: m[y,e:]=o[y,e:]
        ch+=int((m!=r).any()); f=f.copy(); f[892:938,40:300]=m
    if k in(580,590,600,630,650,654,658): cv2.imwrite(f'/tmp/p{k}.png',f[780:1000,0:700])
    for p in pipes: p.stdin.write(f.tobytes())
    k+=1
for p in pipes: p.stdin.close(); p.wait()
print(n,k,'patched',ch)
