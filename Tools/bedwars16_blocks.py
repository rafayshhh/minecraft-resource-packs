"""Native tile motifs for woven, cut, forged and geological materials."""
from PIL import Image, ImageDraw, ImageColor

TIMBER={"oak":"ab8557","spruce":"765537","birch":"d8c69a","jungle":"af805d","acacia":"ba6945","big_oak":"634635"}
MINERAL={"coal":"424650","gold":"e3ad46","iron":"c1b2a7","diamond":"45c9ce","emerald":"47b777","redstone":"c34449","lapis":"4577bf","quartz":"e2d6c5"}


def shift(color,amount):
    return tuple(max(0,min(255,x+amount)) for x in ImageColor.getrgb(color)[:3])


def tile(name,wool):
    im=Image.new("RGBA",(16,16))
    d=ImageDraw.Draw(im)
    def ground(color):
        d.rectangle((0,0,15,15),fill=color)
    def stroke(coords,color,level):
        d.line(coords,fill=shift(color,level))
    def grain(color):
        ground(color)
        for x,y,n in ((0,2,3),(9,1,3),(5,5,4),(13,7,2),(1,10,4),(9,13,3),(4,15,2)):
            stroke((x,y,x+n,y),color,-9)
            stroke((x+1,y-1,x+n-1,y-1),color,7)
    def masonry(color,height,offset):
        ground(shift(color,-26))
        for r,y in enumerate(range(0,16,height)):
            for x in range(-16+(offset if r%2 else 0),16,8 if height<8 else 16):
                w=8 if height<8 else 16
                d.rectangle((x+1,y,x+w-1,y+height-2),fill=shift(color,(r%2)*3))
                stroke((x+1,y,x+w-2,y),color,14)
                stroke((x+w-2,y+height-2,x+w-1,y+height-2),color,-12)
    if name.startswith("wool_colored_"):
        color=wool[name[13:]]["base"];ground(color)
        for y in range(-4,16,4):
            for x in range(-4,16,4):
                off=(y//4%2)*2
                stroke((x+off,y+2,x+off+1,y+1,x+off+2,y+1),color,9)
                stroke((x+off+1,y+3,x+off+3,y+2),color,-11)
    elif name.startswith(("planks_","log_")):
        log=name.startswith("log_")
        wood=name.split("_",1)[1].removesuffix("_top")
        color="#"+TIMBER[wood]
        if not log:
            ground(color)
            for r in range(4):
                y=r*4;x=(3+7*r)%16
                stroke((0,y+3,15,y+3),color,-33)
                stroke((x,y,x,y+2),color,-23)
                stroke(((x+2)%16,y,(x+2)%16+4,y),color,15)
                stroke(((x+6)%16,y+2,(x+6)%16+3,y+2),color,-9)
        elif name.endswith("_top"):
            ground(shift(color,-36))
            for inset,delta in ((1,4),(3,-19),(4,5),(6,-15)):
                d.rounded_rectangle((inset,inset,15-inset,15-inset),radius=2,fill=shift(color,delta))
            stroke((0,14,3,12,4,12,6,10),color,-37)
        else:
            color='#'+bytes(shift(color,-27)).hex();ground(color)
            for x,y in ((1,2),(5,7),(10,1),(14,10)):
                stroke((x,0,x,y,x-1,y+1,x-1,15),color,-30)
                stroke((x+1,y+1,x+1,y+5),color,21)
    elif name.endswith("_ore"):
        color="#865047" if name=="quartz_ore" else "#797e86"
        grain(color);gem="#"+MINERAL[name.split("_")[0]]
        for x,y,w in ((2,3,4),(10,2,3),(7,8,4),(1,12,3),(13,12,2)):
            d.polygon([(x,y+1),(x+2,y-1),(x+w,y),(x+w-1,y+3),(x+1,y+3)],fill=shift(gem,-38))
            stroke((x,y+1,x+2,y,x+w-1,y),gem,24)
            stroke((x+1,y+2,x+3,y+1),gem,0)
    elif name.endswith("_block") or name.startswith("quartz_block"):
        color="#"+MINERAL[name.split("_")[0]];ground(color)
        d.rectangle((0,0,15,15),outline=shift(color,-22))
        stroke((1,13,1,1,13,1),color,18)
        stroke((3,4,5,2,9,2),color,10)
        stroke((5,14,14,14,14,4),color,-12)
    elif name.startswith("glass"):
        color=wool[name[6:]]["base"] if name!="glass" else "#c2e3e2"
        ground((*ImageColor.getrgb(color),64) if name!="glass" else (0,0,0,0))
        d.rectangle((0,0,15,15),outline=(*shift(color,-18),170))
        for x,y in ((2,5),(9,9)):
            d.line((x,y,x+3,y-3),fill=(*shift(color,24),155))
    elif name.startswith("bed_"):
        top=name.endswith("top");head="head" in name
        if top:
            ground("#ae4149")
            d.rectangle((1,0,2,15),fill="#c45a59");d.line((14,0,14,15),fill="#883841")
            if head:d.rounded_rectangle((2,1,13,8),radius=2,fill="#e6ded3",outline="#c7bbb1")
            else:d.line((1,13,14,13),fill="#cf7062")
        else:
            d.rectangle((0,0,15,3),fill="#aa454a");d.rectangle((0,4,15,5),fill="#876644")
            for x in ([1,12] if name.endswith("end") else [1 if head else 12]):
                d.rectangle((x,6,x+2,8),fill="#6a4e38")
    elif name=="ladder":
        for x in (2,12):
            d.rectangle((x,0,x+2,15),fill="#705037");d.line((x,0,x,15),fill="#b78b5b")
        for y in (2,10):d.rectangle((3,y,12,y+2),fill="#a07951");d.line((3,y,12,y),fill="#d2aa76")
    elif name.startswith("tnt"):
        ground("#b9473f")
        for x in (1,6,11):
            d.rectangle((x,0,x+2,15),fill="#d8644f")
            d.line((x+3,0,x+3,15),fill="#893a37")
        if name=="tnt_side":
            d.rectangle((0,5,15,10),fill="#e2d7bc")
            for x in (1,11):
                d.line((x,6,x+3,6),fill="#513d35");d.line((x+1,6,x+1,9),fill="#513d35")
            d.line((6,9,6,6,9,9,9,6),fill="#513d35")
        else:
            for y in (3,8,13):d.line((0,y,15,y),fill="#913b35")
            if name.endswith("top"):d.rectangle((6,6,9,9),fill="#493d37");d.point((7,6),fill="#dfb779")
    elif name.startswith("grass_side"):
        if name=="grass_side":grain("#89664d")
        for x,h in enumerate([4,4,5,6,4,4,3,4,5,5,4,4,6,7,4,3]):
            d.line((x,0,x,h),fill="#a5a5a5" if name.endswith("overlay") else "#887855")
    elif name.startswith("hardened_clay_stained_"):
        color=wool[name[22:]]["base"]
        ground(tuple((c+2*b)//3 for c,b in zip((161,102,78),ImageColor.getrgb(color))))
    elif name in ("brick","stonebrick","stonebrick_mossy","stonebrick_cracked","stonebrick_carved","sandstone_normal","sandstone_bottom"):
        color="#ac6953" if name=="brick" else "#d8c594" if name.startswith("sandstone") else "#81858a"
        masonry(color,4 if name=="brick" else 8,4 if name=="brick" else 8)
        if name.endswith("cracked"):stroke((9,0,7,2,8,4,6,6),color,-36)
        if name.endswith("mossy"):
            for x,y in ((1,6),(8,13),(5,7)):d.line((x,y,x+3,y-1,x+4,y),fill="#657653",width=2)
        if name.endswith("carved"):
            d.rectangle((3,3,12,12),outline=shift(color,-24));stroke((5,10,5,5,10,5,10,9,8,9),color,22)
    else:
        colors={"stone":"82868e","cobblestone":"797e83","dirt":"8e6a4f","grass_top":"9d9d9d","gravel":"848088",
                "sand":"e3d3a8","end_stone":"d5d3a0","obsidian":"363044","bedrock":"52555d",
                "sandstone_top":"e2d2a5","hardened_clay":"a36b52"}
        color="#"+colors[name];grain(color)
        if name in ("cobblestone","obsidian","bedrock","end_stone"):
            for x,y,w in ((-1,2,6),(8,1,7),(4,7,7),(-2,10,5),(11,12,5),(3,14,7)):
                stroke((x,y+2,x+2,y,x+w,y),color,12)
                stroke((x+1,y+3,x+w-2,y+3,x+w,y+2),color,-23)
    return im
