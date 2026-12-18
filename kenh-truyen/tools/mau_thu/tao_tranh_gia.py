import sys, random
from PIL import Image, ImageDraw, ImageFilter
ra=sys.argv[1]
mau=[((236,222,200),(200,180,150)),((210,220,230),(150,165,185)),((235,215,205),(190,150,140)),((225,230,210),(170,180,150)),((230,220,235),(170,160,190)),((240,230,210),(210,190,160))]
for k in range(1,7):
    a,b=mau[k-1]; img=Image.new('RGB',(1024,1024)); d=ImageDraw.Draw(img)
    for y in range(1024):
        t=y/1023; d.line([(0,y),(1023,y)],fill=tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3)))
    random.seed(k)
    for _ in range(300):
        x,y=random.randint(0,1023),random.randint(0,1023); d.line([(x,y),(x+random.randint(-60,60),y+random.randint(-8,8))],fill=(120,110,100),width=1)
    for cx in ((330,),(330,700))[k%2]:
        d.ellipse((cx-90,280,cx+90,470),fill=(245,225,205),outline=(60,50,40),width=4)
        d.rounded_rectangle((cx-150,480,cx+150,1024),60,fill=(160,140,180) if cx<500 else (120,150,130),outline=(60,50,40),width=4)
    d.text((40,40),f"TRANH {k:02d}",fill=(80,60,40),font_size=60)
    img.filter(ImageFilter.SMOOTH).save(f"{ra}/t{k:02d}.png")
