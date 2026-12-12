"""Original interface art in Minecraft 1.8.9 GUI texture coordinates."""
import json

from PIL import Image, ImageDraw
from Tools.combat_assets import ROOT

PALETTE = json.loads((ROOT / "Source/palettes/rafayshhh_8x8_master.json").read_text())
UI = PALETTE["interface"]
INK, BASE, RAISED, EDGE, PALE, WHITE = (
    UI[k] for k in ("ink", "surface", "surface_raised", "border", "text_muted", "text_primary")
)
RED, ROSE = UI["crimson"], UI["crimson_light"]


def sheet():
    return Image.new("RGBA", (256, 256))


def plate(d, x, y, w, h, fill=BASE, edge=EDGE):
    d.rectangle((x, y, x+w-1, y+h-1), fill=fill, outline=edge)


def widgets():
    im = sheet()
    d = ImageDraw.Draw(im)
    plate(d, 0, 0, 182, 22)
    for i in range(9):
        x = 2 + i*20
        plate(d, x, 2, 18, 18, INK, RAISED)
    d.rectangle((1, 22, 22, 43), outline=INK)
    d.rectangle((2, 23, 21, 42), outline=RED)
    for x in (2, 18):
        d.line((x, 23, x+3, 23), fill=ROSE)
    d.line((9, 42, 14, 42), fill=ROSE)
    for y, face, rim in ((46, INK, RAISED), (66, BASE, EDGE), (86, RAISED, ROSE)):
        plate(d, 0, y, 200, 20, face, rim)
        d.line((2, y+1, 197, y+1), fill=EDGE)
    # Language buttons and the six locked/unlocked difficulty button states.
    for row in range(2):
        y = 106 + row*20
        plate(d, 0, y, 20, 20, BASE, ROSE if row else EDGE)
        d.ellipse((4,y+4,15,y+15), outline=WHITE)
        d.ellipse((7,y+4,12,y+15), outline=PALE)
        d.line((5,y+10,14,y+10), fill=PALE)
    for row in range(3):
        for col in range(2):
            x, y = 20*col, 146+20*row
            plate(d,x,y,20,20, BASE, (EDGE, ROSE, INK)[row])
            color = EDGE if row == 2 else PALE
            d.arc((x+6,y+4,x+13,y+13),180,360,fill=color,width=2)
            d.rectangle((x+5,y+9,x+14,y+15),fill=color)
            if col:
                d.rectangle((x+6,y+7,x+7,y+9),fill=BASE)
            d.point((x+10,y+12),fill=INK)
    # Stream indicator and notification counters.
    for i,color in enumerate((RED, "#45c48c", EDGE, PALE)):
        x=192+16*i
        d.ellipse((x+2,2,x+13,13),fill=INK,outline=color)
        d.ellipse((x+5,5,x+10,10),fill=color)
    for i in range(6):
        x=198+i*8
        d.ellipse((x,22,x+7,29),fill=RED)
        glyph(d,x+2,23,str(i+1),WHITE)
    for x in (160,176):
        d.polygon([(x+3,29),(x+9,24),(x+14,29),(x+8,34)],fill=PALE)
        d.line((x+7,29,x+11,29),fill=RED)
    return im


DIGITS = ["111101101101111","010110010010111","111001111100111","111001111001111",
          "101101111001001","111100111001111","111100111101111"]
def glyph(d,x,y,s,color):
    for i,bit in enumerate(DIGITS[int(s)]):
        if bit=="1":
            d.point((x+i%3,y+i//3),fill=color)


SHAPES = {
    "heart": (".........",".##..##..","#######..","#######..",".#####...","..###....","...#....."),
    "food": ("....###..","...#####.","..######.","..#####..","...###...",".##......","###......"),
    "armor": (".##..##..","########.","########.","..####...", "..####...","..####...","..####..."),
}


def badge(im,x,y,shape,color,half=False,empty=False,flash=False,hard=False):
    mask=SHAPES[shape]
    d=ImageDraw.Draw(im)
    points={(i,j+1) for j,row in enumerate(mask) for i,c in enumerate(row) if c=="#"}
    for i,j in points:
        if half and i>=4:
            continue
        top=(i,j-1) not in points
        lower=(i,j+1) not in points
        edge=top or lower or (i-1,j) not in points or (i+1,j) not in points
        tone=(PALE if flash else EDGE) if empty and edge else BASE if empty else INK if lower else color
        if top and not empty:
            tone=WHITE if flash else PALE
        if hard and (i,j)==(3,4):
            tone=INK
        d.point((x+i,y+j), fill=tone)


def icons():
    im=sheet()
    d=ImageDraw.Draw(im)
    # The client inverts the framebuffer beneath white crosshair pixels.
    for box in ((3,7,5,7),(9,7,11,7),(7,3,7,5),(7,9,7,11)):
        d.line(box,fill=WHITE)
    d.point((7,7),fill="#ffffff")
    for y in (0,45):
        for k in range(18):
            color=(RED,"#85b658","#79708d","#f8c343")[min(3,max(0,(k-4)//4))]
            flash=k in (1,6,7,10,11,14,15)
            badge(im,16+k*9,y,"heart",ROSE if flash and k in (6,7) else color,
                  half=k>=2 and k%2==1,empty=k<2,flash=flash,hard=y==45)
    for k in range(3):
        badge(im,16+k*9,9,"armor",WHITE,half=k==1,empty=k==0)
    for k in range(8):
        badge(im,52+k*9,9,"heart","#e68668",half=k>=2 and k%2==1,empty=k<2,flash=k==1)
    for k in range(14):
        badge(im,16+k*9,27,"food","#d4a55f" if k<8 else "#8ea466",
              half=4<=k<13 and k%2==1,empty=k<4 or k==13,flash=k in (1,6,7,10,11))
    d.ellipse((17,19,23,25),outline="#83d8ed")
    d.line((19,20,21,20),fill=WHITE)
    for px,py in ((27,19),(30,20),(26,23),(31,24),(29,25)):
        d.point((px,py),fill="#a6ecff")
    for y,color in ((64,BASE),(69,"#67dcb3"),(74,BASE),(79,"#b596ea"),(84,BASE),(89,"#c64c67")):
        plate(d,0,y,182,5,color,INK)
        d.line((1,y+1,180,y+1),fill=EDGE if color==BASE else WHITE)
        for x in range(18,181,18):
            d.point((x,y+3),fill=INK)
    for col in range(2):
        for level in range(6):
            for bar in range(5):
                x=col*10+bar*2
                y=176+level*8
                d.line((x,y+6-bar,x,y+6), fill=("#69cfa0" if bar<5-level else EDGE))
            if level==5:
                d.line((col*10+2,y+1,col*10+7,y+6),fill=RED)
    im.paste(im.crop((0,176,10,224)),(0,16))
    for i in range(8):
        x=i*10
        d.polygon([(x,229),(x+4,224),(x+9,229),(x+4,233)],outline=PALE)
    return im


def grid(d,x,y,cols,rows):
    for r in range(rows):
        for c in range(cols):
            sx,sy=x+c*18,y+r*18
            plate(d,sx-1,sy-1,18,18,INK,EDGE)
            d.line((sx,sy+16,sx+15,sy+16),fill=RAISED)


def label(d,x,y,w):
    plate(d,x,y,w,12,"#cfdae3","#a9b5c3")
    d.line((x,y,x,y+11),fill=RED)


def arrow(d,x,y,color):
    d.polygon([(x,y+5),(x+14,y+5),(x+14,y),(x+22,y+8),
               (x+14,y+15),(x+14,y+10),(x,y+10)],fill=color)


def container(name):
    im=sheet()
    d=ImageDraw.Draw(im)
    chest=name=="generic_54"
    hopper=name=="hopper"
    h=222 if chest else 133 if hopper else 166
    plate(d,0,0,176,h)
    d.line((2,1,173,1),fill=RAISED)
    offset=h-166
    grid(d,8,84+offset,9,3)
    grid(d,8,142+offset,9,1)
    d.line((8,138+offset,167,138+offset),fill=EDGE)
    d.line((8,138+offset,23,138+offset),fill=RED)
    if name!="inventory":
        label(d,4,3,168)
        label(d,4,72+offset,168)
    if chest:
        grid(d,8,18,9,6)
    elif hopper:
        grid(d,44,20,5,1)
    elif name=="inventory":
        grid(d,8,8,1,4)
        for row in range(4):
            d.rectangle((8,8+row*18,23,23+row*18),fill=PALE)
        plate(d,26,6,50,69,INK,EDGE)
        label(d,82,13,89)
        grid(d,88,26,2,2)
        grid(d,144,36,1,1)
        d.polygon([(126,41),(132,41),(132,38),(139,44),(132,50),(132,47),(126,47)],fill=PALE)
        plate(d,0,166,120,32)
        d.line((2,169,2,194),fill=RED)
        status_icons(d)
    elif name=="crafting_table":
        grid(d,30,17,3,3)
        grid(d,124,35,1,1)
        arrow(d,91,35,PALE)
    elif name=="furnace":
        for x,y in ((56,17),(56,53),(116,35)):
            grid(d,x,y,1,1)
        for x,y,color in ((56,36,EDGE),(176,0,"#ffb54b")):
            d.polygon([(x+1,y+11),(x+3,y+5),(x+6,y+8),(x+9,y),(x+12,y+8),
                       (x+11,y+12),(x+4,y+13)],fill=color)
        arrow(d,79,34,EDGE)
        arrow(d,176,14,PALE)
    else:
        grid(d,62,17,3,3)
    return im


# Original 5-column pictograms, arranged by Potion.setIconIndex.
def status_icons(d):
    marks = [
        ("00111","01100","11010","00100","11000"),("00010","00110","01100","11111","01010"),
        ("11110","00111","00100","01000","10000"),("11110","00111","00100","01001","10011"),
        ("00001","00011","10110","01100","11010"),("00001","01010","00100","01010","10000"),
        ("01010","11111","11111","01110","00100"),("01010","11111","10101","01110","00100"),
        ("01110","01010","11111","01110","00100"),("01110","11011","10101","11011","01110"),
        ("00100","01110","10101","00100","00100"),("01010","10101","00100","10101","01010"),
        ("01110","11001","10101","10011","01110"),("00100","01110","11111","11011","01110"),
        ("11111","10001","10101","01110","00100"),("00010","00110","01011","11111","01110"),
        ("01010","10101","01010","10101","01010"),("00100","01110","11111","01110","00100"),
        ("01010","11111","11111","01110","00100"),("01010","11111","11011","01110","00100"),
        ("01010","11111","11111","01110","00100"),("00100","01110","11111","11111","01110"),
        ("11111","10101","01110","00100","00100"),("00100","11111","10101","01110","00100")]
    for i,rows in enumerate(marks):
        x,y=i%8*18+2,198+i//8*18+2
        tone=(PALE,"#d3ad75","#95bdce","#b89cc9")[i%4]
        if i==18:
            tone="#f5c965"
        for j,row in enumerate(rows):
            for k,c in enumerate(row):
                if c=="1":
                    plate(d,x+k*3,y+j*3,3,3,tone,tone)


def creative(name):
    im=sheet()
    d=ImageDraw.Draw(im)
    if name=="tabs":
        for row in range(4):
            for col in range(6):
                x,y=28*col,32*row
                plate(d,x,y,28,32,BASE if row%2 else INK,EDGE)
                if row%2:
                    line=y+2 if row==1 else y+29
                    d.line((x+5,line,x+22,line),fill=RED)
        for x,face in ((232,PALE),(244,EDGE)):
            plate(d,x,0,12,15,face,INK)
            d.line((x+3,7,x+8,7),fill=RAISED)
        return im
    plate(d,0,0,195,136)
    grid(d,9,112,9,1)
    if name=="tab_inventory":
        grid(d,9,54,9,3)
        for x in (9,63):
            for y in (6,33):
                grid(d,x,y,1,1)
        plate(d,27,4,34,47,INK)
        grid(d,173,112,1,1)
        for a,b in ((116,123),(123,116)):
            d.line((177,a,184,b),fill=ROSE)
    else:
        label(d,4,3,167)
        grid(d,9,18,9,5)
        plate(d,174,17,14,113,INK)
        if name=="tab_item_search":
            plate(d,80,4,90,12,INK,EDGE)
    return im
