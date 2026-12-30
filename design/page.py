"""writes site/index.html's drawings: logo, pack lettering, friends"""
from marks import *
from art import run
import re
def r1(s): return re.sub(r'-?\d+\.\d+',lambda m:('%.1f'%float(m[0])).rstrip('0').rstrip('.'),s)
LOGO=r1(f'<svg viewBox="6 6 862 236" aria-hidden="true">{my_aura("#fff",ORANGE)}</svg>'.replace('fill="#fff"/><path d="M','fill="#fff"/><path d="M'))
MY=r1(f'<svg id="my" viewBox="0 0 330 200" aria-hidden="true">{run("My",165,148,186,CREAM,9,rot=(-5,5))}</svg>')
def pal(f,body,look,kind,m=NAVY):
    e={'open':eyes(y=134,d=33,rx=22,ry=27,look=look)+mouth(y=170,k=1.1,f=m),
       'glad':''.join(f'<path d="M{x-20} 140Q{x} 104 {x+20} 140Q{x+10} 146 {x+9} 138Q{x} 122 {x-9} 138Q{x-10} 146 {x-20} 140Z" fill="{m}"/>' for x in(62,128))+mouth(y=160,k=1.35,f=m,cx=95),
       'wow':eyes(y=126,d=33,rx=23,ry=29,look=look)+f'<ellipse cx="{100+look[0]}" cy="180" rx="11" ry="14" fill="{m}"/>'}[kind]
    return r1(f'<svg class="pal {f}" viewBox="0 0 200 220" aria-hidden="true"><path d="{DROP}" fill="{body}"/>{e}</svg>')
PALS=pal('p1','#FFD23D',(8,3),'open')+pal('p2','#FF6FB5',(-7,-2),'glad')+pal('p3','#5FE3FF',(8,-7),'wow')
AURA='<svg id="rings" viewBox="-900 -900 1800 1800" aria-hidden="true">'+''.join(f'<g class="r r{i}"><path transform="scale({k}) translate(-100 -132)" d="{DROP}"/></g>' for i,k in enumerate((7.4,5.6,4.0,2.4)))+'</svg>'
T=open('/tmp/nl/index.tpl.html',encoding='utf-8').read()
for k,v in dict(LOGO=LOGO,MY=MY,PALS=PALS,RINGS=AURA).items():T=T.replace('{{'+k+'}}',v)
open('/home/claude/my-aura/site/index.html','w',encoding='utf-8').write(T)
