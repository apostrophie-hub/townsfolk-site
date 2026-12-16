from blocks import *
import os
I='/home/claude/site/work/poor-peoples-campaign/img/'; os.makedirs(I,exist_ok=True)
def out(ink,n,w,lv=24):
    a=np.clip(ink,0,1); a=cv2.resize((a*255).astype(np.uint8),(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA); a=np.clip((a.astype(float)-127.5)*1.25+127.5,0,255); a=(np.round(a/255*lv)/lv*255).astype(np.uint8)
    im=Image.new('RGBA',(a.shape[1],a.shape[0]),(0,0,0,0)); im.putalpha(Image.fromarray(a)); im.save(I+n+'.webp',lossless=True,quality=100,method=6); print(n,im.size,os.path.getsize(I+n+'.webp')//1024,'KB')
if __name__=='__main__':
    s=build(); np.save('march.npy',(np.clip(s.ink,0,1)*255).astype(np.uint8)); save(s,'march.png'); out(s.ink,'march',3400,12); out(s.ink[:, 900:4100],'march-s',1500,10)
    for n,f in dict(tents=b_tents,wagon=b_wagon,dome=b_dome,song=b_song,house=b_house,water=b_water,bread=b_bread,dove=b_dove).items(): k=f(); save(k,f'b_{n}.png'); out(k.ink,n,760,10)
    k=b_bus(True); out(k.ink,'bus',1300,10); R=np.hstack([r for r in RID]); out(R,'riders',round(R.shape[1]*1300/1600*1.0),10); save(k,'b_bus.png')
