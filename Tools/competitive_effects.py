"""Native-grid particle, fire and environment drawing sources."""
import math
from PIL import Image, ImageDraw
from Tools.competitive_gui import PALETTE

TAU=math.tau


def fire(layer):
    strip=Image.new("RGBA",(8,256))
    colors=PALETTE["flame"]
    for t in range(32):
        for x in range(8):
            wave=math.sin(TAU*(x/8+t/32)+layer)
            split=math.sin(TAU*(2*x/8-t/32)+layer*2)
            height=round(3.3+1.1*wave+1.2*split)
            for depth in range(height):
                tone="tip" if depth==height-1 else "core" if depth==0 else "body"
                strip.putpixel((x,t*8+7-depth),rgb(colors[tone]))
    return strip


def rgb(hex_color):
    return tuple(bytes.fromhex(hex_color[1:]))+(255,)


def particles():
    im=Image.new("RGBA",(128,128))
    d=ImageDraw.Draw(im)
    # Cells are indexed left to right, sixteen per row. White sparks take the engine tint.
    for step in range(8):
        x=step*8
        size=1+step
        d.ellipse((x+(8-size)//2,(8-size)//2,x+(8-size)//2+size-1,(8-size)//2+size-1),fill="#b6babf")
        d.point((x+3,3),fill="#f0eeee")
        for row in (8,9,10):
            y=row*8
            r=max(1,step//2+1)
            if row==8:
                d.arc((x+4-r,y+4-r,x+3+r,y+3+r),50,335,fill="white")
                d.point((x+4,y+3),fill="#bcc2cd")
            else:
                d.line((x+4-r,y+4,x+3+r,y+4),fill="white")
                d.line((x+4,y+4-r,x+4,y+3+r),fill="white")
                if row==9:
                    d.point((x+2,y+2),fill="#b0b6c1")
    for i in range(8):
        x=i*8
        d.point((x+3,11),fill="#b6dfef")
        d.line((x+4,12,x+5,13),fill="#8cb9cd")
    d.ellipse((1,17,6,22),outline="#a3e4f7")
    d.point((2,18),fill="white")
    d.line((11,17,11,21),fill="#a6a9ad")
    d.ellipse((9,20,12,23),fill="#77665a")
    for x in (0,8):
        h=6 if x==0 else 4
        d.polygon([(x+1,30),(x+2,27),(x+3,28),(x+5,31-h),(x+6,29),(x+5,31),(x+2,31)],fill="#ff9d35")
        d.line((x+3,30,x+4,28),fill="#fff399")
    # Note, normal crit, magic crit.
    d.line((5,33,5,37),fill="white")
    d.line((5,33,7,34),fill="white")
    d.ellipse((1,36,5,39),fill="#dce3eb")
    for x,color in ((8,"#efd3ae"),(16,"#ddffff")):
        d.polygon([(x+4,32),(x+5,35),(x+7,36),(x+5,37),(x+3,39),(x+3,37),(x,36),(x+3,35)],fill=color)
        d.point((x+4,36),fill="white")
    for x,color in ((0,"#f26e7d"),(8,"#d5ab79")):
        d.polygon([(x,42),(x+2,41),(x+3,43),(x+5,41),(x+7,42),(x+6,45),(x+3,47)],fill=color)
    d.line((17,44,23,44),fill="#a2eb91")
    d.line((20,41,20,47),fill="#a2eb91")
    d.rectangle((25,41,30,46),fill="#c19071")
    d.line((26,43,29,43),fill="#594035")
    for col in range(2):
        x=col*8
        d.polygon([(x+4,48),(x+6,53),(x+4,55),(x+2,54)],fill="white")
        d.point((x+3,53),fill="#a4b6cb")
    for col in range(3):
        x=col*8
        d.line((x+2,57,x+5,59+col),fill="#d6e4ef")
    # Dedicated large soft particle occupies a four-by-four-cell region.
    for y in range(32):
        for x in range(32):
            intensity=max(0,1-math.hypot(x-15.5,y-15.5)/16)
            if intensity:
                im.putpixel((32+x,16+y),(255,255,255,round(200*intensity**2)))
    # Enchanting-table runes. Each glyph has its own stem and stepped terminals.
    for k in range(26):
        x=(k+1)%16*8
        y=(14+(k+1)//16)*8
        d.line((x+2,y+1,x+2,y+6),fill="white")
        for bit in range(5):
            if (k+1) & (1<<bit):
                d.line((x+3,y+1+bit,x+5,y+1+bit+(bit%2)),fill="#d8dce6")
    return im


def explosion():
    im=Image.new("RGBA",(128,128))
    d=ImageDraw.Draw(im)
    for frame in range(16):
        x,y=frame%4*32,frame//4*32
        radius=2+min(frame,10)
        for i in range(7):
            a=TAU*i/7
            cx=x+16+round(radius*.68*math.cos(a))
            cy=y+16+round(radius*.68*math.sin(a))
            r=max(1,round(6-frame*.29))
            color=("#ffdfa0","#ebe1cf","#bdc0c6","#8c9096")[frame//4]
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=color)
            d.line((cx-r+1,cy-1,cx-r+2,cy-2),fill="#e4e4de")
    return im


def glint():
    im=Image.new("RGBA",(32,32))
    for y in range(32):
        for x in range(32):
            v=(x+2*y)//2%16
            if v in (0,1,7):
                value={0:155,1:95,7:66}[v]
                im.putpixel((x,y),(value,value,value,255))
    return im


def liquid(kind,flow,frames):
    side=16 if flow else 8
    im=Image.new("RGBA",(side,side*frames))
    colors=PALETTE[kind]
    for t in range(frames):
        phase=TAU*t/frames
        for y in range(side):
            for x in range(side):
                a,b=TAU*x/side,TAU*y/side
                ridge=math.sin((2*b if flow else b)+phase+1.3*math.sin(a+(.0 if flow else phase)))
                detail=math.cos(2*a+b+phase)
                tone="crest" if ridge>.78 and detail>-.15 else "deep" if ridge<-.48 else "body"
                rgba=rgb(colors[tone])
                if kind=="water":
                    rgba=rgba[:3]+(173,)
                im.putpixel((x,t*side+y),rgba)
    return im


def sky():
    sun=Image.new("RGBA",(32,32))
    d=ImageDraw.Draw(sun)
    for bounds,color in (((8,8,23,23),"#b96837"),((9,9,22,22),"#ffcd77"),((11,10,21,21),"#fff2ba")):
        d.rounded_rectangle(bounds,radius=3,fill=color)
    moons=Image.new("RGBA",(128,64))
    for phase in range(8):
        for y in range(32):
            for x in range(32):
                dx,dy=(x-15.5)/10,(y-15.5)/10
                rr=1-dx*dx-dy*dy
                if rr<0:
                    continue
                lit=math.sqrt(rr)*math.cos(TAU*phase/8)-dx*math.sin(TAU*phase/8)
                if lit>0:
                    color="#aabecd" if (x-12)**2+(y-14)**2<7 or (x-18)**2+(y-19)**2<4 else "#d6e3eb"
                    moons.putpixel((phase%4*32+x,phase//4*32+y),rgb(color))
    return {"environment/sun":sun,"environment/moon_phases":moons}


def clouds():
    """A wrapped cutout field on the native cloud grid."""
    import random
    rng=random.Random(189)
    image=Image.new("RGBA",(256,256))
    d=ImageDraw.Draw(image)
    for _ in range(155):
        x,y=rng.randrange(256),rng.randrange(256)
        w,h=rng.randrange(5,20),rng.randrange(3,12)
        for dx in (0,-256):
            for dy in (0,-256):
                sx,sy=x+dx,y+dy
                d.rectangle((sx,sy+2,sx+w,sy+h),fill="white")
                d.rectangle((sx+3,sy,sx+w-2,sy+h+2),fill="white")
    return image
