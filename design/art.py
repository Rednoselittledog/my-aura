from marks import *
import sys
W,H=1000,1780
def run(s,x,y,z,f,gap,font_='chango',rot=()):
    """letters set one by one by their real edges, gap between them; centred on x"""
    from fontTools.pens.boundsPen import BoundsPen
    fo=font(font_);gs=fo.getGlyphSet();k=z/fo['head'].unitsPerEm;L=[]
    for c in s:
        g=fo.getBestCmap()[ord(c)];b=BoundsPen(gs);gs[g].draw(b);L.append((c,b.bounds[0]*k,b.bounds[2]*k))
    w=sum(b-a for _,a,b in L)+gap*(len(L)-1);X=x-w/2;o=''
    for i,(c,a,b) in enumerate(L):
        r=rot[i%len(rot)] if rot else 0
        p=glyph(font_,c,-a-(b-a)/2,0,z,0)[0]
        o+=f'<path transform="translate({X+(b-a)/2:.1f} {y}) rotate({r})" d="{p}" fill="{f}"/>';X+=b-a+gap
    return o
def art(my=False):
    o='<defs><linearGradient id="g" x1="0" y1="0" x2=".2" y2="1"><stop offset="0" stop-color="#3A12C8"/><stop offset=".5" stop-color="#7A1BE0"/><stop offset="1" stop-color="#FF2E93"/></linearGradient></defs><rect width="1000" height="1780" fill="url(#g)"/>'
    for k,c in((7.6,'#4A18D8'),(6.1,'#6A1DE6'),(4.75,'#A126F0'),(3.65,'#FF3FA6'),(2.75,'#FFD23D'),(2.15,'#2B3BFF')):
        o+=f'<path transform="translate(500 1130) scale({k}) translate(-100 -138)" d="{DROP}" fill="{c}"/>'
    # small drops, the same shape as the characters
    for x,y,r,c,a in((120,700,44,'#FFD23D',-14),(885,735,54,'#FF6FB5',12),(905,1400,44,'#FFD23D',10),(92,1330,52,'#5CE1FF',-10),(140,240,30,'#5CE1FF',-12),(870,225,36,'#FFD23D',14),(170,1545,28,'#FF6FB5',-8),(840,1575,30,'#5CE1FF',10)): o+=f'<path transform="translate({x} {y}) rotate({a}) scale({r/100}) translate(-100 -118)" d="{DROP}" fill="{c}"/>'
    o+=f'<g transform="translate(500 1135) scale(1.9) translate(-100 -118)">{amark(ORANGE)}</g>'
    o+=run('Aura',500,632,228,CREAM,8,rot=(-4,3,-4,4))
    o+=run('2026',500,1606,96,CREAM,7)
    if my:o+=run('My',500,410,228,CREAM,10,rot=(-5,5))
    return o
if __name__=='__main__':
    for n,m in(('art',0),('artmy',1)):open(n+'.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{art(m)}</svg>')
