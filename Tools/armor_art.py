"""Draw the 1.8.9 biped armor nets and inventory layers at integer coordinates."""
from PIL import Image, ImageDraw
from Tools.image_utils import render_pixel_matrix

RAMPS = {
    "leather": ("#fafafa","#dddddd","#b8b8b8","#939393"),
    "chainmail": ("#ccd3ce","#8e9c9d","#667478","#475157"),
    "iron": ("#edf2ef","#bbcbd0","#8da0ad","#657985"),
    "gold": ("#fff0a1","#e8bb53","#ca933c","#94682e"),
    "diamond": ("#b7f6f3","#59d4d9","#30a6bc","#25768d"),
}
TRIM = ("#cfb78d","#907257","#714d3e","#573c36")
ICONS = {
    "helmet": ["..HHHH..",".HBBBBBS","HBBBBBBS","HSSSSBBS","HB....BS","HB....BS",".S....S.","........"],
    "chestplate": ["HB....HS","HBB..BBS","HBBBBBBS",".HBBBSB.",".BHBBBB.",".BBSSBB.",".BBBBBS.",".SSSSSS."],
    "leggings": [".HHHHHS.",".BBBBBS.",".BBBSSS.",".BB..BS.",".HB..BS.",".BB..BS.",".BS..BS.",".SS..SS."],
    "boots": ["........",".HB..HB.",".BB..BS.",".BS..BS.",".HB..HB.","HBB..BBS","HBS..BBS","SSS..SSS"],
}
ICON_TRIM = {"helmet":[(1,3),(6,3)],"chestplate":[(2,5),(3,5),(4,5),(5,5)],
             "leggings":[(2,1),(3,1),(4,1),(5,1)],"boots":[(1,4),(2,4),(5,4),(6,4)]}


def net(sheet, uv, dims, front):
    """Wrap a front panel onto the box sides, retaining its vertical coverage."""
    u,v=uv
    w,h,d=dims
    alpha=front.getchannel("A")
    for y in range(h):
        if not alpha.crop((0,y,w,y+1)).getbbox():
            continue
        for x in range(2*(w+d)):
            px=x % w
            sheet.putpixel((u+x,v+d+y),front.getpixel((px,y)))
    sheet.paste(front,(u+d,v+d))
    for i,y in enumerate((0,h-1)):
        cap=front.crop((0,y,w,y+1)).resize((w,d),Image.Resampling.NEAREST)
        sheet.paste(cap,(u+d+i*w,v))


def model(material, layer, overlay):
    sheet=Image.new("RGBA",(64,32))
    high,base,low,edge = RAMPS[material]
    metal=material!="leather"
    def panel(kind,w,h,start,end):
        face=Image.new("RGBA",(w,h))
        pen=ImageDraw.Draw(face)
        if not overlay:
            pen.rectangle((0,start,w-1,end),fill=base)
            pen.line((0,start,w-1,start),fill=high)
            pen.line((w-1,start+1,w-1,end),fill=low)
            pen.line((0,end,w-1,end),fill=edge)
            if material=="chainmail":
                for y in range(start+1,end):
                    for x in range(w):
                        k=(x+2*(y//2))%4
                        if k==0: pen.point((x,y),fill=high if y%2 else edge)
                        if k==2 and y%2: pen.point((x,y),fill=(0,0,0,0))
            elif metal:
                pen.line((1,start+1,min(w-2,3),start+1),fill=high)
                if kind=="torso":
                    pen.line((1,4,3,5),fill=low)
                    pen.line((4,5,6,4),fill=low)
                    pen.line((1,8,6,8),fill=low)
                elif kind=="leg":
                    pen.line((1,5,2,5),fill=high)
                    pen.line((1,7,3,7),fill=low)
                elif kind=="boot":
                    pen.line((0,8,2,9),fill=low)
            elif kind=="torso":
                pen.line((1,2,6,5),fill=low)
                pen.point((2,2),fill=high)
            if kind=="helmet":
                pen.rectangle((1,4,6,7),fill=(0,0,0,0))
                pen.rectangle((0,6,7,7),fill=(0,0,0,0))
        elif kind in ("torso","waist","boot","helmet","arm"):
            y={"torso":9,"waist":10,"boot":6,"helmet":2,"arm":4}[kind]
            pen.line((0,y,w-1,y),fill=TRIM[2])
            pen.point((w//2,y),fill=TRIM[0])
        return face
    if layer==1:
        head=panel("helmet",8,8,0,7)
        net(sheet,(0,0),(8,8,8),head)
        # Protect the sides and occiput while keeping the face aperture open.
        if not overlay:
            pen=ImageDraw.Draw(sheet)
            for x,width,height in [(0,8,6),(16,8,6),(24,8,7)]:
                pen.rectangle((x,11,x+width-1,8+height),fill=low)
                pen.line((x,8+height,x+width-1,8+height),fill=edge)
        net(sheet,(16,16),(8,12,4),panel("torso",8,12,0,10))
        net(sheet,(40,16),(4,12,4),panel("arm",4,12,0,5))
        net(sheet,(0,16),(4,12,4),panel("boot",4,12,5,11))
    else:
        net(sheet,(16,16),(8,12,4),panel("waist",8,12,9,11))
        leg=panel("leg",4,12,0,10)
        if overlay: ImageDraw.Draw(leg).line((0,6,3,6),fill=TRIM[2])
        net(sheet,(0,16),(4,12,4),leg)
    return sheet


def textures():
    result={}
    for material,ramp in RAMPS.items():
        for overlay in ([False,True] if material=="leather" else [False]):
            suffix="_overlay" if overlay else ""
            for layer in (1,2):
                path=f"assets/minecraft/textures/models/armor/{material}_layer_{layer}{suffix}.png"
                result[path]=model(material,layer,overlay)
            for name,rows in ICONS.items():
                sprite=render_pixel_matrix(rows,dict(zip("HBS",(ramp[0],ramp[1],ramp[3]))))
                if overlay:
                    sprite=Image.new("RGBA",(8,8))
                    for i,point in enumerate(ICON_TRIM[name]):
                        sprite.putpixel(point,tuple(bytes.fromhex(TRIM[0 if i==1 else 2][1:]))+(255,))
                elif material=="chainmail":
                    for x,y in ((2,2),(5,4),(2,6)):
                        if sprite.getpixel((x,y))[3]: sprite.putpixel((x,y),(0,0,0,0))
                canvas=Image.new("RGBA",(16,16))
                canvas.paste(sprite,(4,4))
                result[f"assets/minecraft/textures/items/{material}_{name}{suffix}.png"]=canvas
    return result
