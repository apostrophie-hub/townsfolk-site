import sys; from ink import *
def trumpet(s,o,k):
    U=lambda q:T(q,np.array(o,float),k); kw=dict(pitch=k*.05,t0=.05,mx=.85,gap=max(3,int(k*.03)))
    s.add(s.mask([U(caps((0,0),(1.05,-.18),.035,.04,4))]),r=k*.04,ang=80,**kw); s.add(s.mask([U(spl([(.95,-.21),(1.20,-.30),(1.42,-.52),(1.50,-.50),(1.58,.06),(1.50,.08),(1.24,-.10),(.96,-.12)]))]),r=k*.2,ang=8,**kw); s.add(s.mask([U(caps((.34,.07),(.72,.0),.10,.10,6))]),r=k*.05,ang=80,**kw)
    for x in(.42,.53,.64): s.add(s.mask([U(caps((x,-.22-.02*x),(x+.02,.12),.034,.034,4))]),r=k*.03,ang=0,**kw)
def guitar(s,o,k,rot=-.5):
    U=lambda q:T(q,np.array(o,float),k,1,rot); g=max(3,int(k*.03))
    s.add(s.mask([U(spl([(-.62,0),(-.55,-.34),(-.25,-.40),(-.02,-.27),(.20,-.33),(.44,-.22),(.46,.22),(.20,.33),(-.02,.27),(-.25,.40),(-.55,.34)]))]),r=k*.3,pitch=k*.055,ang=85,bend=.5,t0=.0,mx=.82,gap=g); s.add(s.mask([U(spl([(.12+.13*math.cos(t),.13*math.sin(t)) for t in np.linspace(0,6.28,9)[:-1]],n=5))]),style='solid',gap=2)
    s.add(s.mask([U([(.2,-.055),(1.55,-.045),(1.55,.045),(.2,.055)])]),style='solid',gap=g); s.add(s.mask([U([(1.52,-.085),(1.86,-.10),(1.86,.06),(1.52,.07)])]),style='solid',gap=g)
    for d in(-.025,0,.025): s.cut(U([(-.34,d),(.6,d),(1.5,d*.8)]),k*.010,1)
TN=[0,.22,.06,.34,-.03,.14,.42,.02,.27,.10]; CT=[0]
def person(s,x,y,k,f,h,kind='lapel',ang=80,tone=0,age=0,wide=1.,bend=.9):
    CT[0]+=1; t0=tone; tone=TN[(CT[0]*7)%10]+tone*.3; coat(s,(x,y),k,ang=ang,tone=t0*.5+(.16 if CT[0]%5==2 else 0),kind=kind,wide=wide,bend=bend); head(s,(x,y),k,f,h,tone=tone,age=age)
def raised(s,x,y,k,C=(.95,.15),A=(.25,1.55),B=(.85,1.75),**kw): arm(s,(x,y),k,A,B,C,**kw)
def build(W=6400,H=1500,PAD=700):
    """drawn with a margin that repeats the other end, so the strip joins to itself"""
    q=np.random.default_rng(7); S=Sheet(W+2*PAD,H); s=S
    def wrap(items,draw):
        L=[(x+d,)+tuple(r) for (x,*r) in items for d in(-W,0,W) if -PAD-420<x+d<W+PAD+420]
        for it in sorted(L,key=lambda t:t[0]): draw(it[0]+PAD,*it[1:])
    hb=['short','afro','hat','bun','wrap','cap','long','hijab','hard','kufi','gray','braids','cowboy']; kb=88
    wrap([(330,.2,1.7),(1600,1.4,1.6),(2890,.4,1.9),(4260,2.0,1.6),(5700,.9,1.8)],lambda x,ph,w:flag(s,(x,150+50*math.sin(ph*3)),120*w/1.6,pole=(x-6,900),ph=ph))
    def sg(x,y,t,r_,iv): w=(250 if len(t[0])<7 else 310); sign(s,(x,y),w,160 if len(t)==1 else 205,t,rot=r_,inv=bool(iv),pole=(x+14,940),k=110)
    wrap([(1290,352,['BREAD'],-4,0),(1010,236,['PEACE'],3,1),(1950,300,['HOMES'],-3,0),(2360,236,['CLEAN','WATER'],4,0),(3290,300,['WAGES'],-5,1),(3690,236,['LOVE'],3,0),(4640,290,['HEALTH'],-3,0),(5270,232,['VOTE'],4,1),(6080,300,['JUSTICE'],-3,0)],sg)
    n=52; B=[(i*W/n+q.uniform(-18,18),560+q.uniform(-34,30),'ab'[i%2],hb[(i*5+2)%13],['lapel','hood','collar','scarf'][i%4],[80,40,100,60,20][i%5],TN[(i*7)%10],int(q.random()<.2)) for i in range(n)]
    wrap(B,lambda x,y,f,h,kd,an,t,ag:man(s,x,y,kb,f,h,kd,an,t,ag))
    km=142; hm=['hat','braids','short','wrap','hard','afro','gray','bun','cap','hijab','short','long','cowboy','beard','kufi','wrap']; fm='abbbaababbabaaab'; n=30
    M=[(i*W/n+q.uniform(-22,22),690+q.uniform(-40,30),fm[i%16],hm[i%16],['lapel','hood','strap','scarf','collar','lapel','stole','hood'][(i*3)%8],[70,30,95,50,110,15][i%6],TN[(i*3+4)%10],1 if hm[i%16]=='gray' else 0,i) for i in range(n)]
    def dm(x,y,f,h,kd,an,t,ag,i):
        man(s,x,y,km,f,h,kd,an,t,ag)
        if i%4==1: raised(s,x,y,km,C=(1.0,.35),B=(.95,1.55),tone=t)
    wrap(M,dm)
    kf=232; R=[('b','wrap','lapel',35,0),('a','short','stole',88,0),('b','hijab','scarf',60,0),('a','hard','strap',100,0),('b','afro','hood',20,0),('a','gray','lapel',75,2),('c','braids','collar',50,0),('b','bun','scarf',105,0),('a','cowboy','collar',30,0),('b','long','lapel',80,0),('a','cap','hood',55,0),('b','braids','strap',95,0),('a','hat','lapel',25,1),('c','short','hood',70,0),('b','gray','scarf',45,1),('a','kufi','collar',90,0)]
    TF=[.10,.02,.34,.24,.0,.42,.06,.30,.16,.46,.04,.12,.02,.28,.36,.08]
    F=[(40+i*400+q.uniform(-20,20),(905 if r[0]=='c' else 800)+q.uniform(-30,34),kf*(.74 if r[0]=='c' else q.uniform(.94,1.03)),i)+r for i,r in enumerate(R)]
    def df(x,y,k,i,f,h,kd,an,ag):
        t=TF[i]; man(s,x,y,k,f,h,kd,an,t,ag)
        if i==1: sign(s,(x+300,y-330),330,230,['EVERY','BODY'],rot=-4,pole=(x+238,H+60),k=k); raised(s,x,y,k,C=(1.02,1.02),B=(.80,2.0),A=(.18,1.6),tone=t)
        if i==4: guitar(s,(x+70,y+k*2.25),k*1.05,-.42); raised(s,x,y,k,C=(.22,2.1),B=(-.35,2.45),A=(-.12,1.5),tone=t); raised(s,x,y,k,C=(1.45,1.78),B=(1.0,2.5),A=(.62,1.6),ra=.16,tone=t)
        if i==8: trumpet(s,(x+k*.84,y+k*.72),k); raised(s,x,y,k,C=(1.36,.86),B=(.98,1.75),A=(.30,1.55),tone=t)
        if i==10: raised(s,x,y,k,C=(1.12,-.02),B=(1.02,1.22),A=(.30,1.55),tone=t)
        if i==12: sign(s,(x+330,y-300),300,250,['I AM','HERE'],rot=3,inv=True,pole=(x+262,H+60),k=k); raised(s,x,y,k,C=(1.12,1.05),B=(.86,2.0),A=(.2,1.6),tone=t)
        if i==15: raised(s,x,y,k,C=(1.02,.06),B=(1.0,1.3),A=(.30,1.55),tone=t)
    wrap(F,df); s.chatter(); s.ink=s.ink[:,PAD:PAD+W]; s.w=W; return s
def man(s,x,y,k,f,h,kd,an,t,ag): coat(s,(x,y),k,ang=an,tone=.14 if t in(.02,.22,.0,.24) else .02,kind=kd); head(s,(x,y),k,f,h,tone=t,age=ag)
if __name__=='__main__':
    s=build(); a=save(s,'march.png'); cv2.imwrite('t2.jpg',cv2.resize(255-a[:, :3200],(2000,938),interpolation=cv2.INTER_AREA)); cv2.imwrite('t3.jpg',cv2.resize(255-a[:,3200:],(2000,938),interpolation=cv2.INTER_AREA))
