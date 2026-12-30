import sys,subprocess,io
sys.path.insert(0,'/tmp/nl')
from sheet import ic
from marks import *
from PIL import Image
A_='/home/claude/my-aura/site/art/'
def shot(svg,w,out,bg=''):
    open('/tmp/nl/_i.html','w').write(f'<body style="margin:0;{bg}">{svg}');subprocess.run(['node','/root/tools/shot.mjs','/tmp/nl/_i.html',out,str(w),str(w)],check=True)
for z,b in((16,16),(32,32),(48,48)): shot(ic(2,z),z,f'/tmp/nl/i{z}.png')
im=[Image.open(f'/tmp/nl/i{z}.png').convert('RGBA') for z in(48,32,16)]
im[0].save('/home/claude/my-aura/site/favicon.ico',format='ICO',sizes=[(48,48),(32,32),(16,16)],append_images=im[1:])
# full squares: phones round the corners themselves
def full(z,k): return f'<svg width="{z}" height="{z}" viewBox="0 0 200 200"><rect width="200" height="200" fill="{BLUE}"/><g transform="translate(100 104) scale({k}) translate(-100 -109)"><path d="{A}" fill="{ORANGE}"/>{eyes(y=106,d=27,rx=20,ry=25)}{mouth(y=142,k=1.1)}</g></svg>'
for z,k,n in((180,.76,'touch'),(192,.76,'icon-192'),(512,.76,'icon-512'),(512,.6,'mask-512')):
    shot(full(z,k),z,f'/tmp/nl/{n}.png');Image.open(f'/tmp/nl/{n}.png').convert('RGB').quantize(64).save(A_+n+'.png',optimize=True)
