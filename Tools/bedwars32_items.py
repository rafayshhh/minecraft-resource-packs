"""Independent 32px item drawings. No bitmap scaling in production art."""
from PIL import Image, ImageDraw
from Tools.bedwars16_items import RAMPS, GRIP, WRAP, BRASS


def gear(material,kind):
    im=Image.new('RGBA',(32,32));d=ImageDraw.Draw(im)
    edge,shade,base,light,high=RAMPS[material]
    def shape(points,color=base):d.polygon(points,fill=color,outline=edge)
    if kind in ('helmet','chestplate','leggings','boots'):
        forms={
          'helmet':[(5,10),(8,5),(13,3),(21,3),(26,7),(28,13),(26,26),(22,28),(21,17),(11,17),(10,27),(5,25)],
          'chestplate':[(2,8),(9,3),(12,4),(13,9),(18,9),(20,4),(23,3),(30,8),(30,15),(25,17),(25,28),(21,30),(10,30),(6,27),(6,17),(1,15)],
          'leggings':[(7,3),(25,3),(26,9),(24,29),(18,30),(16,15),(14,15),(13,30),(6,29),(5,9)],
          'boots':[(6,6),(13,5),(14,26),(11,28),(2,28),(2,23),(5,20)]}
        shape(forms[kind])
        if kind=='boots':im.alpha_composite(im.copy(),(16,0))
        mask=im.getchannel('A')
        for y in range(2,31):
            for x in range(1,31):
                if im.getpixel((x,y))[:3]!=tuple(bytes.fromhex(base[1:])) or not mask.getpixel((x,y)):continue
                if material=='chainmail':
                    cell=(x+3*(y//3))%6
                    if cell in (2,3) and y%3==1:im.putpixel((x,y),(0,0,0,0))
                    elif cell in (0,1):d.point((x,y),fill=light)
                    else:d.point((x,y),fill=shade)
                elif not mask.getpixel((x-1,y-1)):d.point((x,y),fill=high)
                elif x%16 in (6,7,8):d.point((x,y),fill=light)
                elif x%16>=11 or y in (26,27):d.point((x,y),fill=shade)
        if material!='chainmail':
            if kind=='helmet':d.line((9,10,12,6,19,5),fill=light);d.line((12,14,21,14),fill=shade)
            if kind=='chestplate':
                d.line((10,14,15,17,22,13),fill=shade);d.line((10,13,15,15),fill=light)
                d.line((9,24,22,24),fill=shade);d.point((16,23),fill=high)
            if kind=='leggings':
                d.line((8,7,23,7),fill=shade);d.line((9,21,12,21),fill=high);d.line((19,21,23,21),fill=shade)
            if kind=='boots':
                for x in (0,16):d.line((x+6,20,x+11,20),fill=shade);d.line((x+4,25,x+10,25),fill=light)
        return im
    if kind in ('sword','pickaxe','axe','shovel','hoe'):
        # Wrapped handles remain warm across the five independently shaded materials.
        d.line((6,26,21,11),fill=edge,width=6);d.line((6,25,20,11),fill=GRIP,width=4)
        for x,y in ((6,24),(9,21),(12,18),(15,15)):d.line((x-1,y,x+2,y+3),fill=WRAP,width=2)
        if kind=='sword':
            shape([(11,18),(23,6),(28,4),(27,10),(16,22)])
            d.polygon([(12,18),(24,7),(27,5),(24,10),(15,20)],fill=light)
            d.line((12,18,26,5),fill=high)
            d.line((16,20,26,10),fill=shade)
            d.line((10,15,20,25),fill=edge,width=5);d.line((10,15,20,25),fill=BRASS,width=2)
            d.line((10,15,12,16),fill='#fff0bd');d.point((16,21),fill=high)
            d.polygon([(4,25),(7,24),(10,27),(7,30),(4,28)],fill=GRIP,outline=edge);d.line((5,26,7,25),fill=BRASS)
        elif kind=='pickaxe':
            shape([(5,4),(13,3),(22,7),(27,13),(28,23),(25,20),(23,14),(18,10),(10,7),(5,7)])
            d.line((7,5,13,4,21,8,25,12),fill=high);d.line((20,10,24,15,26,20),fill=shade)
            d.line((10,6,15,7),fill=light)
        elif kind=='axe':
            shape([(13,5),(20,2),(24,5),(24,9),(29,12),(28,19),(24,22),(20,17),(14,16),(11,12)])
            d.polygon([(14,6),(20,4),(22,6),(21,13),(16,14),(13,11)],fill=light)
            d.line((25,12,27,14,26,18,24,20),fill=high);d.line((17,14,21,15,24,18),fill=shade)
        elif kind=='hoe':
            shape([(8,5),(17,5),(24,8),(27,14),(24,18),(22,14),(20,11),(9,9)])
            d.line((10,6,17,6,23,9),fill=high);d.line((23,11,25,14),fill=shade)
        else:
            shape([(14,12),(21,5),(27,4),(29,6),(28,12),(21,20),(16,18)])
            d.polygon([(16,12),(22,6),(26,6),(24,11),(18,16)],fill=light)
            d.line((22,17,27,11,28,7),fill=shade);d.line((17,11,23,5),fill=high)
        return im
    if kind=='ingot':
        shape([(3,18),(10,10),(25,6),(30,11),(28,20),(12,26),(3,23)])
        d.polygon([(5,18),(11,12),(24,8),(27,11),(12,18)],fill=light)
        d.line((5,19,12,20,28,13),fill=high);d.line((13,22,26,17),fill=shade)
        d.line((8,16,13,12,21,10),fill=high)
    elif kind=='gem':
        if material=='diamond':
            shape([(3,12),(10,5),(23,5),(29,12),(16,28)])
            d.polygon([(5,12),(11,7),(16,7),(12,12)],fill=light)
            d.polygon([(14,13),(21,13),(16,25)],fill=light)
            d.polygon([(6,14),(12,14),(15,24)],fill=shade)
            d.line((5,12,26,12),fill=high);d.line((18,7,22,7,25,10),fill=high)
        else:
            shape([(9,4),(21,3),(27,9),(26,22),(19,29),(8,27),(3,20),(4,10)])
            d.polygon([(9,7),(19,6),(23,10),(21,20),(17,25),(10,24),(7,18),(7,11)],fill=light)
            d.polygon([(18,8),(22,10),(20,19),(17,23),(14,23)],fill=base)
            d.line((6,11,9,6,17,5),fill=high);d.line((22,24,25,19,25,11),fill=shade)
    else:raise ValueError(kind)
    return im


def utility(name):
    im=Image.new('RGBA',(32,32));d=ImageDraw.Draw(im)
    edge,shade,metal,light,white=RAMPS['iron']
    def poly(points,fill,outline=edge):d.polygon(points,fill=fill,outline=outline)
    if name.startswith('bow_'):
        stage={'bow_standby':0,'bow_pulling_0':1,'bow_pulling_1':2,'bow_pulling_2':3}[name]
        tips=[(5,3),(28,26)];bend=[(4+stage,11),(8+stage,21-stage),(19,27-stage)]
        d.line([tips[0]]+bend+[tips[1]],fill=GRIP,width=5)
        d.line([(5,4),(5+stage,11),(9+stage,20-stage),(19,26-stage),(27,26)],fill=WRAP,width=2)
        d.line((5,5,6+stage,11),fill=BRASS)
        for shift in (0,2,4):d.line((8+stage+shift,19-stage+shift,11+stage+shift,17-stage+shift),fill=GRIP)
        pull=(17+stage*3,14-stage*3)
        d.line([tips[0],pull,tips[1]] if stage else tips,fill=white)
        if stage:
            d.line((6+stage,25-stage,*pull),fill='#cfb690',width=2)
            poly([(pull[0]-3,pull[1]),(pull[0],pull[1]-2),(pull[0],pull[1]+2)],light)
    elif name in ('arrow','stick','feather'):
        d.line((5,27,25,6),fill=GRIP,width=3);d.line((5,26,25,6),fill=WRAP)
        if name=='arrow':
            poly([(19,9),(28,3),(27,13),(24,11)],light);d.line((22,8,27,4),fill=white)
            for x,y in ((4,24),(7,21)):poly([(x-1,y),(x+2,y+1),(x+3,y+5),(x,y+4)],'#e0e2d6')
        if name=='feather':
            poly([(6,25),(6,17),(10,11),(20,5),(27,3),(26,11),(21,17),(20,16),(16,23),(12,23),(9,27)],white)
            d.line((7,25,23,7),fill=metal);d.line((12,18,11,14),fill=light);d.line((16,16,20,16),fill=light)
    elif name.startswith('bucket'):
        poly([(4,10),(8,6),(24,6),(29,10),(26,26),(21,29),(10,28),(6,24)],metal)
        d.ellipse((5,6,28,15),fill=shade,outline=light,width=2)
        d.ellipse((9,8,24,12),fill='#4e96df' if name.endswith('water') else edge)
        d.line((8,16,10,23,14,25),fill=white,width=2);d.line((25,16,23,25,20,26),fill=shade)
        if name.endswith('water'):d.line((11,9,17,9),fill='#96c6ea')
    elif name.startswith('potion'):
        if name=='potion_overlay':
            poly([(9,22),(15,19),(22,22),(24,26),(20,28),(10,28),(7,26)],'#dedede','#b0b0b0')
            d.line((11,23,19,23),fill='#f1f1f1')
        else:
            poly([(12,10),(18,10),(18,16),(24,21),(26,26),(23,30),(9,30),(6,26),(7,21),(12,16)],'#a2c1c8')
            d.polygon([(14,12),(16,12),(16,17),(22,22),(23,26),(20,28),(11,28),(9,25),(10,22),(14,18)],fill=(0,0,0,0))
            d.line((10,21,8,25,10,27),fill=white);d.line((23,22,24,25),fill=light)
            dx=3 if name.endswith('splash') else 0
            d.rectangle((11+dx,5,19+dx,10),fill=metal,outline=edge);d.rectangle((12+dx,4,18+dx,6),fill=WRAP,outline=GRIP)
    elif name in ('apple','apple_golden','egg','snowball','ender_pearl','fireball','bread','beef_cooked'):
        ramps={'apple':RAMPS['ruby'],'apple_golden':RAMPS['gold'],'egg':('#72604a','#b1986d','#decea7','#f2e3c4','#fff5e0'),'snowball':RAMPS['iron'],
          'ender_pearl':('#173e47','#246c70','#41978e','#73c3b2','#c2f2d9'),'fireball':('#633127','#b84a2d','#f07b32','#ffb84f','#fff0a0'),'bread':RAMPS['wood'],'beef_cooked':('#55332e','#7f4c3e','#a96b54','#d28f72','#f4c3a0')}
        rim,lo,mid,hi,shine=ramps[name]
        if name.startswith('apple'):
            poly([(6,12),(10,9),(15,10),(20,9),(25,12),(27,19),(24,26),(20,29),(15,28),(10,29),(5,23),(4,17)],mid,rim)
            d.line((7,17,9,13,12,12),fill=hi,width=2);d.line((25,20,22,25,18,26),fill=lo,width=2)
            d.line((15,12,17,4),fill=GRIP,width=2);d.polygon([(18,7),(21,3),(25,3),(22,7)],fill='#6b9353')
        elif name in ('bread','beef_cooked'):
            poly([(3,19),(8,12),(20,5),(26,6),(29,10),(28,17),(17,26),(8,29),(3,26)],mid,rim)
            for x,y in ((8,16),(14,12),(20,9)):
                d.line((x,y,x+3,y+1,x+4,y+4),fill=hi,width=2);d.line((x+1,y+2,x+3,y+4),fill=lo)
            d.line((7,26,14,25,24,18,27,13),fill=lo,width=2)
        elif name=='fireball':
            poly([(4,23),(3,11),(8,14),(11,3),(15,9),(23,4),(29,1),(27,12),(28,21),(23,28),(12,30)],mid,rim)
            d.polygon([(7,22),(11,13),(15,16),(22,10),(24,18),(22,25),(14,27)],fill=hi)
            d.polygon([(11,22),(14,18),(21,18),(18,21),(20,24),(14,25)],fill=shine)
        else:
            bounds=(6,4,26,29) if name=='egg' else (4,5,28,28)
            d.ellipse(bounds,fill=mid,outline=rim);d.arc(bounds,5,130,fill=lo,width=3)
            d.line((8,16,10,11,15,8),fill=hi,width=2)
            if name=='ender_pearl':
                d.arc((9,10,23,24),5,140,fill=hi,width=2);d.line((12,11,16,10),fill=shine)
            if name=='snowball':d.line((9,22,13,25,20,25),fill=lo);d.line((12,10,17,8,22,10),fill=shine)
    elif name=='string':
        for box in ((3,18,15,29),(9,10,25,24),(20,3,29,14)):
            d.arc(box,10,345,fill=shade,width=3);d.arc(box,140,310,fill=white)
    elif name=='shears':
        for box in ((3,20,13,29),(15,21,25,30)):d.ellipse(box,fill=GRIP,outline=edge);d.ellipse(tuple(v+(2 if i<2 else -2) for i,v in enumerate(box)),fill=(0,0,0,0),outline=WRAP)
        poly([(11,23),(17,10),(28,3),(24,12),(17,24)],metal);d.line((16,21,25,7),fill=white)
        poly([(16,23),(10,14),(9,5),(13,7),(17,16),(20,23)],light);d.point((16,22),fill=GRIP)
    elif name=='flint_and_steel':
        d.arc((3,7,23,28),40,300,fill=edge,width=6);d.arc((3,7,23,28),45,295,fill=light,width=3)
        poly([(15,22),(18,11),(24,8),(29,15),(26,26),(21,29)],shade);d.line((19,14,24,10,27,14),fill=metal)
    elif name=='bed':
        poly([(3,16),(19,6),(29,11),(29,19),(13,29),(3,23)],WRAP,GRIP)
        poly([(4,15),(19,6),(28,11),(13,22)],'#b54851',GRIP)
        d.polygon([(16,9),(20,7),(25,10),(21,13)],fill=white)
        d.line((5,18,12,22,24,15),fill='#d87971');d.line((5,23,5,28),fill=GRIP,width=3);d.line((27,20,27,24),fill=GRIP,width=2)
    else:raise ValueError(name)
    return im
