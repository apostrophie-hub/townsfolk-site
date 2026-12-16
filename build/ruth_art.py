"""Art for the Terrance Ruth case study: the mark, the letters and the street at sunrise. Shapes only."""
import json,re,math,random
_s=open('/home/claude/build/scene.py').read().split("open('/home/claude/build/lawn.txt'")[0]
exec(_s); o=[]; random.seed(21)
V=json.load(open('/home/claude/build/ruth_vec.json'))
BLUE='#3a9ac8'; RED='#c4272b'; BLK='#0a0a0a'
ADV=dict(T=15.876,E=16.874,R=18.751,A=17.75,N=19.25,C=19.25,U=19.25,H=19.25,I=7.626,S=16.874,F=15.374,O=20.249,L=15.374,G=19.75,W=24.6,D=19.25); ADV[' ']=7.249; CAP=18.5625
def _clean(d): return re.sub(r'\s*M [\d.\-]+ [\d.\-]+\s*$','',re.sub(r'(\d+\.\d{2})\d+',r'\1',d)).replace(' Z','z').strip()
GL={k:_clean(v) for k,v in V['glyph'].items()}
def word(t,x=0,y=0,h=CAP,fill=BLK,anchor='start',track=0,attrs=''):
    """a word as outlines. y is the baseline, h is the cap height"""
    k=h/CAP; w=sum(ADV[c] for c in t)+track*(len(t)-1); ox={'start':0,'middle':-w/2,'end':-w}[anchor]; a=0; s=''
    for c in t:
        if c!=' ': s+=f'<path transform="translate({round(a,2)} 0)" d="{GL[c]}"/>'
        a+=ADV[c]+track
    return f'<g fill="{fill}" transform="translate({round(x+ox*k,2)} {round(y,2)}) scale({round(k,4)})" {attrs}>{s}</g>'
NC=V['nc']; TR=V['TR']
def mark(uid,blue=BLUE,red=RED,ink=BLK,white='#fff'):
    return f'<defs><clipPath id="{uid}c"><circle cx="501.3" cy="501.3" r="405"/></clipPath><clipPath id="{uid}w"><circle cx="500" cy="500" r="430"/></clipPath></defs><circle cx="500" cy="500" r="500" fill="{ink}"/><circle cx="500" cy="500" r="434.5" fill="{white}"/><g clip-path="url(#{uid}c)"><path fill="{blue}" d="M0 0H1000V1000H0z"/><path fill="{red}" d="M0 350H690L742 560L772 660L806 742H1000V1000H0z"/></g><g clip-path="url(#{uid}w)"><path fill="{white}" d="{TR}"/></g><path fill="{ink}" d="{NC}"/>'
def marksvg(uid,cls='',alt='',**k):
    a=f'role="img" aria-label="{alt}"' if alt else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 1000 1000" {a} focusable="false">{mark(uid,**k)}</svg>'
# ---- yard signs
def ysign(kind=0):
    W_,H_=96,60; y=-H_-24
    st=f'<path stroke="#7d8c90" stroke-width="2.6" d="M-30 {y+10}V2M30 {y+10}V2"/><ellipse cx="-10" cy="2" rx="46" ry="5" fill="#1c5e49" opacity=".4"/>'
    if kind==0: p=f'<rect x="-48" y="{y}" width="96" height="60" rx="3" fill="{BLUE}"/>'+word('TRUTH',0,y+34,19,BLK,'middle')+word('FOR RALEIGH',0,y+48,7,'#fff','middle')
    elif kind==1: p=f'<rect x="-48" y="{y}" width="96" height="60" rx="3" fill="#fff"/><path fill="{BLUE}" d="M-48 {y+50}h48v10h-45a3 3 0 0 1 -3 -3z"/><path fill="{RED}" d="M0 {y+50}h48v7a3 3 0 0 1 -3 3h-45z"/>'+word('TRUTH',0,y+31,19,BLK,'middle')+word('FOR RALEIGH',0,y+43,6.4,BLK,'middle')
    else: p=f'<path fill="{BLUE}" d="M-45 {y}h45v60h-45a3 3 0 0 1 -3 -3v-54a3 3 0 0 1 3 -3z"/><path fill="{RED}" d="M0 {y}h45a3 3 0 0 1 3 3v54a3 3 0 0 1 -3 3h-45z"/>'+word('TRUTH',0,y+34,19,'#fff','middle')+word('FOR RALEIGH',0,y+48,7,'#fff','middle')
    return st+p
GLOW=[]
def house(cx,base,s,wall,wsh,roof,rl,door,kind=0):
    """kind 0 side gable with porch, 1 front gable, 2 two floors"""
    q=[]; T=lambda X,Y:(cx+X*s,base+Y*s)
    def r(x,y,w,h,f): q.append(P(R(cx+x*s,base+y*s,w*s,h*s),f))
    def pl(pts,f): q.append(P(poly([T(a,b) for a,b in pts]),f))
    def win(x,y,w=20,h=26):
        r(x-3,y-3,w+6,h+6,white); r(x,y,w,h,gold); GLOW.append((cx+x*s,base+y*s,w*s,h*s))
        q.append(f'<path stroke="{white}" stroke-width="{n(1.8*s)}" d="M{n(cx+(x+w/2)*s)} {n(base+y*s)}v{n(h*s)}M{n(cx+x*s)} {n(base+(y+h/2)*s)}h{n(w*s)}"/>')
    def dr(x,w=24,h=48): r(x-4,-h-4,w+8,h+4,white); r(x,-h,w,h,door); r(x+5,-h+6,w-10,12,gold); GLOW.append((cx+(x+5)*s,base+(-h+6)*s,(w-10)*s,12*s))
    q.append(shadow(cx,base+3*s,104*s,7*s))
    if kind==0:
        r(44,-142,16,36,'#b9523a'); r(41,-146,22,6,white)
        r(-80,-72,160,72,wall); r(-80,-72,38,72,wsh)
        pl([(-94,-70),(-66,-122),(66,-122),(94,-70)],roof); pl([(40,-70),(40,-122),(66,-122),(94,-70)],rl)
        win(-64,-56); win(44,-56); dr(-12)
        r(-92,-62,184,7,white); 
        q.append(f'<path stroke="{white}" stroke-width="{n(4*s)}" d="'+''.join(f"M{n(cx+a*s)} {n(base-58*s)}v{n(58*s)}" for a in(-88,-30,30,88))+'"/>')
        r(-94,-4,188,7,'#e4ddcc')
    elif kind==1:
        r(-70,-84,140,84,wall); r(-70,-84,34,84,wsh)
        pl([(-70,-84),(0,-140),(70,-84)],wall); pl([(-70,-84),(0,-140),(0,-84)],wsh) if 0 else None
        q.append(f'<path fill="none" stroke="{roof}" stroke-width="{n(11*s)}" stroke-linejoin="round" d="M{n(cx-82*s)} {n(base-78*s)}L{n(cx)} {n(base-144*s)}L{n(cx+82*s)} {n(base-78*s)}"/>')
        win(-10,-116,20,22); win(-54,-58,24,28); win(30,-58,24,28); dr(-12,24,50); r(-40,-3,80,6,'#e4ddcc')
    else:
        r(-72,-118,144,118,wall); r(-72,-118,36,118,wsh); r(38,-170,16,34,'#b9523a'); r(35,-174,22,6,white)
        pl([(-84,-116),(-54,-152),(54,-152),(84,-116)],roof); pl([(30,-116),(30,-152),(54,-152),(84,-116)],rl)
        for x in(-56,-10,36): win(x,-104)
        win(-56,-52); win(36,-52); dr(-12); pl([(-28,-54),(-20,-64),(20,-64),(28,-54)],roof); r(-36,-3,72,6,'#e4ddcc')
    return ''.join(q)
def skyline(b):
    a=[]; c1,c2,c3,c4='#7fb3bb','#9cc7cb','#5f98a3','#b7d8d8'
    def bl(x,w,h,f,sh=None,grid=0,gc='#e9f6f4'):
        a.append(P(R(x,b-h,w,h),f)); 
        if sh: a.append(P(R(x,b-h,w*.36,h),sh))
        if grid: a.append(f'<path stroke="{gc}" stroke-width="2" stroke-dasharray="3 4" opacity=".55" d="'+''.join(f"M{n(x+7+i*8)} {n(b-h+10)}V{b-6}" for i in range(int((w-10)/8)))+'"/>')
    bl(470,70,62,c4); bl(520,56,92,c2,c1,1); bl(586,62,186,c3,'#4f8591',1); a.append(P(poly([(586,b-186),(592,b-196),(642,b-196),(648,b-186)]),c4))
    # the State Capitol, small and low in front
    bl(676,60,108,c2,c1,1); bl(742,44,76,c4)
    # tallest: stepped glass tower with a spire
    bl(806,40,236,c4,c2,1,'#fff'); bl(838,48,196,c2,c1,1); a.append(P(poly([(806,b-236),(826,b-284),(846,b-236)]),'#e9f4f2')+P(poly([(806,b-236),(826,b-284),(826,b-236)]),c4)+P(R(825,b-326,2.6,44),'#e9f4f2'))
    bl(902,58,124,c4,c2,1); bl(968,56,156,c3,'#4f8591',1)
    bl(1044,62,206,c2,c1,1); a.append(P(poly([(1044,b-206),(1052,b-222),(1098,b-222),(1106,b-206)]),c1)+P(poly([(1054,b-222),(1062,b-238),(1088,b-238),(1096,b-222)]),c4))
    bl(1114,60,134,'#8db9b4','#78a8a6',1); bl(1184,78,86,c4,c2,1); bl(1276,50,58,c2)
    x=740; a.append(P(R(x-46,b-34,92,34),'#f3faf7')+P(R(x-46,b-34,30,34),'#d5e6e4')+P(R(x-17,b-50,34,18),'#f3faf7')+P(f"M{x-19} {b-50}a19 18 0 0 1 38 0z",'#4fa08f')+P(R(x-3,b-74,6,8),'#f3faf7')+f'<path stroke="#a9c9c7" stroke-width="2.4" d="'+''.join(f"M{x+k} {b-30}v30" for k in range(-12,14,6))+'"/>')
    return ''.join(a)
YARDS=[] # x,y,scale,kind
def street():
    L=[]
    L.append('<g class="rise">'+''.join(f'<circle cx="826" cy="400" r="{r}" fill="{c}"/>' for r,c in [(700,'#c9e7ea'),(590,'#d6eae4'),(480,'#e4ecd9'),(380,'#f2eac6'),(296,'#fce1ab'),(222,'#ffd08a')])+'</g>')
    L.append(f'<circle class="sun" cx="826" cy="330" r="150" fill="{orange}"/>')
    L.append('<g class="clouds">'+cloud(1230,70,1)+cloud(1090,150,.62,op=.7)+cloud(200,120,.9,op=.75)+cloud(430,60,.6,op=.7)+'</g>')
    L.append(P("M0 432C160 392 300 380 470 404S760 420 900 412 1240 372 1400 396 1540 420 1600 408V600H0z",'#a4cdd2'))
    L.append(f'<g class="city">{skyline(452)}</g>')
    L.append(P("M0 462C140 438 320 446 480 452S900 446 1100 448 1440 436 1600 452V640H0z",'#74b0ae'))
    f=''
    for x in list(range(20,460,26))+list(range(1330,1600,24)): h=30+random.random()*24; f+=f"M{n(x)} {n(470-h)}q4 {n(h*.5)} 11 {n(h)}h-22q7 {n(-h*.5)} 11 {n(-h)}z"
    L.append(P(f,'#4d8f88'))
    for x in range(470,1330,38): L.append(P(C(x,468,17+random.random()*9),['#4d8f88','#5d9f8d','#3f8077'][x%3]))
    L.append('<!--front-->'); L.append(P("M0 486C220 466 520 474 800 476S1380 470 1600 482V800H0z",'#6fb479'))
    A=[(136,566,.82,'#e9eef0','#c9d6d9',slate,'#47808a','#a5310f',0),(420,560,.8,'#f0cf98','#d3aa6c','#4a3f55','#75647f','#0f3d36',1),(716,564,.8,'#7f9cc0','#5f7da3','#3a4f57','#54707a','#ffd38a',2),(1150,562,.8,'#fff9ee','#d5e0db','#8f3f2c','#b4563c','#17406d',0),(1336,560,.8,'#c25c42','#a1452f','#3a4f57','#54707a','#fff9ee',2),(1530,566,.8,'#cfe0c3','#a9c39b',slate,'#47808a','#a5310f',1)]
    B_=[(286,700,1.14,'#f2b8a0','#d6937a',pine2,'#2f7a68','#0f3d36',1),(640,704,1.16,'#fff9ee','#d5e0db',slate,'#47808a','#c4272b',0),(1000,702,1.14,'#eaa63c','#c8832a','#4a3f55','#75647f','#0f3d36',2),(1372,704,1.16,'#9fc7cf','#79a9b3','#8f3f2c','#b4563c','#fff9ee',0)]
    for a in [(284,556,.66,1,0),(566,552,.7,1,2),(866,554,.7,-1,1),(1022,554,.7,-1,0),(1246,552,.66,-1,0),(1436,554,.68,-1,3),(16,560,.72,1,1)]: L.append(tree(*a))
    for i,h in enumerate(A): L.append(house(*h)); YARDS.append((h[0]+[70,82,84,82,84,0][i],h[1]+26,.74,[0,1,2,0,1,0][i])) if i<5 else None
    # front walks
    L.append(P("M0 590C260 572 600 580 900 582S1400 576 1600 588V800H0z",'#57a36c'))
    for h in A: L.append(P(poly([(h[0]-9,h[1]+2),(h[0]+9,h[1]+2),(h[0]+17,596),(h[0]-15,596)]),sand))
    for a in [(470,684,1.0,1,1),(826,688,1.05,1,0),(1190,686,1.05,-1,3),(1574,690,1.2,-1,0),(64,690,1.2,1,2)]: L.append(tree(*a))
    for i,h in enumerate(B_): L.append(P(poly([(h[0]-13,h[1]+3),(h[0]+13,h[1]+3),(h[0]+30,752),(h[0]-26,752)]),sand)); L.append(house(*h)); YARDS.append((h[0]+[122,128,124,126][i],h[1]+34,1.12,[2,0,1,2][i]))
    L.append(P("M0 752H1600V764H0z",'#efe6d2')+P("M0 764H1600V800H0z",'#4d5f63')+f'<path stroke="{gold}" stroke-width="3" stroke-dasharray="34 26" d="M0 784H1600"/>')
    L.append(walker(846,750,56,orange,'#33424f','#8a5a3c',-1,'#2b1d16')+walker(874,751,34,gold2,'#33424f','#8a5a3c',-1,'#2b1d16')+wheel(174,748,54,'#3c7f88','#e8b48f','#6b4a32',1)+walker(1226,749,56,white,'#2f5c62','#c98d63',-1,'#3a2a20')+dog(1184,750,1.2,'#8b5a3c')+walker(528,748,54,'#7f9cc0','#33424f','#5b3a28',1,'#1d1512'))
    glow=''.join(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>' for x,y,w,h in GLOW)
    S=''.join(f'<g class="ys" id="ys{i}" transform="translate({n(x)} {n(y)}) scale({k})"><g class="pop">{ysign(kd)}</g></g>' for i,(x,y,k,kd) in enumerate(YARDS))
    return '<rect class="day" width="1600" height="800" fill="#bfe3ea"/>'+''.join(L[:3])+'<rect class="nightsky" width="1600" height="470" fill="#4366bd"/>'+''.join(L[3:])+'<rect class="shade" width="1600" height="800" fill="#4a5aa0"/>'+'<g class="stars" fill="#fff6dc">'+''.join(f'<circle cx="{n(a)}" cy="{n(b)}" r="{n(random.uniform(.9,2.2))}"/>' for a,b in [(random.uniform(10,1590),random.uniform(8,290)) for _ in range(70)] if not(570<a<1120 and b>120))+'</g>'+f'<g class="lit" fill="#ffe3a3">{glow}</g>'+S
STREET=street()
if __name__=='__main__':
    open('/home/claude/w/street.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 800"><style>.nightsky,.stars,.shade,.lit{{opacity:0}}</style>{STREET}</svg>')
    open('/home/claude/w/street_n.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 800"><style>.shade{{mix-blend-mode:multiply}}.ys{{opacity:0}}</style>{STREET}</svg>')
    print(len(STREET),YARDS)
