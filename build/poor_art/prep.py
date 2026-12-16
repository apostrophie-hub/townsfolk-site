"""Makes the two web fonts for the Poor People's Campaign pages."""
import os,subprocess
from fontTools import subset
from fontTools.ttLib import TTFont
D='/home/claude/site/work/poor-peoples-campaign/'; I=D+'img/'
def ff(n): return subprocess.run(f"fc-match -f '%{{file}}' '{n}'",shell=True,capture_output=True,text=True).stdout
def sub(src,dst,chars):
    o=subset.Options(); o.notdef_outline=True; o.notdef_glyph=True; o.layout_features=['kern','liga','calt','ccmp','locl','mark']; o.flavor='woff'; o.hinting=False; f=TTFont(src); s=subset.Subsetter(o); s.populate(text=chars); s.subset(f); f.flavor='woff'; f.save(dst); print(dst.split('/')[-1],os.path.getsize(dst)//1024,'KB')
L=''.join(chr(i) for i in range(32,127))+'’‘“”–…·©éñáíóú¿¡'
sub(ff('Anton'),D+'fonts/anton.woff',L)
it=subprocess.run("fc-list | grep -i 'Crimson' | grep -i 'Italic' | grep -vi 'semi\\|bold' | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip() or ff('Crimson Text:italic'); print(it); sub(it,D+'fonts/song-italic.woff',L)
