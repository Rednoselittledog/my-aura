import sys,re,math;sys.path.insert(0,'/tmp/nl')
import page
from marks import *
css=re.search(r'<style>(@font-face.*?)\*\{',open('/tmp/nl/sheet.html',encoding='utf-8').read(),re.S)[1]
A='/tmp/post/n/';PACK=sys.argv[1] if len(sys.argv)>1 else '/tmp/nl/pack-hi.png'
def rings(x,y,w,cols=('#3343FF','#3D4DFF','#4D5DFF','#6B79FF')):
    o=page.AURA.replace('id="rings"',f'style="position:absolute;left:{x}px;top:{y}px;width:{w}px;translate:-50% -50%;overflow:visible"')
    for i,c in enumerate(cols):o=o.replace(f'class="r r{i}"',f'fill="{c}"')
    return o
def pal(n,style):
    m=re.findall(r'<svg class="pal p\d".*?</svg>',page.PALS,re.S)[n-1]
    return re.sub(r'class="pal p\d"',f'style="position:absolute;{style}"',m,count=1)
LOGO=page.LOGO.replace('<svg ','<svg class="lg" ',1)
LOGOB=LOGO.replace('#fff"/>','#2B3BFF"/>').replace('fill="#fff"','fill="#2B3BFF"')
def fixeyes(s):return s
def bar(blue=True):
    return f'<div class="bar">{LOGO if blue else LOGOL}<span class="free">ฟรี</span><span class="duo"><img src="/tmp/post/page.svg"><img src="/tmp/post/maker-light.svg"></span></div>'
# the logo with blue letters for the lime pictures: only the letters change, the A keeps its white eyes
LOGOL='<svg class="lg" viewBox="6 6 862 236">'+my_aura('#2B3BFF',ORANGE)+'</svg>'
def pack(w,x,y,name='ปลานิล',rot=0,body=False,open_=False,extra=''):
    """the pack as a picture, with a name in its slot. open_: the top seal is off and the mouth is open"""
    h=w*1054/605;z=h*.112
    clip=''
    if open_:
        n=26;pts=[f'{100*i/n:.2f}% {(.071+(.01 if i%2 else 0))*100:.2f}%' for i in range(n+1)];clip='clip-path:polygon('+','.join(pts)+',100% 100%,0 100%);'
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;rotate:{rot}deg;{extra}"><div style="position:absolute;inset:0;{clip}"><img src="{PACK}" style="width:100%;height:100%;display:block"><span class="nm" data-w="{w*.78}" style="font-size:{z}px;top:{h*(.17 if open_ or 1 else .163)}px">{name}</span></div></div>'
def seal(w,x,y,rot):
    h=w*1054/605
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h*.066}px;overflow:hidden;rotate:{rot}deg"><img src="{PACK}" style="width:100%;height:{h}px;display:block"></div>'
def back(cx,cy,w,r,z=1):
    h=w*1284/912
    return f'<img src="{A}back.png" style="position:absolute;width:{w}px;left:{cx-w/2:.1f}px;top:{cy-h/2:.1f}px;rotate:{r}deg;z-index:{z}">'
def ask(cx,cy,w,r,z=5):
    # the drawn sheet is 928x952 with the card 760 wide in the middle
    W=w*928/608;h=W*952/928
    return f'<img src="{A}ask.png" style="position:absolute;width:{W:.1f}px;left:{cx-W/2:.1f}px;top:{cy-h/2:.1f}px;rotate:{r}deg;z-index:{z}">'
def phone(n,x,y,w,r=0,z=2):
    return f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;rotate:{r}deg;z-index:{z}"><img src="{A}{n}.png"></div>'
def fan(cx,cy,R,w,a0,a1,n,skip=()):
    o=''
    for i in range(n):
        if i in skip:continue
        a=a0+(a1-a0)*i/(n-1);t=math.radians(a);o+=back(cx+R*math.sin(t),cy-R*math.cos(t),w,a)
    return o
foot=lambda t='',c='':f'<div class="ft" style="{c}"><b>ติดบัฟ AI ขึ้นแรงค์ S+</b><span>{t}</span></div>'
S=[]
# 1 + 2: one picture over two, the pack stands on the seam
def joined():
    w=640;x=1080-w/2;y=800
    mouth=f'<div style="position:absolute;left:{x+8}px;top:{y+w*1.742*.066-34}px;width:{w-16}px;height:88px;border-radius:50%;background:#25105F"></div>'
    o=rings(1080,1010,3300)
    # nine places on a wide arc: eight cards face down and the open one; the ninth face-down card comes out of the pack
    for i in range(9):
        a=-72+18*i;r=math.radians(a);X=1080+905*math.sin(r);Y=1330-700*math.cos(r)
        if i==7:o+=ask(X-14,Y+24,392,11)
        else:o+=back(X,Y,292,a*.72)
    o+=mouth+back(1080,800,350,-3,1)+f'<div style="position:absolute;inset:0;z-index:4">{pack(w,x,y,open_=True)}</div>'
    o+=f'<div style="position:absolute;inset:0;z-index:6">{seal(w,x-430,y+90,-24)}</div>'
    o+=f'<div style="position:absolute;inset:0;z-index:7">{pal(1,"left:440px;top:1080px;width:150px;rotate:-8deg")}{pal(3,"left:1428px;top:1130px;width:118px;rotate:9deg")}{pal(2,"left:600px;top:430px;width:0px;rotate:8deg")}</div>'
    o+=f'<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:8">{bar()}<h1>คุยกับ AI มาทั้งปี<br><mark>คุณได้อาชีพอะไร</mark></h1></div>'
    o+=f'<div style="position:absolute;left:1080px;top:0;width:1080px;height:1350px;z-index:8"><h1 style="text-align:right;right:60px;left:auto">มีการ์ด 10 ใบ<br><mark>ผมเปิดให้ดูใบเดียว</mark></h1></div>'
    return f'<section id="j" class="p" style="width:2160px;height:1350px">{o}</section>'
S.append(joined())
def sec(id,h,cls,body):return f'<section id="{id}" class="p {cls}" style="width:1080px;height:{h}px">{body}</section>'
LR=('#CBF532','#C0EB28','#B4E01C','#A9D612')
S.append(sec('p3',1350,'lime',rings(540,980,2300,LR)+bar(False)+'<h1>แตะดูปีของตัวเอง<br>ทีละหน้า</h1><p class="sub">มีหน้าเล่าเรื่อง 15 แบบ แต่ละคนได้แค่หน้าที่เข้ากับปีตัวเอง</p>'+phone('gacha',38,560,356,-5)+phone('weather',686,560,356,5)+phone('race',352,520,376,0,3)+foot('ชื่อกับตัวเลขเป็นข้อมูลสมมติ')))
S.append(sec('p4',1350,'',rings(540,900,2500)+bar()+'<h1>ฉีกซองเอง<br><mark>แล้วเก็บเป็นวิดีโอได้</mark></h1><p class="sub">ยาวราว 18 วินาที ลงสตอรี่ได้เลย</p>'+phone('mid',110,540,390,-4)+phone('aura',580,540,390,4)+pal(1,'left:470px;top:1150px;width:140px;rotate:-6deg;z-index:5')+foot('ชื่อบนการ์ดเป็นข้อมูลสมมติ')))
def step(n,y,t,s,btn=''):
    return f'<div class="st" style="top:{y}px"><i>{n}</i><div><b>{t}</b><span>{s}</span></div></div>'
S.append(sec('p5',1350,'lime',rings(540,1000,2300,LR)+bar(False)+'<h1>อยากได้ของตัวเอง<br>ก๊อป ส่ง วาง</h1>'+step(1,470,'ก๊อปพรอมต์ในเว็บ','กดปุ่มเดียว')+step(2,655,'ส่งให้ AI ที่คุณใช้อยู่','ChatGPT, Gemini หรือ Claude แล้วก๊อปคำตอบ')+step(3,840,'กลับมาวาง แล้วฉีกซอง','คำตอบอยู่ในเครื่องคุณ ไม่ถูกส่งมาหาผม')+'<div class="url">my-aura-one.vercel.app</div>'+foot('ลิงก์อยู่ในโพสต์')))
# the three README pictures: same drawing, lower
S.append(sec('r1',1130,'rd',rings(540,860,2300)+bar()+'<h1>รีแคปทั้งปีกับ AI<br><mark>แตะดูทีละหน้า</mark></h1>'+phone('race',60,440,460)+phone('gacha',560,440,460)+'<p class="note">ชื่อกับตัวเลขเป็นข้อมูลสมมติ</p>'))
w=620;S.append(sec('r2',1130,'rd',rings(540,860,2300)+bar()+'<h1>ท้ายเรื่องมีซอง<br><mark>ต้องฉีกเอง</mark></h1>'+f'<div style="position:absolute;left:{540-w/2+8}px;top:{690+w*1.742*.066-34}px;width:{w-16}px;height:88px;border-radius:50%;background:#25105F"></div>'+back(540,700,380,4,1)+f'<div style="position:absolute;inset:0;z-index:4">{pack(w,540-w/2,690,open_=True)}{seal(w,-150,770,-24)}</div>'+pal(1,'left:905px;top:560px;width:120px;rotate:8deg')+pal(3,'left:60px;top:930px;width:120px;rotate:-8deg;z-index:5')))
S.append(sec('r3',1190,'rd',rings(540,860,2300)+bar()+'<h1>การ์ดมี 10 แบบ<br><mark>ผมเปิดให้ดูใบเดียว</mark></h1>'+fan(540,1230,620,290,-78,78,9)+ask(540,850,430,0)))
C=f'''{css}
@font-face{{font-family:K;font-weight:900;src:url(/tmp/post/Kanit-Black.ttf)}}@font-face{{font-family:K;font-weight:600;src:url(/tmp/post/Kanit-SemiBold.ttf)}}@font-face{{font-family:K;font-weight:400;src:url(/tmp/post/Kanit-Regular.ttf)}}
*{{box-sizing:border-box;margin:0}}body{{font-family:K;color:#fff;width:2160px;background:transparent}}
.p{{position:relative;overflow:hidden;background:#2B3BFF;margin-bottom:20px}}.lime{{background:#D6FF3D;color:#2B3BFF}}.rd{{border-radius:44px}}
.bar{{position:absolute;left:60px;right:60px;top:36px;display:flex;align-items:center;gap:22px;height:76px;z-index:9}}.lg{{height:76px;display:block}}
.free{{padding:4px 24px;border-radius:99px;background:#D6FF3D;color:#0A1045;font-size:28px;font-weight:600}}.lime .free{{background:#2B3BFF;color:#fff}}
.duo{{margin-left:auto;display:flex}}.duo img{{width:62px;height:62px;border-radius:50%}}.duo img:first-child{{position:relative;z-index:1;margin-right:-11px}}.duo img:last-child{{padding:6px;background:#fff}}
h1{{position:absolute;left:60px;top:140px;font-weight:900;font-size:98px;line-height:1.26;white-space:nowrap;z-index:8}}mark{{background:none;color:#D6FF3D}}
.sub{{position:absolute;left:62px;top:400px;font-size:36px;font-weight:600}}
.ph{{position:absolute;border-radius:40px;border:9px solid #fff;overflow:hidden;background:#fff}}.ph img{{display:block;width:100%}}
.ft{{position:absolute;left:60px;right:60px;bottom:34px;display:flex;justify-content:space-between;align-items:baseline;font-size:29px;z-index:9}}.ft b{{font-weight:900}}.ft span{{font-size:24px;font-weight:600}}
.note{{position:absolute;left:0;right:0;bottom:0;padding:16px;text-align:center;font-size:28px;font-weight:600;background:#2B3BFF;z-index:7}}
.nm{{position:absolute;left:0;right:0;text-align:center;font-family:M;font-weight:600;color:#FFF7E8;white-space:nowrap;line-height:1;translate:0 -50%;rotate:-2.9deg}}
.st{{position:absolute;left:60px;right:60px;height:162px;border-radius:44px;background:#fff;color:#0A1045;display:flex;align-items:center;gap:34px;padding:0 40px}}.st i{{flex:none;width:92px;height:92px;border-radius:50%;background:#2B3BFF;color:#fff;display:grid;place-items:center;font:900 54px K}}.st b{{display:block;font-weight:900;font-size:50px;line-height:1.3}}.st span{{font-size:32px;color:#3A4270}}
.url{{position:absolute;left:60px;right:60px;top:1050px;height:140px;border-radius:99px;background:#2B3BFF;color:#fff;font-weight:900;font-size:66px;display:grid;place-items:center}}'''
open('/tmp/nl/post.html','w',encoding='utf-8').write(f'<meta charset="utf-8"><style>{C}</style>{"".join(S)}<script>document.fonts.ready.then(()=>{{for(const e of document.querySelectorAll(".nm")){{const r=document.createRange();r.selectNodeContents(e);const w=r.getBoundingClientRect().width,m=+e.dataset.w;if(w>m)e.style.fontSize=parseFloat(e.style.fontSize)*m/w+"px"}}document.body.dataset.ok=1}})</script>')
