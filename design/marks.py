from logo import *
NAVY,BLUE,LIME,PINK,ORANGE,VIOLET,CREAM,YEL='#0A1045','#2B3BFF','#D6FF3D','#FF4FA3','#FF8A3D','#7A3BFF','#FFF7E8','#FFD23D'
A='M106 2C120 3 126 14 132 28C146 62 172 118 184 166C191 194 179 214 157 216C136 218 129 203 124 190C119 176 81 176 76 190C71 203 64 218 43 216C21 214 9 194 16 166C28 118 58 62 74 28C82 12 90 1 106 2Z'
DROP='M104 3C116 5 121 18 128 32C146 70 184 98 184 142C184 188 148 217 100 217C52 217 16 188 16 142C16 98 56 76 78 32C86 16 92 1 104 3Z'
def eyes(y=122,d=28,rx=17,ry=21,w='#fff',p=NAVY,look=(2,3),cx=100):
    o=''
    for s in(-1,1):
        x=cx+s*d;o+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{w}"/><ellipse cx="{x+look[0]}" cy="{y+look[1]}" rx="{rx*.62:.1f}" ry="{ry*.64:.1f}" fill="{p}"/><circle cx="{x+look[0]+rx*.2:.1f}" cy="{y+look[1]-ry*.24:.1f}" r="{rx*.24:.1f}" fill="{w}"/>'
    return o
def mouth(y=152,f=NAVY,t=PINK,cx=100,k=1):
    return f'<path transform="translate({cx} {y}) scale({k})" d="M-19 0Q0 5 19 0Q18 24 0 24Q-18 24 -19 0Z" fill="{f}"/>'+(f'<path transform="translate({cx} {y}) scale({k})" d="M-11 17Q0 8 11 17Q7 24 0 24Q-7 24 -11 17Z" fill="{t}"/>' if t else '')
def amark(body,**k): return f'<path d="{A}" fill="{body}"/>'+(eyes(y=103,d=23,rx=16,ry=20,**{x:k[x] for x in k if x in('w','p','look')})+mouth(y=134,k=1.05,f=k.get('m',NAVY),t=k.get('t',PINK)) if k.get('face',1) else '')
def word(parts,font_='titan-one'):
    return ''.join(f'<path d="{glyph(font_,c,x,y,s,r)[0]}" fill="{f}"/>' for c,x,y,s,r,f in parts)
def scale(p,k,cx=100,cy=130,f=''): return f'<path transform="translate({cx} {cy}) scale({k}) translate({-cx} {-cy})" d="{p}" fill="{f}"/>'
def drop(body,cols,face=True,step=.2):
    o=''.join(scale(DROP,1+step*(len(cols)-i),f=c) for i,c in enumerate(cols))+f'<path d="{DROP}" fill="{body}"/>'
    return o+(eyes(y=134)+mouth(y=163) if face else '')
def text_on_arc(s,cx,cy,r,size,start,step,f,font_='titan-one',inside=False):
    o='';a=start
    for c in s:
        if c==' ':a+=step*.6;continue
        p,w=glyph(font_,c,0,0,size);
        ang=math.degrees(w/r)
        m=a+ang/2
        o+=f'<path transform="translate({cx} {cy}) rotate({m:.2f}) translate({-w/2:.1f} {-r})" d="{p}" fill="{f}"/>';a+=ang+step
    return o,a
def arc_mid(s,cx,cy,r,size,step,f,font_='titan-one'):
    _,e=text_on_arc(s,cx,cy,r,size,0,step,f,font_);return text_on_arc(s,cx,cy,r,size,-(e-step)/2,step,f,font_)[0]
def scallop(cx,cy,r,n,d,f):
    P=[]
    for i in range(n*12):
        t=2*math.pi*i/(n*12);q=r+d*math.cos(n*t);P.append(f'{cx+q*math.sin(t):.1f} {cy-q*math.cos(t):.1f}')
    return f'<path d="M{"L".join(P)}Z" fill="{f}"/>'

def my_aura(let,body,one=True,**k):
    """the lettering, one line: 790 x 250"""
    f='chango'
    g=lambda c,x,y,z,r:f'<path d="{glyph(f,c,x,y,z,r)[0]}" fill="{let}"/>'
    if one: return g('M',14,196,176,-6)+g('y',192,190,164,5)+f'<g transform="translate(316 10) rotate(-3 100 110)">{amark(body,**k)}</g>'+g('u',502,212,166,4)+g('r',635,216,166,-4)+g('a',733,214,166,5)
    return f'<g transform="translate(150 -14) scale(.86)">'+g('M',14,166,176,-6)+g('y',196,164,164,6)+'</g>'+f'<g transform="translate(0 166) ">'+f'<g transform="translate(4 0) rotate(-4 100 110)">{amark(body,**k)}</g>'+g('u',186,204,166,4)+g('r',314,208,166,-4)+g('a',410,206,166,5)+'</g>'

def aura_word(let,body,**k):
    f='chango';g=lambda c,x,y,z,r:f'<path d="{glyph(f,c,x,y,z,r)[0]}" fill="{let}"/>'
    return f'<g transform="rotate(-4 100 110)">{amark(body,**k)}</g>'+g('u',186,204,166,4)+g('r',314,208,166,-4)+g('a',410,206,166,5)
def spark(x,y,r,f): 
    q=r*.26
    return f'<path d="M{x} {y-r}Q{x+q*.4} {y-q*.4} {x+r} {y}Q{x+q*.4} {y+q*.4} {x} {y+r}Q{x-q*.4} {y+q*.4} {x-r} {y}Q{x-q*.4} {y-q*.4} {x} {y-r}Z" fill="{f}"/>'
