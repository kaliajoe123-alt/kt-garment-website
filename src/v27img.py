# v27 pictures: python3 v27img.py <numbered source folder> <out img folder>
# sources (Joe's Dropbox: Portfolio ຄັດຈາກແຊັດ 1,2,5,6,7 + Customer Mockups + JO folders) are listed in CROPS; originals stay out of the repo
import sys,glob
from PIL import Image,ImageDraw,ImageOps
S,O=sys.argv[1:3]
kt=Image.open('/mnt/project-files/website/img/kt_logo.png').convert('RGBA')
def badge(im):
    W,H=im.size;cw=min(W,H*1.25);ch=cw/1.25;x=int((W-cw)/2+cw*.03);y=int((H+ch)/2-ch*.03)
    l=kt.copy();l.thumbnail((int(cw*.12),999),Image.LANCZOS);p=int(cw*.014)
    b=Image.new('RGBA',(l.width+2*p,l.height+2*p),(0,0,0,0));ImageDraw.Draw(b).rounded_rectangle((0,0,b.width-1,b.height-1),p,fill=(255,255,255,235));b.alpha_composite(l,(p,p))
    im=im.convert('RGBA');im.alpha_composite(b,(x,y-b.height));return im.convert('RGB')
CROPS={ # key:(source number, left, top, right, bottom)
'customs':(12,0,.12,1,.93),'phubia':(11,0,.47,1,1),'aicha':(13,0,.18,1,.68),'waancap':(15,.08,0,.86,.5),
'chef2':(18,0,.08,.85,.438),'dao':(20,0,.08,1,.64),'dao2':(21,0,.08,1,.64),'home':(27,.08,.04,.92,.408),'sn':(26,0,.12,1,.8),
'sia':(6,0,.14,1,.86),'siri':(9,0,0,1,1),'hydro':(10,0,.075,1,.53),'waterpia':(1,0,.065,1,.505),'richlao':(2,0,.065,1,.505),'svs':(3,0,.17,.452,.82),
'taf':(32,0,0,1,.83),'gtsez':(34,0,.065,1,.505),'shichida':(31,0,0,1,1)}
for k,(n,a,b,c,d) in CROPS.items():
    im=ImageOps.exif_transpose(Image.open(glob.glob(f'{S}/{n:02d}.*')[0])).convert('RGB');W,H=im.size
    im=im.crop((int(a*W),int(b*H),int(c*W),int(d*H)))
    if k in('sia','svs'): w=max(im.width,int(im.height*1.25));im=ImageOps.pad(im,(w,int(w/1.25)),color=im.getpixel((3,3)))   # card is 5:4
    im=badge(im);im.thumbnail((1000,1000),Image.LANCZOS)
    im.save(f'{O}/g_n_{k}.jpg',quality=84,optimize=True,progressive=True)
    im.thumbnail((640,640),Image.LANCZOS);im.save(f'{O}/t/g_n_{k}.webp',quality=78,method=6)
