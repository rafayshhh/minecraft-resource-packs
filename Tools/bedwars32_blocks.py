"""Hand-placed 32px material motifs, seamless weave and restrained surfaces."""
from PIL import Image, ImageDraw, ImageColor
from Tools.bedwars16_blocks import TIMBER, MINERAL, shift


def tile(name,wool):
    im=Image.new('RGBA',(32,32));d=ImageDraw.Draw(im)
    def ground(c):d.rectangle((0,0,31,31),fill=c)
    def line(points,c,delta=0,width=1):d.line(points,fill=shift(c,delta),width=width)
    def grain(c):
        ground(c)
        for x,y,n in ((1,4,6),(19,2,5),(12,11,7),(27,16,4),(2,22,8),(20,26,5),(9,30,5)):
            line((x,y,x+n,y),c,-7);line((x+1,y-1,x+n-2,y-1),c,5)
    def bricks(c,h,w):
        ground(shift(c,-27))
        for row,y in enumerate(range(0,32,h)):
            for x in range(-w+(w//2 if row%2 else 0),32,w):
                d.rectangle((x+1,y+1,x+w-1,y+h-2),fill=c)
                line((x+2,y+1,x+w-2,y+1),c,15);line((x+1,y+2,x+1,y+h-3),c,7)
                line((x+3,y+h-2,x+w-1,y+h-2),c,-11)
                line((x+5,y+4,x+9,y+4),c,-5)
    if name.startswith('wool_colored_'):
        c=wool[name[13:]]['base'];ground(c)
        # Four staggered 8px yarn bundles, wrapped so every edge tiles exactly.
        for y in range(32):
            for x in range(32):
                u=(x+4*(y//8))%8;v=y%8
                delta=9 if (u,v) in ((1,3),(2,2),(3,2),(4,1),(5,1)) else -10 if (u,v) in ((2,6),(3,5),(4,5),(5,4),(6,4)) else 3 if (u+v)%8==3 else 0
                if delta:d.point((x,y),fill=shift(c,delta))
    elif name.startswith(('planks_','log_')):
        wood=name.split('_',1)[1].removesuffix('_top');c='#'+TIMBER[wood]
        if name.startswith('planks'):
            ground(c)
            for row in range(4):
                y=row*8;seam=(5+11*row)%32
                line((0,y+7,31,y+7),c,-31);line((0,y,31,y),c,13)
                line((seam,y+1,seam,y+6),c,-24);line(((seam+1)%32,y+1,(seam+1)%32,y+5),c,7)
                for x,length,dy in ((seam+4,9,3),(seam+17,7,5)):
                    for dx in range(length):d.point(((x+dx)%32,y+dy),fill=shift(c,-8 if dy==3 else 6))
            d.line((19,11,22,10,24,11,22,12,19,11),fill=shift(c,-15))
        elif name.endswith('_top'):
            ground(shift(c,-36))
            for k,delta in ((2,0),(4,12),(6,-14),(7,4),(10,-17),(11,5),(14,-13)):
                d.rounded_rectangle((k,k,31-k,31-k),radius=4 if k<10 else 2,fill=shift(c,delta))
            line((0,29,5,25,8,25,11,21),c,-33);line((24,2,23,7,25,10),c,-26)
        else:
            c='#'+bytes(shift(c,-21)).hex();ground(c)
            for x,y in ((1,4),(8,16),(16,1),(23,12),(29,22)):
                line((x,0,x,y,x-2,y+3,x-2,31),c,-31,width=2)
                line((x+2,0,x+2,y-1),c,14);line((x+1,y+4,x+1,min(31,y+14)),c,20)
                line((x+4,y+2,x+4,min(31,y+10)),c,-9)
    elif name.endswith('_ore'):
        c='#865047' if name=='quartz_ore' else '#797e86';grain(c);gem='#'+MINERAL[name.split('_')[0]]
        for x,y,w in ((3,5,7),(21,3,6),(14,15,8),(2,24,5),(26,25,5)):
            d.polygon([(x-1,y+2),(x+3,y-2),(x+w,y),(x+w-1,y+5),(x+2,y+6)],fill=shift(c,-22))
            d.polygon([(x,y+2),(x+3,y-1),(x+w-1,y),(x+w-2,y+4),(x+2,y+5)],fill=gem)
            line((x+1,y+1,x+3,y,x+w-2,y),gem,32)
            line((x+3,y+4,x+w-2,y+2),gem,-36,width=2)
            d.point((x+2,y+1),fill=shift(gem,48))
    elif name.endswith('_block') or name.startswith('quartz_block'):
        c='#'+MINERAL[name.split('_')[0]];ground(c)
        d.rectangle((0,0,31,31),outline=shift(c,-24))
        line((1,28,1,1,28,1),c,19);line((3,26,3,3,26,3),c,9)
        line((4,30,30,30,30,4),c,-16)
        line((7,8,10,5,18,5),c,7);line((23,27,27,23),c,-8)
        if name.startswith('iron'):line((5,21,10,16,18,8),c,7)
    elif name.startswith('glass'):
        c=wool[name[6:]]['base'] if name!='glass' else '#c2e3e2'
        ground((*ImageColor.getrgb(c),55) if name!='glass' else (0,0,0,0))
        d.rectangle((0,0,31,31),outline=(*shift(c,-25),180));d.line((1,29,1,1,29,1),fill=(*shift(c,4),135))
        for coords in ((5,11,11,5),(8,12,12,8),(22,25,26,21)):d.line(coords,fill=(*shift(c,20),155))
    elif name.startswith('bed_'):
        if name.endswith('top'):
            ground('#ac424d');d.rectangle((2,0,4,31),fill='#cb6767');d.line((28,0,28,31),fill='#813342')
            if 'head' in name:
                d.rounded_rectangle((5,2,26,16),radius=3,fill='#e6ded1',outline='#bfb3a9')
                d.line((7,3,24,3),fill='#fff1de');d.line((7,14,24,14),fill='#d0c5b8')
            else:
                d.line((5,26,27,26),fill='#d07870');d.line((5,28,27,28),fill='#873643')
                d.line((8,7,9,14,8,19),fill='#b74d56')
        else:
            d.rectangle((0,0,31,7),fill='#ac424d');d.line((0,1,31,1),fill='#cb6767')
            d.rectangle((0,8,31,11),fill='#896745');d.line((0,8,31,8),fill='#b08b60')
            for x in ([2,25] if name.endswith('end') else [2 if 'head' in name else 25]):
                d.rectangle((x,12,x+4,17),fill='#674a35');d.line((x,12,x,16),fill='#99734d')
    elif name=='ladder':
        for x in (4,25):
            d.rectangle((x,0,x+3,31),fill='#735038');d.line((x,0,x,31),fill='#bb8e60')
        for y in (5,21):
            d.rectangle((5,y,26,y+4),fill='#a67d51');d.line((5,y,26,y),fill='#d2ac77');d.line((6,y+4,26,y+4),fill='#614533')
            for x in (6,25):d.point((x,y+2),fill='#514335')
    elif name.startswith('tnt'):
        ground('#ac433c')
        for x in (2,10,18,26):
            d.rectangle((x,0,x+4,31),fill='#d36951');d.line((x+5,0,x+5,31),fill='#803631')
        if name=='tnt_side':
            d.rectangle((0,10,31,21),fill='#e6d9be');d.line((0,10,31,10),fill='#bdab8d')
            for x in (3,23):d.line((x,13,x+5,13),fill='#513d35',width=2);d.line((x+2,13,x+2,19),fill='#513d35',width=2)
            d.line((13,19,13,13,18,19,18,13),fill='#513d35',width=2)
        else:
            for y in (6,16,26):d.line((0,y,31,y),fill='#7e3932')
            if name.endswith('top'):
                d.rectangle((13,13,18,18),fill='#4a3a30');d.line((15,14,16,12,19,12),fill='#dfb779')
    elif name.startswith('grass_side'):
        if name=='grass_side':grain('#89664d')
        heights=[7,7,8,9,8,7,7,6,6,8,9,9,8,7,8,10,11,9,8,8,6,6,7,8,9,9,8,7,6,6,7,8]
        c='#a5a5a5' if name.endswith('overlay') else '#887855'
        for x,h in enumerate(heights):line((x,0,x,h),c);d.point((x,h),fill=shift(c,-13))
    elif name.startswith('hardened_clay_stained_'):
        c=tuple((a+2*b)//3 for a,b in zip((161,102,78),ImageColor.getrgb(wool[name[22:]]['base'])))
        ground(c)
        for x,y,w in ((5,9,7),(19,24,6)):d.line((x,y,x+w,y),fill=tuple(max(0,n-3) for n in c))
    elif name in ('brick','stonebrick','stonebrick_mossy','stonebrick_cracked','stonebrick_carved','sandstone_normal','sandstone_bottom'):
        c='#ad7058' if name=='brick' else '#d8c594' if name.startswith('sandstone') else '#81858a'
        bricks(c,8 if name=='brick' else 16,16 if name=='brick' else 32)
        if name.endswith('cracked'):
            line((18,0,15,4,17,7,14,11,14,15),c,-36);line((17,7,21,9),c,-24)
        if name.endswith('mossy'):
            for x,y in ((1,13),(18,29),(7,16)):
                d.line((x,y,x+5,y-2,x+8,y),fill='#697a55',width=2);d.line((x+3,y,x+5,y+3),fill='#546342')
        if name.endswith('carved'):
            d.rectangle((6,6,25,25),fill=shift(c,-10),outline=shift(c,-29))
            line((9,21,9,9,22,9,22,20,15,20,15,14,18,14),c,22,width=2)
    else:
        colors={'stone':'82868e','cobblestone':'797e83','dirt':'8e6a4f','grass_top':'9d9d9d','gravel':'848088','sand':'e3d3a8','end_stone':'d5d3a0','obsidian':'363044','bedrock':'52555d','sandstone_top':'e2d2a5','hardened_clay':'a36b52'}
        c='#'+colors[name];grain(c)
        if name in ('cobblestone','bedrock'):
            for x,y,w,h in ((-2,2,13,9),(14,-2,16,11),(6,14,16,11),(25,12,12,13),(-5,23,12,12),(13,28,14,8)):
                d.polygon([(x,y+2),(x+3,y),(x+w-2,y),(x+w,y+3),(x+w-1,y+h),(x+2,y+h),(x,y+h-2)],fill=shift(c,3),outline=shift(c,-22))
                line((x+2,y+2,x+4,y+1,x+w-3,y+1),c,14)
                line((x+3,y+h-1,x+w-2,y+h-1),c,-10)
        elif name in ('obsidian','end_stone'):
            for x,y,w in ((0,5,11),(18,2,10),(8,15,15),(-2,24,9),(22,25,12)):
                line((x,y+4,x+3,y+1,x+w,y),c,12);line((x+2,y+6,x+w-2,y+5,x+w,y+3),c,-18)
                line((x+4,y+3,x+7,y+2),c,7)
        elif name=='gravel':
            for x,y in ((3,9),(15,7),(23,18),(8,24)):
                d.polygon([(x,y),(x+4,y-1),(x+6,y+2),(x+2,y+4)],fill=shift(c,-12));line((x,y,x+3,y),c,13)
    return im
