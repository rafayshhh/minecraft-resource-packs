"""Sixteen-pixel silhouettes. Coordinates refer to the native item quad."""
from PIL import Image, ImageDraw

# Dark rim, shadow, material, raised plane, edge light.
RAMPS = {
    "wood": ("#392a23","#70503b","#a47047","#cb9964","#f0cd98"),
    "stone": ("#282c36","#444955","#707783","#a4adb3","#d1d8d7"),
    "iron": ("#293846","#586d7a","#94a7ac","#c5d3cf","#f1f5e9"),
    "gold": ("#523124","#a5602d","#e6a744","#f6ce68","#fff4bb"),
    "diamond": ("#153d50","#156e83","#29afba","#68d9d4","#c8fff0"),
    "emerald": ("#164238","#1e7452","#31af74","#71d992","#dcffc0"),
    "leather": ("#4e4e4e","#808080","#aaaaaa","#d3d3d3","#f1f1f1"),
    "chainmail": ("#303847","#525c69","#838d98","#afbcca","#e0e8eb"),
    "ruby": ("#562537","#9c3541","#d34c4a","#e97a65","#ffd0a2"),
}
GRIP, WRAP, BRASS = "#48342e","#ab7856","#dfac67"


def gear(material, kind):
    im=Image.new("RGBA",(16,16))
    d=ImageDraw.Draw(im)
    rim, shade, base, light, high=RAMPS[material]
    def face(points):
        d.polygon(points,fill=base,outline=rim)
    if kind in ("helmet","leggings","boots","chestplate"):
        outlines={
            "helmet":[(2,5),(5,2),(11,2),(13,4),(14,7),(13,13),(10,14),(10,9),(5,9),(5,13),(2,12)],
            "chestplate":[(2,2),(5,1),(6,4),(9,4),(11,1),(14,3),(15,7),(12,8),(12,14),(9,15),(4,14),(3,8),(0,7)],
            "leggings":[(3,1),(12,1),(13,4),(12,14),(9,15),(8,8),(7,8),(6,15),(2,14)],
            "boots":[(2,4),(6,3),(7,13),(5,14),(0,14),(0,11),(2,10),(2,4)]}
        face(outlines[kind])
        if kind=="boots":
            im.alpha_composite(im.copy(),(8,0))
        mask=im.getchannel("A")
        for y in range(1,15):
            for x in range(1,15):
                if mask.getpixel((x,y)) and im.getpixel((x,y))[:3]==tuple(bytes.fromhex(base[1:])):
                    if material=="chainmail" and (x+2*(y//2))%4==0:
                        im.putpixel((x,y),(0,0,0,0))
                    elif not mask.getpixel((x-1,y-1)) or (x+y)%15==5:
                        d.point((x,y),fill=light)
                    elif x%8>=5 or y in (7,13):
                        d.point((x,y),fill=shade)
        return im
    if kind in ("sword","axe","pickaxe","hoe","shovel"):
        d.line((2,13,11,4),fill=GRIP,width=4)
        d.line((2,13,10,5),fill=WRAP,width=2)
        for x in (2,4,6):
            d.line((x-1,14-x+1,x+1,15-x+1),fill=GRIP)
        if kind=="sword":
            face([(5,9),(11,3),(15,0),(15,5),(8,12)])
            d.line((6,9,14,1),fill=high)
            d.line((8,10,14,4),fill=shade)
            d.line((3,7,9,13),fill=rim,width=3)
            d.line((3,7,9,13),fill=BRASS)
            d.point((6,10),fill=high)
        elif kind=="pickaxe":
            face([(3,1),(7,1),(12,3),(14,6),(14,12),(12,9),(11,6),(6,3),(3,3)])
            d.line((5,2,9,3,12,5),fill=light)
        elif kind=="axe":
            face([(6,2),(10,0),(12,2),(12,4),(15,5),(14,9),(12,10),(10,7),(8,7),(6,5)])
            d.line((7,2,10,1,11,2),fill=high)
            d.line((12,8,14,6),fill=light)
        elif kind=="hoe":
            face([(4,2),(9,2),(13,4),(14,7),(12,8),(10,5),(5,4)])
            d.line((5,3,9,3),fill=high)
        else:
            face([(7,5),(10,2),(14,1),(15,3),(14,7),(11,10),(8,8)])
            d.line((8,5,12,2,14,2),fill=high)
            d.line((10,8,13,5),fill=shade)
        return im
    if kind=="ingot":
        face([(1,9),(5,5),(12,3),(15,6),(14,10),(6,13),(1,12)])
        d.polygon([(2,9),(6,6),(12,4),(13,6),(6,9)],fill=light)
        d.line((3,9,6,9,13,6),fill=high)
        d.line((7,11,13,8),fill=shade)
    else:
        face([(2,5),(5,2),(11,2),(14,5),(13,9),(8,14),(6,13),(1,7)] if material=="diamond" else
             [(4,3),(7,1),(11,2),(13,5),(12,11),(8,14),(4,13),(2,10),(2,5)])
        if material=="diamond":
            d.polygon([(3,6),(6,3),(10,3),(8,6)],fill=light)
            d.polygon([(4,7),(8,7),(8,12)],fill=shade)
            d.line((2,6,7,6,11,3),fill=high)
        else:
            d.polygon([(4,5),(7,3),(10,3),(8,5),(6,11),(4,10)],fill=light)
            d.line((4,6,5,4,8,3),fill=high)
            d.line((9,12,11,10,12,6),fill=shade)
    return im


def utility(name):
    im=Image.new("RGBA",(16,16))
    d=ImageDraw.Draw(im)
    rim,shadow,metal,silver,white=RAMPS["iron"]
    def poly(points,color,edge=rim):
        d.polygon(points,fill=color,outline=edge)
    if name.startswith("bow_"):
        stage={"bow_standby":0,"bow_pulling_0":1,"bow_pulling_1":2,"bow_pulling_2":3}[name]
        tip=(2,1); foot=(14,13); elbow=(2+stage,12-stage)
        d.line([tip,elbow,foot],fill=GRIP,width=3)
        d.line([tip,(2,5),(elbow[0],elbow[1]-1),(10,13),foot],fill=WRAP)
        pull=(9+stage*2,6-stage)
        d.line([tip,pull,foot] if stage else [tip,foot],fill=silver)
        d.line((elbow[0],elbow[1]-1,elbow[0]+2,elbow[1]+1),fill=BRASS,width=2)
        if stage:
            d.line((elbow[0]-1,elbow[1]+2,*pull),fill="#d1baa1")
    elif name in ("stick","arrow","feather"):
        d.line((2,14,13,2),fill=GRIP,width=2)
        d.line((2,13,13,2),fill=WRAP)
        if name=="arrow":
            poly([(8,4),(14,1),(13,7),(11,5)],silver)
            d.line((1,12,4,10,4,13,2,15),fill=white)
        if name=="feather":
            poly([(2,12),(3,7),(7,3),(13,1),(13,5),(11,6),(12,7),(8,10),(8,11)],white)
            d.line((3,12,10,5),fill=metal)
    elif name.startswith("bucket"):
        poly([(1,5),(4,3),(12,3),(15,5),(13,13),(10,15),(4,14)],metal)
        d.ellipse((2,3,14,8),fill=shadow,outline=silver)
        d.ellipse((4,4,12,6),fill="#4e96df" if name.endswith("water") else rim)
        d.line((3,8,5,12,7,13),fill=white)
    elif name.startswith("potion"):
        splash="splash" in name
        body=[(6,5),(9,5),(10,8),(13,10),(13,13),(11,15),(5,15),(2,13),(3,10),(6,8)]
        if name=="potion_overlay":
            poly([(4,11),(7,10),(11,11),(12,13),(10,14),(5,14),(3,13)],"#e6e6e6","#bebebe")
        else:
            poly(body,"#acc7ce")
            d.polygon([(6,7),(8,7),(9,9),(12,11),(11,13),(5,14),(4,11)],fill=(0,0,0,0))
            d.line((4,10,3,12,5,13),fill=white)
            d.rectangle((7 if splash else 5,2,11 if splash else 9,5),fill=silver,outline=rim)
            d.line((8 if splash else 6,2,10 if splash else 8,2),fill=WRAP)
    elif name in ("apple","apple_golden","egg","snowball","ender_pearl","fireball","bread","beef_cooked"):
        colors={"apple":RAMPS["ruby"],"apple_golden":RAMPS["gold"],"ender_pearl":("#153b40","#186366","#358e85","#65bcab","#b6ecdb"),
                "egg":("#71604c","#af956e","#ddcaa2","#f1dfbd","#fff1da"),"snowball":RAMPS["iron"],
                "fireball":("#572b26","#a44828","#f07934","#ffae49","#ffe097"),"bread":RAMPS["wood"],"beef_cooked":("#4d302b","#784539","#a1644c","#c88b6a","#f0be8b")}
        edge,lo,mid,hi,shine=colors[name]
        bounds=(3,4,13,14) if name.startswith("apple") else (2,2,13,13)
        d.ellipse(bounds,fill=mid,outline=edge)
        d.arc(bounds,20,120,fill=lo,width=2)
        d.line((4,7,5,5,7,4),fill=hi,width=2)
        if name.startswith("apple"):
            d.line((8,5,9,1),fill=GRIP,width=2);d.line((10,3,12,2),fill="#69914d",width=2)
        elif name in ("bread","beef_cooked"):
            im=Image.new("RGBA",(16,16));d=ImageDraw.Draw(im)
            poly([(1,9),(4,6),(10,2),(13,2),(15,5),(14,8),(6,14),(3,14),(1,12)],mid,edge)
            for x,y in [(4,8),(7,6),(10,4)]:d.line((x,y,x+2,y+2),fill=hi)
            d.line((4,13,8,11,13,7),fill=lo)
        elif name=="egg":
            d.ellipse((4,1,11,8),fill=mid);d.line((5,4,7,2),fill=hi)
        elif name=="fireball":
            d.polygon([(2,9),(1,4),(4,6),(6,1),(8,4),(13,0),(12,7)],fill=mid)
            d.arc((4,5,11,12),120,340,fill=shine,width=2)
        elif name=="ender_pearl":d.arc((4,4,11,11),15,160,fill=hi)
    elif name=="string":
        for box in [(1,8,8,14),(5,4,13,11),(9,1,14,6)]:
            d.arc(box,15,345,fill=shadow,width=2);d.arc(box,150,305,fill=white)
    elif name in ("shears","flint_and_steel"):
        if name=="shears":
            for x,y in ((1,9),(6,10)):d.ellipse((x,y,x+5,y+5),outline=WRAP,width=2)
            poly([(5,10),(9,5),(14,1),(12,6),(8,10)],silver)
            d.line((8,10,6,3),fill=metal,width=2)
        else:
            d.arc((1,3,12,14),40,300,fill=silver,width=3)
            poly([(7,10),(9,5),(12,4),(15,8),(13,12),(10,14)],shadow)
    elif name=="bed":
        poly([(1,7),(10,2),(15,5),(15,9),(6,14),(1,11)],WRAP,GRIP)
        poly([(1,7),(10,2),(15,5),(6,11)],"#c54d53",GRIP)
        d.polygon([(8,4),(10,3),(13,5),(11,6)],fill=white)
        d.line((2,11,2,14),fill=GRIP,width=2);d.point((14,11),fill=GRIP)
    else:
        raise ValueError(name)
    return im
