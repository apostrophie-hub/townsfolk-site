from march import *
def block(W=1100,H=1100): return Sheet(W,H)
def rays(s,c,r0,r1,n=40,w=.5,a0=0,a1=360,color=1):
    for i in range(n):
        a=math.radians(a0+(a1-a0)*(i+.5)/n); d=(a1-a0)/n*w*math.pi/360; j=rng.uniform(.82,1.0); P=[(c[0]+r0*math.cos(a-d),c[1]+r0*math.sin(a-d)),(c[0]+r1*j*math.cos(a),c[1]+r1*j*math.sin(a)),(c[0]+r0*math.cos(a+d),c[1]+r0*math.sin(a+d))]; m=s.mask([P]); s.ink=np.maximum(s.ink,m/255.)
def poly(s,P,smooth=False,**kw): s.add(s.mask([spl(P) if smooth else np.array(P,float)]),**kw)
def b_tents():
    s=block(); rays(s,(550,560),300,760,56,.55,180,360); poly(s,[(520,620),(532,90),(550,52),(568,90),(580,620)],r=30,pitch=11,ang=90,t0=.1,gap=8)
    for x,y,k in((250,640,.72),(840,640,.72),(560,690,.9),(120,800,1.1),(960,800,1.1),(540,880,1.35)):
        a=lambda q:[(x+u*k,y+v*k) for u,v in q]; poly(s,a([(-40,-250),(150,-285),(330,150),(170,175)]),r=26,pitch=12,ang=-25,bend=.3,t0=-.1,gain=.8,mx=.6,gap=9); poly(s,a([(-40,-250),(170,175),(-230,175)]),r=14,pitch=13,ang=0,bend=.2,t0=.05,mx=.8,gap=8); poly(s,a([(-40,-110),(40,175),(-120,175)]),style='solid',gap=7); s.cut([(x-250*k,y+176*k),(x+180*k,y+178*k)],7,1)
    s.chatter(); return s
def b_wagon():
    s=block(); rays(s,(760,360),150,620,46,.5); m=s.mask([spl([(760+112*math.cos(t),360+112*math.sin(t)) for t in np.linspace(0,6.28,17)[:-1]])]); s.add(m,r=60,pitch=12,ang=90,t0=0,gap=8)
    O=np.array([40,430.]); k=1.0; g=9
    poly(s,[(60,470),(70,330),(170,255),(300,240),(430,262),(520,340),(520,470)],True,r=90,pitch=15,ang=0,bend=.7,t0=.0,mx=.86,gap=g)
    for x in(170,290,410): s.cut([(x,250),(x-14,360),(x-6,470)],9)
    poly(s,[(40,462),(548,462),(528,600),(66,600)],r=24,pitch=14,ang=86,t0=.2,gap=g); s.cut([(60,530),(530,530)],8,1)
    for cx,cy,R in((150,700,150),(440,715,130)):
        t=np.linspace(0,2*math.pi,49)[:-1]; ring=s.mask([[(cx+R*math.cos(a),cy+R*math.sin(a)) for a in t]]); inn=s.mask([[(cx+(R-24)*math.cos(a),cy+(R-24)*math.sin(a)) for a in t]]); s.ink*=1-cv2.dilate(ring,np.ones((15,15),np.uint8))/255.; s.add(cv2.subtract(ring,inn),r=12,pitch=9,ang=45,t0=.3,gap=2)
        for a in np.linspace(0,math.pi,7)[:-1]: s.add(s.mask([caps((cx-(R-10)*math.cos(a),cy-(R-10)*math.sin(a)),(cx+(R-10)*math.cos(a),cy+(R-10)*math.sin(a)),8,8,3)]),style='solid',gap=3)
        poly(s,[(cx+28*math.cos(a),cy+28*math.sin(a)) for a in t[::4]],True,r=14,pitch=8,t0=.1,gap=4)
    s.add(s.mask([caps((540,590),(700,600),9,9,3)]),style='solid',gap=5)
    leg=lambda P,w0=26,w1=15: s.add(s.mask([caps(P[0],P[1],w0,w1+4),caps(P[1],P[2],w1+2,w1-1),caps(P[2],(P[2][0]+16,P[2][1]+8),w1+3,w1)]),r=16,pitch=10,ang=0,t0=.22,gap=7)
    leg([(700,640),(672,745),(640,850)],40,17); leg([(905,640),(925,745),(905,850)],34,16)
    poly(s,[(660,560),(690,500),(770,486),(850,498),(920,470),(985,400),(1010,330),(1048,322),(1078,372),(1086,428),(1070,452),(1040,448),(1010,490),(985,560),(960,650),(900,672),(800,664),(720,690),(668,650)],True,r=70,pitch=12,ang=100,bend=.9,t0=.16,gap=g)
    poly(s,[(1010,345),(985,270),(992,212),(1022,262),(1034,330)],True,r=16,pitch=9,ang=10,t0=.1,gap=7); poly(s,[(1034,335),(1030,262),(1048,206),(1066,262),(1058,334)],True,r=16,pitch=9,ang=10,t0=.1,gap=7)
    s.cut([(1040,366),(1052,362),(1060,368)],9); s.cut([(1066,424),(1074,430)],7,1); leg([(740,650),(760,750),(745,862)],42,17); leg([(950,640),(985,735),(1000,845)],34,16)
    poly(s,[(664,560),(640,620),(632,700),(650,730),(662,680),(676,610)],True,r=10,pitch=8,ang=10,t0=.2,gap=6); s.cut([(930,470),(972,540),(968,630)],8); s.cut([(560,560),(760,548),(950,540)],7,1)
    s.ink[868:876]=np.maximum(s.ink[868:876],1); s.ink[876:]=0
    for i in range(70): x=rng.uniform(0,1100); y=rng.uniform(884,1000); s.ink=np.maximum(s.ink,s.mask([caps((x,y),(x+rng.uniform(40,190)*(1-(y-880)/170),y+2),3.2*(1-(y-884)/150)+.6,1,3)])/255.)
    return s
def b_dome():
    s=block(); rays(s,(550,470),330,900,60,.5,180,360); kw=dict(gap=9)
    poly(s,[(543,30),(557,30),(562,110),(538,110)],style='solid',gap=5); poly(s,[(505,105),(595,105),(600,190),(500,190)],r=24,pitch=11,ang=0,t0=.15,**kw)
    poly(s,[(290,430),(300,330),(370,240),(470,196),(550,186),(630,196),(730,240),(800,330),(810,430)],True,r=150,pitch=19,ang=0,bend=1.5,t0=.12,mx=.8,**kw)
    poly(s,[(262,420),(838,420),(838,456),(262,456)],r=14,pitch=9,t0=.1,**kw); poly(s,[(300,452),(800,452),(800,590),(300,590)],style='solid',**kw)
    for x in range(322,800,52): s.add(s.mask([[(x,462),(x+22,462),(x+22,584),(x,584)]]),r=9,pitch=7,ang=0,t0=-.2,gain=2,mx=.95,gap=3)
    poly(s,[(60,586),(1040,586),(1040,624),(60,624)],r=14,pitch=9,t0=.1,**kw); poly(s,[(90,620),(1010,620),(1010,860),(90,860)],style='solid',**kw)
    for x in range(120,1000,74): s.add(s.mask([[(x,636),(x+34,636),(x+34,846),(x,846)]]),r=14,pitch=8,ang=0,t0=-.2,gain=2,mx=.95,gap=3)
    hs=['short','hat','braids','hijab','hard','bun','afro','cap','wrap','cowboy','kufi','long']
    for r_ in range(2):
        for i in range(9+r_): person(s,-40+i*128-(60 if r_ else 0),800+r_*90,92+r_*26,'ab'[i%2],hs[(i*5+r_*3)%12],kind=['lapel','hood','collar','scarf'][i%4],ang=[80,30,100,55][i%4],tone=.05)
    return s
def b_song():
    s=block(); rays(s,(640,470),330,900,64,.5); k=520
    H0=np.array([250,175.]); R=-.20; n=T([(.31,1.10)],H0,k,1,R)[0]; coat(s,n-np.array([.31,1.13])*k,k,ang=60,kind='lapel'); head(s,H0,k,'s','afro',tone=.10,rot=R)
    for q,w in(([(905,470),(940,505),(945,560)],16),([(965,440),(1010,495),(1015,580)],18)): s.blot([(x+d,y) for (x,y),d in zip(q,(0,0,0))]+[(x-w,y) for x,y in q[::-1]]) if False else None
    return s
def b_house():
    s=block(); rays(s,(550,520),360,900,56,.5,180,360); kw=dict(gap=10)
    poly(s,[(720,210),(800,210),(800,420),(720,420)],r=20,pitch=12,ang=90,t0=.1,**kw); poly(s,[(210,500),(890,500),(890,930),(210,930)],r=30,pitch=17,ang=90,bend=.2,t0=.0,gain=.9,mx=.62,**kw)
    poly(s,[(550,180),(985,520),(940,570),(550,275),(160,570),(115,520)],r=34,pitch=13,ang=0,bend=.8,t0=.05,**kw); poly(s,[(550,280),(880,532),(220,532)],r=20,pitch=15,ang=90,bend=.2,t0=.2,mx=.6,gap=8)
    for x in(270,690): poly(s,[(x,600),(x+140,600),(x+140,760),(x,760)],style='solid',gap=10); s.ink[614:746,x+14:x+126]*=0; s.add(s.mask([[(x+64,600),(x+76,600),(x+76,760),(x+64,760)],]),style='solid',gap=0); s.add(s.mask([[(x,674),(x+140,674),(x+140,686),(x,686)]]),style='solid',gap=0)
    poly(s,[(470,640),(630,640),(630,930),(470,930)],style='solid',gap=12); s.ink[656:930,486:614]=0; rays(s,(550,930),30,250,7,.5,257,283); poly(s,[(630,640),(700,668),(700,930),(630,930)],r=10,pitch=10,ang=0,t0=.1,gap=6); s.add(s.mask([[(120,930),(980,930),(980,942),(120,942)]]),style='solid',gap=0); s.chatter(); return s
def b_water():
    s=block(); kw=dict(gap=10)
    poly(s,[(0,270),(250,270),(250,400),(0,400)],r=60,pitch=13,ang=90,t0=.1,**kw); poly(s,[(240,236),(300,236),(300,434),(240,434)],r=24,pitch=12,ang=90,t0=.0,**kw)
    poly(s,[(296,272),(470,262),(600,262),(700,300),(760,390),(768,520),(640,520),(632,440),(590,402),(470,400),(296,400)],True,r=64,pitch=13,ang=60,bend=1.,t0=.1,**kw); poly(s,[(616,505),(792,505),(792,560),(616,560)],r=22,pitch=11,ang=0,t0=.0,**kw)
    poly(s,[(420,150),(470,150),(480,270),(410,270)],r=22,pitch=10,ang=90,t0=.1,**kw); poly(s,[(250,100),(330,84),(445,92),(560,84),(640,100),(640,150),(560,166),(445,158),(330,166),(250,150)],True,r=32,pitch=11,ang=0,t0=.1,**kw)
    poly(s,[(704,600),(760,710),(806,800),(796,890),(704,936),(612,890),(602,800),(648,710)],True,r=110,pitch=14,ang=70,bend=1.2,t0=.12,mx=.8,**kw); s.cut([(650,800),(650,850),(676,886)],18)
    for i,(rx,ry) in enumerate(((150,22),(270,40),(400,60))):
        t=np.linspace(0,2*math.pi,60); 
        for a in range(59): s.ink=np.maximum(s.ink,s.mask([caps((704+rx*math.cos(t[a]),1000+ry*math.sin(t[a])),(704+rx*math.cos(t[a+1]),1000+ry*math.sin(t[a+1])),3.5+2.5*math.sin(t[a]),3.5,3)])/255.) if math.sin(t[a]*3+i)>-.6 else s.ink
    return s
def b_mic():
    s=block(); rays(s,(550,400),330,900,60,.5); kw=dict(gap=10)
    s.add(s.mask([caps((550,640),(550,1000),20,20,4)]),r=18,pitch=10,ang=0,t0=.1,gap=8); poly(s,[(400,1000),(700,1000),(740,1060),(360,1060)],r=26,pitch=11,ang=90,t0=.1,**kw)
    poly(s,[(340,420),(350,610),(430,690),(670,690),(750,610),(760,420),(710,420),(700,590),(640,640),(460,640),(400,590),(390,420)],r=18,pitch=10,ang=90,t0=.05,gap=8)
    poly(s,[(550,130),(660,160),(708,260),(708,470),(660,570),(550,600),(440,570),(392,470),(392,260),(440,160)],True,r=150,pitch=15,ang=90,bend=1.,t0=.0,gain=1.1,mx=.8,**kw)
    for x in(474,550,626): s.cut([(x,172),(x+(x-550)*.16,360),(x,560)],16,10)
    s.add(s.mask([[(384,340),(716,340),(716,392),(384,392)]]),r=16,pitch=9,ang=0,t0=-.1,gap=8); return s
def b_bread():
    s=block(); rays(s,(550,560),390,900,60,.5,180,360); kw=dict(gap=10)
    for sx in(-1,1):
        s.add(s.mask([caps((550+sx*150,737),(550+sx*330,250),8,5,3)]),style='solid',gap=5)
        for i in range(9):
            for o in(-1,1): t=.36+i*.072; c=np.array([550+sx*(60+270*t),980-730*t]); a=math.atan2(-730,sx*270)+o*.55; v=np.array([math.cos(a),math.sin(a)]); n=np.array([-v[1],v[0]]); poly(s,[c,c+v*34+n*17,c+v*86,c+v*34-n*17],True,r=14,pitch=8,ang=math.degrees(a),bend=.8,t0=.05,gap=6)
    poly(s,[(170,760),(180,650),(260,570),(400,530),(550,520),(700,530),(840,570),(920,650),(930,760),(900,850),(760,884),(550,892),(340,884),(200,850)],True,r=150,pitch=15,ang=82,bend=1.,t0=.16,mx=.78,**kw)
    for x in(330,470,610,750): s.cut([(x-40,566),(x+20,640),(x+44,740)],34,4)
    poly(s,[(90,876),(1010,876),(1010,930),(90,930)],r=24,pitch=13,ang=88,t0=.1,**kw); s.chatter(); return s
def b_dove():
    s=block(); rays(s,(560,520),0,1000,50,.42); m=s.mask([spl([(560+360*math.cos(t),520+360*math.sin(t)) for t in np.linspace(0,6.28,25)[:-1]])]); s.ink*=1-m/255.; kw=dict(gap=9)
    poly(s,[(300,660),(190,700),(90,760),(120,800),(80,850),(170,850),(290,800),(400,740)],True,r=40,pitch=12,ang=70,t0=-.05,mx=.86,**kw)
    poly(s,[(400,600),(300,520),(240,400),(236,250),(290,150),(330,220),(380,190),(392,270),(440,262),(450,350),(500,400),(520,500)],True,r=60,pitch=14,ang=10,bend=.9,t0=.16,mx=.7,**kw)
    poly(s,[(430,560),(380,420),(400,270),(480,130),(560,50),(580,130),(640,120),(630,210),(690,220),(670,310),(710,350),(680,440),(640,540)],True,r=60,pitch=14,ang=10,bend=.9,t0=-.1,mx=.86,**kw)
    for i in range(4): s.cut([(470+i*46,520-i*12),(500+i*36,360-i*10),(540+i*34,190+i*50)],11)
    poly(s,[(260,690),(330,600),(450,540),(600,520),(720,470),(800,400),(870,372),(930,392),(952,430),(1010,452),(950,468),(920,520),(860,620),(740,720),(580,780),(400,780)],True,r=110,pitch=13,ang=62,bend=1.,t0=-.12,mx=.88,**kw)
    s.blot([(890,418),(900,410),(910,418),(900,427)])
    s.add(s.mask([caps((980,456),(1070,540),4,4,3)]),style='solid',gap=4)
    for t,o in((.2,-1),(.35,1),(.55,-1),(.7,1),(.95,0)): c=np.array([980+90*t,456+84*t]); v=np.array([math.cos(.75+o*.9),math.sin(.75+o*.9)]); n=np.array([-v[1],v[0]]); poly(s,[c,c+v*28+n*13,c+v*62,c+v*28-n*13],True,r=10,pitch=8,ang=40,t0=.1,gap=4)
    return s
RID=[]
def b_bus(empty=False):
    s=block(1600,820); kw=dict(gap=10)
    poly(s,[(60,640),(56,240),(90,150),(170,110),(1330,104),(1440,130),(1500,220),(1536,420),(1544,640)],True if False else False,r=60,pitch=14,ang=88,bend=.6,t0=.02,gain=.9,mx=.62,**kw)
    s.add(s.mask([[(60,440),(1540,440),(1540,470),(60,470)]]),style='solid',gap=7); s.add(s.mask([[(90,178),(1455,178),(1508,420),(90,420)]]),style='solid',gap=8)
    hs=['bun','hat','short','hijab','afro','cap','wrap','gray']
    for i in range(7):
        x0=112+i*172; s.ink[196:404,x0:x0+150]=0; W_=Sheet(150,208); person(W_,16,58,110,'ab'[(i+1)%2],hs[i],kind=['scarf','lapel','hood','lapel','collar','hood','scarf'][i],ang=[60,30,80,60,30,90,50][i],tone=.06); RID.append(W_.ink.copy()); s.ink[196:404,x0:x0+150]=0 if empty else W_.ink
    s.ink*=1-s.mask([[(1322,196),(1448,196),(1494,404),(1322,404)]])/255.; s.add(s.mask([[(1318,190),(1326,190),(1326,630),(1318,630)]]),style='solid',gap=3)
    for cx in(330,1200):
        t=np.linspace(0,2*math.pi,49)[:-1]; C=lambda R:s.mask([[(cx+R*math.cos(a),648+R*math.sin(a)) for a in t]]); s.add(C(122),style='solid',gap=12); s.ink*=1-C(78)/255.; s.add(C(70),r=40,pitch=11,ang=0,t0=.1,gap=0); s.add(C(22),style='solid',gap=6)
    s.add(s.mask([caps((1490,560),(1500,560),26,26)]),r=20,pitch=9,t0=-.3,gain=2,gap=6); poly(s,[(0,768),(1600,768),(1600,778),(0,778)],style='solid',gap=0); s.chatter(); return s
if __name__=='__main__':
    import sys
    L=dict(tents=b_tents,wagon=b_wagon,dome=b_dome,song=b_song,house=b_house,water=b_water,bread=b_bread,dove=b_dove,bus=b_bus)
    for n,f in L.items():
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        save(f(),f'b_{n}.png')
