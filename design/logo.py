import glob,math,sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
def font(n):
    f=TTFont(sorted(glob.glob(f'/tmp/fonts/{n}/**/*latin-400-normal.woff2',recursive=True))[0]);return f
_c={}
def glyph(n,ch,x,y,size,rot=0,sx=1):
    f=_c.setdefault(n,font(n));gs=f.getGlyphSet();g=f.getBestCmap()[ord(ch)];p=SVGPathPen(gs,lambda v:'%.1f'%v)
    k=size/f['head'].unitsPerEm;a=math.radians(rot);c,s=math.cos(a)*k,math.sin(a)*k
    gs[g].draw(TransformPen(p,(c*sx,s*sx,s,-c,x,y)));return p.getCommands(),gs[g].width*k*sx
