import sys,re;sys.path.insert(0,'/tmp/nl')
import page
css=re.search(r'<style>(@font-face.*?)\*\{',open('/tmp/nl/sheet.html',encoding='utf-8').read(),re.S)[1]
A2=page.AURA.replace('id="rings"','style="position:absolute;left:880px;top:260px;width:1900px;translate:-50% -50%;overflow:visible"')
for i,c in enumerate(('#3343FF','#3D4DFF','#4D5DFF','#6B79FF')):A2=A2.replace(f'class="r r{i}"',f'fill="{c}"')
P=page.PALS
for c,s in(('p1','left:655px;top:44px'),('p2','right:44px;top:110px'),('p3','left:668px;top:272px')):P=P.replace(f'class="pal {c}"',f'style="position:absolute;width:80px;{s}"')
h=f'''<meta charset="utf-8"><style>{css}*{{box-sizing:border-box}}body{{margin:0}}main{{width:1200px;height:420px;border-radius:32px;overflow:hidden;position:relative;background:#2B3BFF;color:#fff;font-family:M;font-weight:600}}</style><main>{A2}{P}
<div style="position:absolute;left:60px;top:58px">{page.LOGO.replace("<svg ",'<svg style="width:560px;display:block" ')}<p style="font-size:40px;line-height:1.35;margin:18px 0 0;white-space:nowrap">รีแคปทั้งปีของคุณกับ AI</p><p style="font-size:25px;margin:6px 0 0;font-weight:400">Your year with AI, in one card</p></div>
<div style="position:absolute;left:778px;top:28px;width:290px;height:505px;rotate:5deg"><img src="/home/claude/my-aura/site/art/pack.webp" style="width:100%">{page.MY.replace('id="my"','style="position:absolute;left:14%;width:72%;top:9%;height:15%"')}</div></main>'''
open('/tmp/nl/bnr.html','w',encoding='utf-8').write(h)
