"""Fonts and pictures for the three case studies from our own family of companies (Garden Park, C'Real, On The Way To Winning).
C = the work folder of the contrarian-site repository, G = a sparse clone of github.com/google/fonts, F = the films folder."""
import os,shutil
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
C='/home/claude/apostrophie-hub/contrarian-site/work/'; G='/home/claude/gf/repo/ofl/'; F='/home/claude/films/'; O='/home/claude/site/'
UNI=list(range(0x20,0x7f))+[0xa0,0xa9,0xb7,0xba,0xc9,0xe9,0x2013,0x2018,0x2019,0x201c,0x201d,0x2022,0x2026,0x2116,0x2192]
def font(src,out,**ax):
    f=TTFont(G+src); f=instancer.instantiateVariableFont(f,ax) if ax else f
    if 'gvar' in f:
        for n in f.getGlyphOrder():
            if n not in f['gvar'].variations: f['gvar'].variations[n]=[]
    o=subset.Options(); o.layout_features=['kern','liga','lnum','onum','locl','mark','ccmp']; o.flavor='woff'; o.drop_tables+=['DSIG']; s=subset.Subsetter(o); s.populate(unicodes=UNI); s.subset(f); f.flavor='woff'; f.save(O+'fonts/'+out); print(out,os.path.getsize(O+'fonts/'+out))
font('fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf','fraunces.woff',SOFT=100,WONK=1,opsz=72,wght=(500,900))
font('fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf','fraunces-italic.woff',SOFT=100,WONK=1,opsz=36,wght=500)
font('playfairdisplay/PlayfairDisplay[wght].ttf','playfair.woff',wght=(400,900))
font('playfairdisplay/PlayfairDisplay-Italic[wght].ttf','playfair-italic.woff',wght=(400,900))
def pic(src,out,w=None,q=82,box=None,mode='RGB'):
    im=Image.open(src); im=im.convert(mode)
    if box: im=im.crop(box)
    if w and im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    os.makedirs(os.path.dirname(out),exist_ok=True); im.save(out,quality=q,**({'method':6} if out.endswith('webp') else {'progressive':True,'optimize':True})); print(out.replace(O,''),im.size,os.path.getsize(out))
W=O+'work/'
# cards on the home page: frame 0 of each hover film
for k,s in (('gp','garden-park'),('creal','creal'),('otwtw','on-the-way-to-winning')):
    pic(F+f'fr_{k}/f00000.jpg',W+s+'/img/card.jpg',800,80); shutil.copy(F+f'card_{k}.mp4',W+s+'/card.mp4')
# garden park
g=C+'garden-park/'; d=W+'garden-park/'
for k in ('film.mp4','film-s.mp4'): shutil.copy(g+k,d+k)
pic(g+'img/film.jpg',d+'img/film.jpg',1600,80); pic(g+'img/kit-tall.jpg',d+'img/table.webp',1100,80,(0,90,1200,1150)); pic(g+'img/kit.jpg',d+'img/kit.webp',1800,78)
os.makedirs(d+'img/rooms',exist_ok=True)
for f in os.listdir(g+'img'):
    if f.startswith('room-'): shutil.copy(g+'img/'+f,d+'img/rooms/'+f)
shutil.copy(g+'img/house-dusk.webp',d+'img/house-dusk.webp')
for k in ('garden-park-publishing',): shutil.copy(g+f'img/l-{k}.webp',d+f'img/logo.webp')
for b in ('matthew','mark','luke','john'): shutil.copy(g+f'site/books/{b}-960.webp',d+f'img/{b}.webp')
shutil.copy(g+'img/garland.webp',d+'img/garland.webp')
# c'real
g=C+'creal/'; d=W+'creal/'
shutil.copy(F+'creal_film.mp4',d+'film.mp4'); shutil.copy(F+'creal_film_s.mp4',d+'film-s.mp4'); pic(g+'img/film.jpg',d+'img/film.jpg',1600,80)
for k in ('store','wall','hand','paper','cups','boxes','billboard','shelter','platform','cup-apart','cup-together'): pic(g+f'img/{k}.jpg',d+f'img/{k}.webp',1536,80)
for k in ('newsboy','express','hail','logo-forest','logo-paper'): shutil.copy(g+f'img/{k}.svg',d+f'img/{k}.svg')
os.makedirs(d+'img/fronts',exist_ok=True)
for f in os.listdir(g+'img/fronts'): shutil.copy(g+'img/fronts/'+f,d+'img/fronts/'+f)
# on the way to winning
g=C+'on-the-way-to-winning/'; d=W+'on-the-way-to-winning/'
shutil.copy(g+'film.mp4',d+'film.mp4'); shutil.copy(C+'otwtw.mp4',d+'film-s.mp4'); pic(g+'img/film.jpg',d+'img/film.jpg',1600,82)
pic(F+'road_hero.jpg',d+'img/hero.webp',2200,82); pic(F+'road_herom.jpg',d+'img/hero-m.webp',900,82); pic(F+'road_poster.jpg',d+'img/poster.jpg',1080,86); pic(g+'img/kit.jpg',d+'img/kit.webp',1800,80)
# the opening of the Garden Park website, on its own: no web fonts and no links to other hosts
import re
s=open(C+'garden-park/pop/index.html').read(); s=re.sub(r'<link[^>]*(fonts\.g|logos/)[^>]*>\n?','',s); os.makedirs(W+'garden-park/pop',exist_ok=True); open(W+'garden-park/pop/index.html','w').write(s); print('pop',len(s))
