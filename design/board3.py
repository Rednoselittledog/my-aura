from marks import *
from art import run
from board1 import svg
def badge(bg,ring,body,txt,inner,t='MY AURA'):
    st=''.join(f'<g transform="rotate({a} 200 200)">{spark(200,341,13,YEL)}</g>' for a in(-52,-26,0,26,52))
    return scallop(200,200,186,18,7,ring)+f'<circle cx="200" cy="200" r="163" fill="{bg}"/>'+arc_mid(t,200,200,116,50,4,txt,'chango')+st+f'<g transform="translate(200 218) scale(.72) translate(-100 -130)">{scale(DROP,1.24,f=inner)}<path d="{DROP}" fill="{body}"/>{eyes(y=134,d=30,rx=19,ry=23)}{mouth(y=165,k=1.15)}</g>'
L1=lambda let,cols=(VIOLET,PINK,YEL),b=BLUE:f'<g transform="translate(26 52) scale(.72)">{drop(b,cols,step=.17)}</g>'+run('My Aura'.replace(' ',''),585,176,0.001,let,0) if 0 else f'<g transform="translate(40 58) scale(.74)">{drop(b,cols,step=.17)}</g>'+run('My',330,172,122,let,7)+run('Aura',648,172,122,let,7)
L2=lambda let,b:my_aura(let,b)
fav1=lambda:f'<svg {{}} viewBox="-26 -34 252 272">{scale(DROP,1.2,f=PINK)}<path d="{DROP}" fill="{BLUE}"/>{eyes(y=140,d=32,rx=22,ry=28)}</svg>'
A16=f'<path d="{A}" fill="{{}}"/>'+eyes(y=112,d=29,rx=24,ry=30)
if __name__=='__main__':
    z='<body style="margin:0;display:grid;grid-template-columns:860px 420px;gap:6px;width:1290px;background:#fff">'
    z+=svg(860,280,f'<g transform="translate(0 15)">{L1(CREAM)}</g>',bg=NAVY)+svg(420,280,f'<g transform="translate(90 20)">{drop(BLUE,(VIOLET,PINK,YEL),step=.17)}</g>',bg=NAVY)
    z+=svg(860,280,f'<g transform="translate(0 15)">{L2(CREAM,LIME)}</g>',bg=BLUE)+svg(420,280,f'<g transform="translate(110 30)">{amark(BLUE)}</g>',bg=LIME)
    z+=svg(420,420,f'<g transform="translate(10 10)">{badge(VIOLET,PINK,BLUE,CREAM,YEL)}</g>',bg='#FFF7E8')
    open('b3.html','w').write(z)
