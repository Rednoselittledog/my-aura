from board3 import *
import base64
def ic(k,z):
    if k==1:b=f'<g transform="translate(2 2) scale(.98)">{scale(DROP,1.0,cy=217,f=PINK)}<g transform="translate(100 206) scale(.74) translate(-100 -217)"><path d="{DROP}" fill="{BLUE}"/>'+(eyes(y=140,d=38,rx=28,ry=34) if z<24 else eyes(y=136,d=33,rx=22,ry=28)+mouth(y=172,k=1.15,t=None,f='#fff'))+'</g></g>';vb='0 0 200 222'
    if k==2:b=f'<rect width="200" height="200" rx="{40 if z<24 else 52}" fill="{BLUE}"/><g transform="translate({9 if z<24 else 16} {-2 if z<24 else 6}) scale({.91 if z<24 else .84})"><path d="{A}" fill="{ORANGE}"/>'+(eyes(y=112,d=33,rx=29,ry=35) if z<24 else eyes(y=106,d=27,rx=20,ry=25)+mouth(y=142,k=1.1,t=None))+'</g>';vb='0 0 200 200'
    if k==3:b=scallop(100,100,92,10 if z<24 else 14,7,PINK)+f'<circle cx="100" cy="100" r="80" fill="{VIOLET}"/><g transform="translate(100 106) scale({.62 if z<24 else .58}) translate(-100 -125)"><path d="{DROP}" fill="{YEL}"/>'+(eyes(y=140,d=38,rx=28,ry=34) if z<24 else eyes(y=134,d=33,rx=22,ry=28)+mouth(y=170,k=1.15,t=None))+'</g>';vb='0 0 200 200'
    return f'<svg width="{z}" height="{z}" viewBox="{vb}" style="flex:none">{b}</svg>'
def tab(k,dark,z=16):
    a,b,c=('#202124','#3c4043','#e8eaed') if dark else('#dee1e6','#fff','#3c4043')
    return f'<div style="background:{a};padding:8px 10px 0;border-radius:14px 14px 0 0;width:250px"><div style="background:{b};color:{c};height:34px;border-radius:10px 10px 0 0;display:flex;align-items:center;gap:8px;padding:0 12px;font:13px system-ui;width:190px">{ic(k,z)}<span style="flex:1">My Aura</span><span>×</span></div></div>'
def mono(k,c):
    if k==1:return f'<svg width="250" height="80" viewBox="0 0 880 280"><g transform="translate(0 15)"><g transform="translate(40 58) scale(.74)">{scale(DROP,1.5,f=c)}{scale(DROP,1.3,f="var(--b)")}<path d="{DROP}" fill="{c}"/>{eyes(y=134,w="var(--b)",p=c)}{mouth(y=163,f="var(--b)",t=None)}</g>{run("My",330,172,122,c,7)}{run("Aura",648,172,122,c,7)}</g></svg>'
    if k==2:return f'<svg width="250" height="80" viewBox="0 0 890 280"><g transform="translate(0 15)">{my_aura(c,c,w="var(--b)",p=c,m="var(--b)",t=None)}</g></svg>'
    st=''.join(f'<g transform="rotate({a} 200 200)">{spark(200,341,13,"var(--b)")}</g>' for a in(-52,-26,0,26,52))
    return f'<svg width="250" height="110" viewBox="0 0 400 400">{scallop(200,200,186,18,7,c)}{arc_mid("MY AURA",200,200,116,50,4,"var(--b)","chango")}{st}<g transform="translate(200 218) scale(.72) translate(-100 -130)"><path d="{DROP}" fill="var(--b)"/>{eyes(y=134,d=30,rx=19,ry=23,w=c,p="var(--b)")}{mouth(y=165,k=1.15,f=c,t=None)}</g></svg>'
names=['1. หยดออร่า','2. ตัว A มีชีวิต','3. ตราสะสม'];bg=[NAVY,BLUE,'#FFF7E8']
big=[f'<svg width="500" height="250" viewBox="0 0 880 280"><g transform="translate(0 15)">{L1(CREAM)}</g></svg>',f'<svg width="500" height="250" viewBox="0 0 880 280"><g transform="translate(0 15)">{my_aura("#fff",ORANGE)}</g></svg>',f'<svg width="270" height="270" viewBox="0 0 400 400">{badge(VIOLET,PINK,BLUE,CREAM,YEL)}</svg>']
F='/home/claude/my-aura/src/fonts/'
css=''.join(f'@font-face{{font-family:M;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(F+f"mitr-{s}-{w}-normal.woff2","rb").read()).decode()});unicode-range:{u}}}' for w in(400,600) for s,u in(('latin','U+0-2FF'),('thai','U+0E01-0E5B')))
h=f'<style>{css}*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:#0A1045;font-family:M;width:1720px;padding:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px}}h2{{margin:0 0 12px;font-size:30px}}.b{{height:310px;border-radius:28px;display:grid;place-items:center}}.t{{display:flex;gap:16px;margin-top:20px}}.s{{display:flex;gap:18px;align-items:center;margin-top:20px;height:120px}}.s>div{{height:112px;border-radius:18px;display:grid;place-items:center;flex:1}}</style>'
for i in(1,2,3):
    h+=f'<div><h2>{names[i-1]}</h2><div class="b" style="background:{bg[i-1]}">{big[i-1]}</div><div class="t">{tab(i,0)}{tab(i,1)}</div><div class="s"><div style="background:#fff;--b:#fff;flex:none">{mono(i,NAVY)}</div><div style="background:#F1F2FA;display:flex;gap:16px;justify-content:center;align-items:center">{ic(i,16)}{ic(i,32)}{ic(i,64)}</div></div></div>'
open('sheet.html','w',encoding='utf-8').write('<meta charset="utf-8">'+h)
