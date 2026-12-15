"""The town common, drawn as flat poster shapes. One sun, at (1000, 372). Light falls from it."""
import math, random
random.seed(7)
W,H=1600,840
SUN=(1000,372)
def n(v):
    s=('%.1f'%v).rstrip('0').rstrip('.'); return '0' if s in('-0','') else s
def R(x,y,w,h): return f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z"
def P(d,f,extra=''): return f'<path fill="{f}" d="{d}"{(" "+extra) if extra else ""}/>'
def poly(pts): return 'M'+' '.join(f"{n(x)} {n(y)}" for x,y in pts)+'z'
def C(x,y,r): return f"M{n(x-r)} {n(y)}a{n(r)} {n(r)} 0 1 0 {n(2*r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2*r)} 0z"
def arch(x,y,w,h): # round topped opening, x,y = top left of bounding box
    r=w/2; return f"M{n(x)} {n(y+h)}v{n(-(h-r))}a{n(r)} {n(r)} 0 0 1 {n(w)} 0v{n(h-r)}z"
pine='#0f3d36'; pine2='#17544a'; white='#fff9ee'; shade='#d5e0db'; gold='#ffd38a'; gold2='#ffd38b'; slate='#2f5c62'; orange='#ff4a1c'
o=[]
# ---- sky rings and rays
rings=[(760,'#c9e7ea'),(640,'#d6eae4'),(530,'#e4ecd9'),(430,'#f2eac6'),(345,'#fce1ab'),(270,'#ffd08a')]
o.append('<g class="rings">'+''.join(f'<circle cx="1000" cy="372" r="{r}" fill="{c}"/>' for r,c in rings)+'</g>')
rays=''
for i in range(18):
    a=math.radians(180+i*10+2); b=math.radians(180+i*10+6.2)
    rays+=poly([(1000,372),(1000+1250*math.cos(a),372+1250*math.sin(a)),(1000+1250*math.cos(b),372+1250*math.sin(b))])
o.append(f'<path class="rays" fill="#fff" opacity=".2" d="{rays}"/>')
o.append(f'<circle class="sun" cx="1000" cy="372" r="186" fill="{orange}"/>')
# clouds: flat bars with round ends
def cloud(x,y,s,c='#fff',op=.85):
    b=lambda dx,dy,w,h:f'<rect x="{n(x+dx*s)}" y="{n(y+dy*s)}" width="{n(w*s)}" height="{n(h*s)}" rx="{n(h*s/2)}"/>'
    return f'<g fill="{c}" opacity="{op}">'+b(0,18,190,16)+b(34,4,120,18)+b(66,32,170,13)+'</g>'
o.append('<g class="clouds">'+cloud(1270,120,1)+cloud(1120,60,.62,op=.7)+cloud(640,268,.7,op=.7)+cloud(60,318,.8,op=.75)+'</g>')
# birds
def bird(x,y,s): return f"M{n(x-9*s)} {n(y-4*s)}q{n(6*s)} {n(-3*s)} {n(9*s)} {n(4*s)}q{n(3*s)} {n(-7*s)} {n(9*s)} {n(-4*s)}"
o.append(f'<path class="birds" fill="none" stroke="{pine}" stroke-width="2.6" stroke-linecap="round" d="{bird(1216,214,1.2)}{bird(1252,196,.95)}{bird(1290,222,.8)}{bird(1180,180,.7)}"/>')
# ---- hills, far to near
o.append(P("M0 420C120 372 190 350 300 374S470 330 590 352 760 408 860 396 1040 438 1150 404 1300 330 1420 352 1540 398 1600 378V620H0z",'#a4cdd2'))
o.append(P("M470 500C560 470 640 424 740 416S860 420 960 410 1140 392 1240 416 1400 452 1480 432 1560 416 1600 424V620H470z",'#b9d8d6'))
o.append(P("M0 470C90 440 170 424 280 446S470 486 600 462 780 432 900 458 1110 486 1230 456 1440 408 1600 448V640H0z",'#74b0ae'))
# lake with the sun in it
o.append(P("M0 520C200 506 420 508 640 514S900 520 980 516V560H0z",'#8fcbd6'))
g=''
for (x,y,w) in [(590,521,150),(650,529,210),(560,538,120),(760,540,120),(380,526,60),(250,533,90),(120,528,44)]:
    g+=f'<rect x="{x}" y="{y}" width="{w}" height="3.4" rx="1.7"/>'
o.append(f'<g fill="#ffe3ae">{g}</g>')
o.append(P("M196 520l0-34 22 30zM190 518l0-24-15 20z",white)+P("M170 522h54l-9 9h-36z",'#b9523a'))
# conifer line on the far shore
def pineTree(x,y,h,c,l,lit):
    w=h*.46; d='';e=''
    for k,(t,ww) in enumerate([(0,.46),(.24,.72),(.5,1)]):
        ty=y-h+h*t; by=ty+h*.44
        d+=f"M{n(x)} {n(ty)}Q{n(x+w*.12*ww)} {n(ty+h*.26)} {n(x+w*.5*ww)} {n(by)}Q{n(x)} {n(by+h*.05)} {n(x-w*.5*ww)} {n(by)}Q{n(x-w*.12*ww)} {n(ty+h*.26)} {n(x)} {n(ty)}z"
        e+=f"M{n(x)} {n(ty)}Q{n(x+lit*w*.12*ww)} {n(ty+h*.26)} {n(x+lit*w*.5*ww)} {n(by)}Q{n(x+lit*w*.22*ww)} {n(by+h*.03)} {n(x+lit*w*.1*ww)} {n(by+h*.03)}Q{n(x+lit*w*.1*ww)} {n(ty+h*.2)} {n(x)} {n(ty)}z"
    return P(R(x-h*.025,y-h*.08,h*.05,h*.1),'#5a4436')+P(d,c)+P(e,l)
far=''
for x in list(range(330,560,23))+list(range(1120,1250,21))+list(range(1350,1480,24)):
    h=34+random.random()*26
    far+=f"M{n(x)} {n(524-h)}q4 {n(h*.5)} 11 {n(h)}h-22q7 {n(-h*.5)} 11 {n(-h)}z"
o.append(P(far,'#4d8f88'))
# ---- the common
o.append(P("M0 552C180 536 420 534 700 542S1180 548 1600 534V840H0z",'#6fb479'))
o.append(P("M0 628C240 592 520 590 800 596S1380 606 1600 612V840H0z",'#57a36c'))
def tree(x,y,s,lit=1,pal=0):
    a,b,c=[('#2f8058','#49a06a','#7cc283'),('#e08a2c','#f2ab46','#ffd07a'),('#256b55','#378467','#5da784'),('#c9573a','#e2764f','#f7a277')][pal]
    t=P(f"M{n(x-5*s)} {n(y)}q{n(3*s)} {n(-24*s)} {n(1*s)} {n(-52*s)}h{n(8*s)}q{n(-2*s)} {n(28*s)} {n(3*s)} {n(52*s)}z",'#5a4436')
    body=C(x,y-84*s,36*s)+C(x-28*s,y-62*s,26*s)+C(x+28*s,y-62*s,26*s)+C(x,y-54*s,28*s)
    mid=C(x+lit*9*s,y-88*s,27*s)+C(x+lit*30*s,y-64*s,19*s)+C(x-lit*18*s,y-66*s,14*s)
    top=C(x+lit*18*s,y-95*s,12*s)+C(x+lit*37*s,y-69*s,8.5*s)+C(x-lit*8*s,y-80*s,6*s)
    return f'<ellipse cx="{n(x-lit*14*s)}" cy="{n(y+1*s)}" rx="{n(42*s)}" ry="{n(6*s)}" fill="#1c5e49" opacity=".35"/>'+t+P(body,a)+P(mid,b)+P(top,c)
def shadow(x,y,w,h=9): return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(w)}" ry="{h}" fill="#1c5e49" opacity=".35"/>'
# back row of trees
for a in [(330,574,.62,1,2),(560,570,.7,1,0),(796,574,.72,1,1),(1168,574,.74,-1,2),(1408,580,.66,-1,1),(40,596,.8,1,2)]: o.append(tree(*a))
for a in [(588,574,74,1),(612,574,56,1),(832,576,84,1),(1140,576,62,-1),(1196,576,80,-1),(1398,586,78,-1)]:
    o.append(pineTree(a[0],a[1],a[2],'#256b55','#4b977a',a[3]))

# ---- SCHOOL (brick, left). lit side = right
def school():
    x,y=78,632; b='#c25c42'; bs='#a1452f'; r='#3a4f57'
    s=shadow(x+110,y+2,150)
    s+=P(R(x,y-86,236,86),b)+P(R(x,y-86,60,86),bs)
    s+=P(poly([(x-8,y-86),(x+10,y-112),(x+226,y-112),(x+244,y-86)]),r)+P(poly([(x+150,y-86),(x+150,y-112),(x+226,y-112),(x+244,y-86)]),'#54707a')
    # centre gable with bell
    s+=P(poly([(x+78,y),(x+78,y-104),(x+118,y-140),(x+158,y-104),(x+158,y)]),'#d36f52')+P(poly([(x+78,y),(x+78,y-104),(x+96,y-120),(x+96,y)]),'#b14e37')
    s+=f'<path fill="none" stroke="{white}" stroke-width="5" stroke-linejoin="round" d="M{x+72} {y-100}l46 -42 46 42"/>'
    s+=P(R(x+104,y-170,28,30),white)+P(R(x+104,y-170,9,30),shade)+P(poly([(x+99,y-170),(x+118,y-190),(x+137,y-170)]),r)+P(arch(x+111,y-164,14,20),'#8b6b3a')+P(C(x+118,y-150,5),gold)
    s+=P(C(x+118,y-104,12),white)+f'<path stroke="{pine}" stroke-width="2" stroke-linecap="round" d="M{x+118} {y-104}v-8M{x+118} {y-104}l6 3"/>'
    win='';
    for wx in (12,38): win+=R(x+wx,y-74,18,24)+R(x+wx,y-36,18,24)
    for wx in (172,202): win+=R(x+wx,y-74,18,24)+R(x+wx,y-36,18,24)
    s+=P(win,gold)+f'<path stroke="{white}" stroke-width="2" fill="none" d="'+''.join(f"M{x+wx+9} {y+wy}v24M{x+wx} {y+wy+12}h18" for wx in(12,38,172,202) for wy in(-74,-36))+'"/>'
    s+=P(arch(x+102,y-56,32,56),pine)+P(R(x+117,y-40,2,40),white)+P(R(x+88,y-4,60,6),'#e9dcc0')+P(R(x+82,y+1,72,5),'#d6c6a4')
    return s
# ---- LIBRARY (sandstone)
def library():
    x,y=388,604; b='#f0cf98'; bs='#d3aa6c'; r=slate
    s=shadow(x+82,y+3,112)
    s+=P(R(x,y-98,168,98),b)+P(R(x,y-98,46,98),bs)
    s+=P(R(x-7,y-106,182,10),white)+P(R(x-7,y-106,52,10),shade)
    s+=P(poly([(x+2,y-106),(x+22,y-128),(x+146,y-128),(x+166,y-106)]),r)+P(poly([(x+104,y-106),(x+104,y-128),(x+146,y-128),(x+166,y-106)]),'#47808a')
    s+=P(poly([(x+42,y-104),(x+84,y-134),(x+126,y-104)]),white)+P(poly([(x+56,y-108),(x+84,y-128),(x+112,y-108)]),b)
    s+=P(f"M{x+84} {y-111}c-5 -4 -11 -5 -16 -3v-9c5 -2 11 -1 16 3c5 -4 11 -5 16 -3v9c-5 -2 -11 -1 -16 3z",pine)
    s+=P(''.join(arch(x+wx,y-84,24,56) for wx in(10,134)),pine)+P(''.join(arch(x+wx+3,y-80,18,49) for wx in(10,134)),gold)
    s+=f'<path stroke="{pine}" stroke-width="2" fill="none" d="'+''.join(f"M{x+wx+12} {y-80}v50M{x+wx+3} {y-58}h18M{x+wx+3} {y-44}h18" for wx in(10,134))+'"/>'
    s+=P(R(x+44,y-100,80,100),'#f9e2b8')+P(arch(x+64,y-74,40,74),pine)+P(arch(x+69,y-68,30,36),gold)+P(R(x+83,y-32,2,32),white)
    for cx in (48,108): s+=P(R(x+cx,y-98,12,98),white)+P(R(x+cx,y-98,4,98),shade)+P(R(x+cx-3,y-100,18,6)+R(x+cx-3,y-6,18,6),white)
    s+=P(R(x+36,y-4,96,6),white)+P(R(x+28,y+1,112,6),'#e4ddcc')
    return s
# ---- COMMUNITY AGENCY (glass and timber, welcoming)
def agency():
    x,y=622,596
    s=shadow(x+70,y+3,98,8)
    s+=P(R(x,y-66,150,66),'#3c7f88')+P(R(x,y-66,40,66),'#2b636c')
    s+=P(poly([(x-10,y-64),(x-10,y-74),(x+162,y-100),(x+162,y-86)]),white)+P(poly([(x,y-66),(x+150,y-86),(x+150,y-66)]),'#5a9ca3')
    s+=P(R(x+48,y-54,94,54),gold)+f'<path stroke="{pine}" stroke-width="2.6" fill="none" d="M{x+48} {y-54}h94v54M{x+48} {y}v-54M{x+71} {y-54}v54M{x+95} {y-54}v54M{x+119} {y-54}v54M{x+48} {y-36}h94"/>'
    # open hand / heart sign on the wall
    s+=P(C(x+21,y-40,13),white)+P(f"M{x+21} {y-32}c-12 -7 -9 -16 -4 -15c2 0 4 2 4 4c0 -2 2 -4 4 -4c5 -1 8 8 -4 15z",orange)
    s+=P(poly([(x+92,y-38),(x+100,y-48),(x+146,y-48),(x+154,y-38)]),orange)+P(R(x+100,y-48,10,10)+R(x+120,y-48,10,10)+R(x+140,y-48,6,10),white)
    s+=P(R(x+40,y-3,112,5),'#e4ddcc')
    return s
# ---- TOWN HALL, against the sun
def hall():
    x,y=1000,600
    s=shadow(x,y+4,170,11)
    # wings
    s+=P(R(x-132,y-112,264,112),white)+P(R(x-132,y-112,70,112),shade)
    s+=P(poly([(x-142,y-112),(x-112,y-144),(x+112,y-144),(x+142,y-112)]),slate)+P(poly([(x+52,y-112),(x+52,y-144),(x+112,y-144),(x+142,y-112)]),'#47808a')
    # tower
    s+=P(R(x-36,y-232,72,96),white)+P(R(x-36,y-232,24,96),shade)+P(R(x-42,y-238,84,9)+R(x-42,y-162,84,6),white)
    s+=P(C(x,y-198,22),pine)+P(C(x,y-198,18),white)+f'<path stroke="{pine}" stroke-width="3" stroke-linecap="round" d="M{x} {y-198}V{y-211}M{x} {y-198}l9 5"/>'
    # belfry and dome
    s+=P(R(x-25,y-282,50,46),white)+P(R(x-25,y-282,16,46),shade)+P(arch(x-17,y-276,13,38)+arch(x+4,y-276,13,38),pine)+P(C(x-10.5,y-250,4.5)+C(x+10.5,y-250,4.5),gold)
    s+=P(R(x-31,y-288,62,8),white)
    s+=P(f"M{x-27} {y-288}c0 -26 14 -38 27 -46c13 8 27 20 27 46z",'#3f8f80')+P(f"M{x+6} {y-288}c4 -18 2 -34 -6 -46c13 8 27 20 27 46z",'#74b9a4')
    s+=f'<path stroke="{white}" stroke-width="3.4" stroke-linecap="round" d="M{x} {y-332}v-62"/>'+P(C(x,y-397,4),gold)+f'<path class="flag" fill="{white}" d="M{x+2} {y-391}q14 -7 27 0t27 -1v28q-13 7 -27 0t-27 1z"/>'+f'<path fill="{pine2}" d="M{x+2} {y-391}q11 -6 20 -2v28q-9 -4 -20 1z"/>'
    # portico
    s+=P(R(x-62,y-100,124,100),'#e6ece6')+P(arch(x-17,y-74,34,74),pine)+P(arch(x-12,y-68,24,28),gold)+P(R(x-1,y-38,2,38),white)
    s+=P(arch(x-45,y-72,18,44)+arch(x+27,y-72,18,44),pine)+P(arch(x-42,y-69,12,38)+arch(x+30,y-69,12,38),gold)
    s+=P(poly([(x-76,y-104),(x,y-150),(x+76,y-104)]),white)+P(poly([(x-54,y-110),(x,y-142),(x+54,y-110)]),'#cfdcd6')+P(C(x,y-120,9),gold)
    s+=P(R(x-76,y-108,152,14),white)+f'<text x="{x}" y="{y-97.4}" text-anchor="middle" font-family="National Park" font-weight="800" font-size="11" letter-spacing="2.4" fill="{pine}">TOWN HALL</text>'
    for cx in(-66,-28,18,56): s+=P(R(x+cx,y-96,11,92),white)+P(R(x+cx,y-96,4,92),shade)+P(R(x+cx-3,y-97,17,5)+R(x+cx-3,y-8,17,5),white)
    # wing windows
    wins=[-122,-96,82,108]
    s+=P(''.join(arch(x+w_,y-88,15,50) for w_ in wins),pine)+P(''.join(arch(x+w_+2.5,y-85,10,44) for w_ in wins),gold)
    s+=f'<path stroke="{pine}" stroke-width="1.6" d="'+''.join(f"M{n(x+w_+2)} {y-64}h11" for w_ in wins)+'"/>'
    # steps
    s+=P(R(x-82,y-4,164,6),white)+P(R(x-92,y+1,184,6),'#eadfc8')+P(R(x-102,y+6,204,6),'#d9caa8')
    # ramp with rail, right side
    s+=P(poly([(x+92,y+12),(x+92,y+2),(x+176,y+12)]),'#eadfc8')+f'<path stroke="{pine}" stroke-width="2.4" stroke-linecap="round" fill="none" d="M{x+94} {y-18}L{x+172} {y-8}M{x+94} {y-18}v20M{x+120} {y-14.6}v20M{x+146} {y-11.2}v20M{x+172} {y-8}v20"/>'
    return s
# ---- VISITOR CENTER in the old depot
def depot():
    x,y=1226,606; b='#eaa63c'; bs='#c8832a'
    s=shadow(x+80,y+3,118,8)
    s+=P(R(x+10,y-62,146,62),b)+P(R(x+116,y-62,40,62),bs)
    s+=P(poly([(x-18,y-58),(x+30,y-102),(x+138,y-102),(x+184,y-58)]),pine2)+P(poly([(x-18,y-58),(x+30,y-102),(x+56,y-102),(x+30,y-58)]),'#2f7a68')
    s+=P(poly([(x+58,y-86),(x+83,y-116),(x+108,y-86)]),white)+P(poly([(x+67,y-88),(x+83,y-108),(x+99,y-88)]),b)+P(C(x+83,y-94,5),pine)
    s+=f'<path stroke="{white}" stroke-width="4" stroke-linecap="round" d="M{x-14} {y-56}v56M{x+32} {y-56}v56M{x+134} {y-56}v56M{x+180} {y-56}v56"/>'+f'<path stroke="{white}" stroke-width="3" fill="none" d="M{x-14} {y-42}l14 -14M{x+32} {y-42}l14 -14M{x+134} {y-42}l-14 -14M{x+180} {y-42}l-14 -14"/>'
    s+=P(R(x+40,y-46,24,22)+R(x+104,y-46,24,22),pine)+P(R(x+43,y-43,18,16)+R(x+107,y-43,18,16),gold)+P(R(x+71,y-48,26,48),pine)+P(R(x+75,y-44,18,20),gold)
    s+=P(R(x-24,y-4,214,8),'#e4d3ab')
    return s
# ---- MUSEUM, a kept house with porch and banner
def museum():
    x,y=1448,640; b='#7f9cc0'; bs='#5f7da3'
    s=shadow(x+70,y+3,110)
    s+=P(R(x,y-96,150,96),b)+P(R(x+104,y-96,46,96),bs)
    s+=P(poly([(x-12,y-94),(x+75,y-158),(x+162,y-94)]),'#4a3f55')+P(poly([(x+4,y-96),(x+75,y-148),(x+146,y-96)]),b)+P(poly([(x-12,y-94),(x+75,y-158),(x+82,y-152),(x+2,y-94)]),'#75647f')
    s+=P(R(x+112,y-172,18,40),'#b9523a')+P(R(x+109,y-176,24,7),white)
    s+=P(C(x+75,y-112,13),white)+P(C(x+75,y-112,10),gold)+f'<path stroke="{white}" stroke-width="2" d="M{x+75} {y-122}v20M{x+65} {y-112}h20"/>'
    for wx in(16,108): s+=P(R(x+wx-3,y-78,32,36),white)+P(R(x+wx,y-75,26,30),gold)+f'<path stroke="{white}" stroke-width="2" d="M{x+wx+13} {y-75}v30M{x+wx} {y-60}h26"/>'
    s+=P(R(x+58,y-64,34,64),white)+P(R(x+62,y-60,26,60),'#8f3f2c')+P(R(x+67,y-54,16,18),gold)
    s+=P(poly([(x-14,y-36),(x-4,y-46),(x+154,y-46),(x+164,y-36)]),'#4a3f55')
    s+=f'<path stroke="{white}" stroke-width="4" d="M{x-8} {y-36}v36M{x+42} {y-36}v36M{x+108} {y-36}v36M{x+158} {y-36}v36"/>'+f'<path stroke="{white}" stroke-width="2" d="M{x-8} {y-16}h50M{x+108} {y-16}h50'+''.join(f"M{x+a} {y-16}v14" for a in list(range(0,42,8))+list(range(116,156,8)))+'"/>'
    s+=P(R(x-14,y-3,178,7),'#e4ddcc')
    return s
for nm,fn in [('library',library),('agency',agency),('town',hall),('visitors',depot),('school',school),('museum',museum)]: o.append(f'<g id="b-{nm}">'+fn()+'</g>')
# ---- front lawn, paths
o.append(P("M0 676C220 640 470 640 760 652S1300 660 1600 668V840H0z",'#3f8f63'))
sand='#f7e2b4'; sand2='#e6c98d'
def ribbon(pts,ws):
    """tapered path along a smooth curve"""
    L=[];Rr=[]
    N=60
    def bez(t):
        p=pts; m=len(p)-1
        x=sum(math.comb(m,i)*(1-t)**(m-i)*t**i*p[i][0] for i in range(m+1)); y=sum(math.comb(m,i)*(1-t)**(m-i)*t**i*p[i][1] for i in range(m+1)); return x,y
    for k in range(N+1):
        t=k/N; x,y=bez(t); x2,y2=bez(min(1,t+.01)); x1,y1=bez(max(0,t-.01)); dx,dy=x2-x1,y2-y1; l=math.hypot(dx,dy)
        w=ws[0]+(ws[1]-ws[0])*t**1.3; L.append((x-dy/l*w/2*1.0,y+dx/l*w/2*.55)); Rr.append((x+dy/l*w/2*1.0,y-dx/l*w/2*.55))
    return poly(L[::2]+Rr[::-1][::2])
paths=[([(1000,612),(1000,660),(900,680),(720,716)],[40,74]), ([(474,610),(480,650),(580,660),(690,704)],[26,56]), ([(196,640),(220,690),(430,700),(650,720)],[30,60]),
       ([(716,600),(716,640),(690,660),(694,700)],[22,46]),([(1309,612),(1300,660),(1040,670),(760,714)],[26,60]),([(1522,646),(1480,720),(1140,720),(780,728)],[30,66]),([(700,716),(690,780),(560,810),(470,880)],[90,210]),([(740,722),(900,770),(1080,800),(1190,900)],[70,170])]
o.append(P(''.join(ribbon([(x,y+5) for x,y in p],w) for p,w in paths),'#2f7a55','opacity=".6"'))
o.append(P(''.join(ribbon(p,w) for p,w in paths),sand))
o.append(f'<ellipse cx="704" cy="720" rx="152" ry="31" fill="{sand}"/><ellipse cx="704" cy="720" rx="124" ry="23" fill="{sand2}"/>')
# trees and shrubs in front of the buildings
for a in [(356,640,.86,1,0),(586,634,.7,1,1),(850,640,.82,1,2),(1170,646,.8,-1,0),(1418,652,.92,-1,3),(26,690,1.25,1,0)]: o.append(tree(*a))
# bandstand
def bandstand():
    x,y=704,716
    s=P(R(x-72,y-14,144,16),white)+P(R(x-72,y-14,44,16),shade)+P(R(x-72,y-2,144,5),'#d6c6a4')
    s+=P(R(x-60,y-84,120,70),'#17544a','opacity=".28"')
    s+=f'<path stroke="{white}" stroke-width="2.4" d="M{x-62} {y-34}h124'+''.join(f"M{x+k} {y-34}v20" for k in range(-56,60,8))+'"/>'
    s+=f'<path stroke="{white}" stroke-width="6" d="M{x-62} {y-86}v74M{x-22} {y-86}v74M{x+22} {y-86}v74M{x+62} {y-86}v74"/>'
    s+=f'<path stroke="{white}" stroke-width="3.4" fill="none" d="M{x-62} {y-68}q20 -22 40 0M{x-22} {y-68}q22 -22 44 0M{x+22} {y-68}q20 -22 40 0"/>'
    s+=P(R(x-72,y-92,144,9),white)
    s+=P(f"M{x-84} {y-90}Q{x-38} {y-106} {x} {y-146}Q{x+38} {y-106} {x+84} {y-90}z",'#b9523a')+P(f"M{x+26} {y-90}Q{x+16} {y-112} {x} {y-146}Q{x+38} {y-106} {x+84} {y-90}z",'#e07a55')
    s+=P(C(x,y-149,5),gold)
    # bunting
    s+=''.join(P(poly([(x-66+k*14.6,y-83),(x-55+k*14.6,y-83),(x-60.5+k*14.6,y-71)]),[gold2,white,orange][k%3]) for k in range(9))
    return s
o.append(bandstand())
# lamp posts, benches
def lamp(x,y,s): return f'<path stroke="{pine}" stroke-width="{n(3.4*s)}" stroke-linecap="round" d="M{x} {y}v{n(-58*s)}"/>'+P(R(x-6*s,y-2*s,12*s,4*s),pine)+P(C(x,y-64*s,7*s),gold)+P(R(x-4*s,y-74*s,8*s,4*s),pine)
for a in [(450,690,1),(560,688,.95),(900,700,1),(1070,716,1.1),(1270,690,1)]: o.append(lamp(*a))
def bench(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path fill="#8b5a3c" d="M0 -20h52v5H0zM0 -12h52v5H0z"/><path stroke="{pine}" stroke-width="3" stroke-linecap="round" d="M5 -20V0M47 -20V0"/></g>'
o.append(bench(486,700)); o.append(bench(1102,724,1.1))
# ---- people. Small, plain, and everyone is here.
def walker(x,y,h,top,leg,skin,d=1,hair=None,extra=''):
    k=h/46
    s=f'<g transform="translate({n(x)} {n(y)}) scale({n(k*d) if 0 else round(k*d,3)} {round(k,3)})">'
    s+=f'<path stroke="{leg}" stroke-width="5" stroke-linecap="round" fill="none" d="M-1 -17L-5 -1M1 -17L6 -1"/>'
    s+=P("M-6 -34q6 -4 12 0l1 18h-14z",top)+f'<path stroke="{top}" stroke-width="4" stroke-linecap="round" fill="none" d="M4 -31l6 10M-4 -31l-5 11"/>'
    s+=P(C(0,-41,5),skin)+(P("M-5.2 -41a5.2 5.2 0 0 1 10.4 0q-3 -3 -10.4 0z",hair) if hair else '')+extra+'</g>'
    return s
def wheel(x,y,h,top,skin,hair,d=1):
    k=h/46
    return f'<g transform="translate({n(x)} {n(y)}) scale({round(k*d,3)} {round(k,3)})"><path stroke="{pine}" stroke-width="3" stroke-linecap="round" fill="none" d="M-9 -27v16h13l4 9h5M-13 -27h4"/>'+P("M-7 -32q6 -4 11 0l1 19h-12z",top)+f'<path stroke="#33424f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none" d="M0 -14h10l3 11"/><path stroke="{top}" stroke-width="4" stroke-linecap="round" d="M2 -28l5 9"/>'+P(C(-1,-38.5,5),skin)+P("M-6.2 -38.5a5.2 5.2 0 0 1 10.4 0q-3 -3 -10.4 0z",hair)+f'<circle cx="-3" cy="-9" r="9" fill="none" stroke="{pine}" stroke-width="2.6"/><circle cx="13" cy="-2.6" r="2.6" fill="{pine}"/></g>'
dog=lambda x,y,s,c:f'<g transform="translate({x} {y}) scale({s})"><path fill="{c}" d="M-12 -12q10 -4 18 0l4 -6 6 2 1 5 -6 2v4l-1 5h-3l-1 -6h-10l-2 6h-3l0 -7q-5 -2 -6 -8q2 3 3 3z"/></g>'
balloon=f'<path stroke="{pine}" stroke-width="1" d="M10 -21Q16 -36 12 -52"/>'+P(C(12,-60,8),orange)
o.append(walker(842,702,47,orange,'#33424f','#8a5a3c',-1,'#2b1d16'))
o.append(walker(866,704,28,gold2,'#33424f','#8a5a3c',-1,'#2b1d16',extra=''))
o.append(wheel(980,694,46,'#3c7f88','#e8b48f','#6b4a32',-1))
o.append(walker(1010,696,46,'#b9523a','#23303a','#f0c7a4',-1,'#8c8f93'))
o.append(walker(604,742,52,white,'#2f5c62','#c98d63',1,'#3a2a20'))
o.append(dog(644,744,1.15,'#8b5a3c')+f'<path stroke="{pine}" stroke-width="1.4" fill="none" d="M616 720q14 12 26 12"/>')
o.append(walker(360,690,44,'#7f9cc0','#33424f','#5b3a28',1,'#1d1512'))
o.append(walker(384,691,26,orange,'#33424f','#5b3a28',1,'#1d1512'))
o.append(walker(1216,706,48,gold2,'#33424f','#d9a077',-1,'#2b1d16'))
o.append(walker(1172,762,52,'#8f3f2c','#23303a','#f0c7a4',-1,'#c9b48a'))
o.append(walker(1238,704,31,'#3c7f88','#33424f','#d9a077',-1,'#2b1d16',extra=balloon))
o.append('<!--glow-->')
# ---- foreground: meadow edge that becomes the next band
o.append(P("M0 752C150 742 320 764 470 786S900 846 1100 800 1440 742 1600 752V842H0z",'#1f6a50'))
def grass(x,y,h,c): return f"M{n(x)} {n(y)}q{n(h*.1)} {n(-h*.7)} {n(h*.35)} {n(-h)}q{n(-h*.1)} {n(h*.6)} {n(-h*.2)} {n(h)}z"
gs='';
for i in range(64):
    x=random.choice([random.uniform(0,470),random.uniform(1130,1600)]); y=800+random.random()*30; gs+=grass(x,y,random.uniform(26,62),0)
o.append(P(gs,'#2f8058'))
def flower(x,y,r,c): return ''.join(f'<ellipse cx="{n(x+math.cos(a)*r)}" cy="{n(y+math.sin(a)*r*.8)}" rx="{n(r*.62)}" ry="{n(r*.52)}" fill="{c}"/>' for a in [k*math.tau/5-.6 for k in range(5)])+P(C(x,y,r*.42),'#8b5a3c' if c!=white else gold2)
st=[(64,772,9,gold2),(112,790,8,white),(150,768,10,orange),(206,796,8,gold2),(252,784,9,white),(316,802,9,orange),(384,806,8,white),(1216,806,8,gold2),(1278,790,9,white),(1334,774,10,orange),(1392,790,8,gold2),(1444,768,9,white),(1500,786,10,gold2),(1556,766,9,orange),(22,792,8,white),(1588,792,8,white)]
o.append(f'<path stroke="#2f8058" stroke-width="3" stroke-linecap="round" d="'+''.join(f"M{x} {y+4}V836" for x,y,_,_ in st)+'"/>')
o.append(''.join(flower(*f) for f in st))
o.append(P("M0 818C200 800 420 826 620 834S1040 842 1200 826 1460 804 1600 816V842H0z",pine))
open('/home/claude/build/lawn.txt','w').write(tree(180,250,1.9,-1,1)+tree(60,400,1.5,1,0)+pineTree(250,420,170,'#256b55','#4b977a',-1)+lamp(150,520,1.7)+bench(176,524,1.7)+tree(230,790,2,-1,3)+tree(80,850,1.5,1,2))
def strip(inner):
    return (P("M-1500 780C-200 770 120 700 240 596 320 528 420 530 520 506S760 492 900 530 1500 500 2200 540V790H-1500z",'#93c3b8')+P("M-1500 780C-200 772 130 730 250 626 340 576 560 580 800 590S1500 570 2200 590V790H-1500z",'#6fb479')+P("M-1500 782C-200 776 100 760 220 664 300 616 600 622 800 634S1500 620 2200 640V790H-1500z",'#57a36c')
 +tree(306,606,.95,1,2)+tree(650,604,.9,-1,1)+tree(716,612,1.05,-1,0)+pineTree(356,602,96,'#256b55','#4b977a',1)+pineTree(596,600,84,'#256b55','#4b977a',-1)
 +inner+P(ribbon([(474,610),(476,660),(540,690),(620,790)],[30,120]),sand)+tree(250,668,1.3,1,3)+lamp(420,668,1.15)+lamp(560,652,1.05)+bench(330,690,1.2)
 +walker(500,676,50,orange,'#33424f','#8a5a3c',-1,'#2b1d16')+walker(526,678,30,gold2,'#33424f','#8a5a3c',-1,'#2b1d16')+wheel(612,690,50,'#3c7f88','#e8b48f','#6b4a32',-1)
 +P("M-1500 790C-200 780 60 776 240 728S620 712 800 728 1500 716 2200 730V800H-1500z",'#1f6a50'))
open('/home/claude/build/strip.txt','w').write(strip(library()))
for nm,fn,cx,base,k in [('towns',hall,1000,600,.74),('schools',school,196,632,.86),('libraries',library,472,604,1),('museums',museum,1523,640,1.08),('visitors',depot,1309,606,.98),('agencies',agency,697,596,1.3)]:
    open(f'/home/claude/build/strip_{nm}.txt','w').write(strip(f'<g transform="translate({n(472-cx*k)} {n(606-base*k)}) scale({k})">'+fn()+'</g>'))
svg=f'<svg class="scene day" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">'+''.join(o)+'</svg>'
open('/home/claude/build/scene.svg','w').write(svg)
print(len(svg))

# ---- the same town at evening: afterglow, stars, lit windows, lamps coming on
import re
def night(m):
    h=m.group(0).lower()
    if len(h)==4: h='#'+''.join(c*2 for c in h[1:])
    if h=='#ffd38a': return '#ffe3a3'
    if h=='#0f3d36': return h                     # pine stays pine, so the meadow still meets the next band          # windows and lamp globes stay lit
    r,g,b=int(h[1:3],16),int(h[3:5],16),int(h[5:7],16)
    return '#%02x%02x%02x'%(min(255,int(r*.33+8)),min(255,int(g*.38+16)),min(255,int(b*.48+44)))
def evening(svg,lamps):
    svg=re.sub(r'<g class="rings">.*?</g>','@RINGS@',svg,flags=re.S)
    svg=re.sub(r'<path class="rays"[^>]*/>','',svg)
    svg=re.sub(r'<path class="birds"[^>]*/>','',svg)
    svg=re.sub(r'<circle class="sun"[^>]*/>','@SUN@',svg)
    svg=re.sub(r'<g class="clouds">(.*?)</g></g>',lambda m:'@C0@'+m.group(1)+'</g>@C1@',svg,flags=re.S)
    svg=re.sub(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b',night,svg)
    rings=[(760,'#1f3464'),(640,'#263d70'),(530,'#30457c'),(430,'#40498a'),(345,'#6a5a98'),(270,'#a66f9c'),(205,'#e28f82'),(150,'#ffb77c')]
    random.seed(11); stars=''
    for i in range(70):
        x=random.uniform(10,1590); y=random.uniform(8,330)
        if math.hypot(x-1000,y-548)<440: continue
        stars+=f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(random.uniform(.9,2.3))}" opacity="{n(random.uniform(.45,.95))}"/>'
    sky='<g transform="translate(0 176)">'+''.join(f'<circle cx="1000" cy="372" r="{r}" fill="{c}"/>' for r,c in rings)+'</g>'
    sky+=f'<g fill="#fff6dc">{stars}</g><mask id="mn"><rect x="1330" y="60" width="130" height="130" fill="#fff"/><circle cx="1408" cy="112" r="30"/></mask><circle cx="1392" cy="124" r="33" fill="#fff3cf" mask="url(#mn)"/>'
    svg=svg.replace('@RINGS@',sky).replace('@SUN@','<circle cx="1000" cy="548" r="186" fill="#ff6a3c"/>')
    svg=svg.replace('@C0@','<g class="clouds" opacity=".5">').replace('@C1@','</g>')
    svg=re.sub(r'(<g class="clouds" opacity=".5">.*?</g></g>)',lambda m:re.sub(r'fill="#[0-9a-f]{6}" opacity="[^"]+"','fill="#9a8fc0" opacity=".75"',m.group(1)),svg,flags=re.S)
    glow='<radialGradient id="lg"><stop offset="0" stop-color="#ffe3a3" stop-opacity=".85"/><stop offset=".35" stop-color="#ffd27a" stop-opacity=".34"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    for i,(x,y,k) in enumerate(sorted(lamps)):
        glow+=f'<g class="glow" style="--i:{i}"><ellipse cx="{x}" cy="{n(y+3)}" rx="{n(64*k)}" ry="{n(13*k)}" fill="#ffd27a" opacity=".2"/><circle cx="{x}" cy="{n(y-64*k)}" r="{n(50*k)}" fill="url(#lg)"/><circle cx="{x}" cy="{n(y-64*k)}" r="{n(7*k)}" fill="#fff6dc"/></g>'
    svg=svg.replace('<!--glow-->',glow)
    svg=re.sub(r' id="b-[a-z]+"','',svg)
    return svg.replace('class="scene day"','class="scene dusk"')
LAMPS=[(450,690,1),(560,688,.95),(900,700,1),(1070,716,1.1),(1270,690,1)]
dusk=evening(svg,LAMPS)
open('/home/claude/build/scene_dusk.svg','w').write(dusk)
print(len(dusk))
if __name__=='__main__':
    open('/home/claude/build/scene_test.html','w').write('<body style="margin:0;background:#bfe3ea">'+svg.replace('<svg ','<svg width="1600" ')+'<div style="background:#1f3464">'+dusk.replace('<svg ','<svg width="1600" ')+'</div>')
