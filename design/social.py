import sys,re;sys.path.insert(0,'/tmp/nl')
import page
from marks import *
css=re.search(r'<style>(@font-face.*?)\*\{',open('/tmp/nl/sheet.html',encoding='utf-8').read(),re.S)[1]
A2=page.AURA.replace('id="rings"','style="position:absolute;left:850px;top:340px;width:1700px;translate:-50% -50%;overflow:visible"')
for i,c in enumerate(('#3343FF','#3D4DFF','#4D5DFF','#6B79FF')):A2=A2.replace(f'class="r r{i}"',f'fill="{c}"')
P=page.PALS
for c,s in(('p1','left:560px;top:95px'),('p2','right:42px;top:215px'),('p3','left:575px;top:430px')):P=P.replace(f'class="pal {c}"',f'style="position:absolute;width:92px;{s}"')
h=f'''<meta charset="utf-8"><style>{css}*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;background:#2B3BFF;color:#fff;font-family:M;font-weight:600}}</style>{A2}{P}
<div style="position:absolute;left:64px;top:170px;width:480px">{page.LOGO.replace("<svg ",'<svg style="width:470px;display:block" ')}<p style="font-size:35px;line-height:1.42;margin:22px 0 0;white-space:nowrap">ให้ AI สรุปทั้งปีของคุณ<br>แล้วเปิดซองดูว่าได้การ์ดใบไหน</p></div>
<div style="position:absolute;left:692px;top:26px;width:328px;height:571px;rotate:5deg"><img src="/home/claude/my-aura/site/art/pack.webp" style="width:100%">{page.MY.replace('id="my"','style="position:absolute;left:14%;width:72%;top:9%;height:15%"')}</div>'''
open('/tmp/nl/social.html','w',encoding='utf-8').write(h)
