import sys,os
from PIL import Image, ImageOps
src=sys.argv[1]; out=sys.argv[2]
hero=['43','46','01','66','06','03','31']
gal=['01','46','06','02','03','14','26','04','24','07','15','31','38','35','20','29','05','33','30','25','37','36','16','12','13','08','11','10','65','67','68','76','64']
names={}
for n in sorted(set(hero+gal)):
    im=Image.open(f'{src}/limone-airbnb-{n}.jpg'); im=ImageOps.exif_transpose(im).convert('RGB')
    for w,suf in ((2000,'xl'),(1200,'l'),(640,'s')):
        c=im.copy(); 
        if c.width>w: c=c.resize((w,round(c.height*w/c.width)),Image.LANCZOS)
        c.save(f'{out}/chalet-bizet-{n}-{suf}.jpg',quality=78,optimize=True,progressive=True)
    names[n]=im.size
print(names)
