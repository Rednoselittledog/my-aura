from PIL import Image,ImageChops
import numpy as np
a=Image.open('/tmp/nl/pack.png').convert('RGBA');bb=a.getbbox();print(bb)
a=a.crop(bb).resize((605,1054),Image.LANCZOS);D='/home/claude/my-aura/site/art/'
a.save(D+'pack.webp',quality=80,method=6,alpha_quality=80)
g=Image.open('/tmp/nl/gloss.png').convert('RGBA').crop(bb).resize((605,1054),Image.LANCZOS);n=np.asarray(g).astype(float)/255
al=np.clip((n[...,:3].mean(2)-.17)*1.3,0,1)*n[...,3];h,w=al.shape
# only over the place where the name is printed, and soft at its ends
y=np.arange(h)/h;m=np.clip((y-.075)/.02,0,1)*np.clip((.25-y)/.02,0,1);al*=m[:,None]
o=np.dstack([np.full((h,w),255),np.full((h,w),240),np.full((h,w),255),al*235]).astype('uint8')
Image.fromarray(o,'RGBA').save(D+'gloss.webp',quality=70,method=6,alpha_quality=60)
import os;print(os.path.getsize(D+'pack.webp'),os.path.getsize(D+'gloss.webp'))
