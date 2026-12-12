"""Editable 1.8.9 UV artwork for the chest model, projectile and compass."""
import math
from PIL import Image, ImageDraw
from Tools.image_utils import render_pixel_matrix


def chest(width):
    # Legacy model box nets: (u,v), width, height, depth. Latch occupies the lid net's gutter.
    sheet = Image.new("RGBA", (64 if width == 14 else 128, 64))
    pen = ImageDraw.Draw(sheet)
    oak, grain, light, band, rim = "#a66b40", "#965c37", "#bf8650", "#51433d", "#796655"
    for v, height in [(0,5),(19,10)]:
        for x in (14, 14+width):
            pen.rectangle((x,v,x+width-1,v+13),fill=oak,outline=band)
            for j in (4,9):
                pen.line((x+1,v+j,x+width-2,v+j),fill=grain)
        if v == 19:
            # The body top becomes visible under the hinged lid.
            pen.rectangle((16,v+2,14+width-3,v+11),fill="#342a29",outline="#4d3930")
            pen.line((16,v+11,14+width-3,v+11),fill="#604535")
        x = 0
        for span in (14,width,14,width):
            y = v+14
            pen.rectangle((x,y,x+span-1,y+height-1),fill=oak,outline=band)
            pen.line((x+1,y+1,x+span-2,y+1),fill=light)
            pen.line((x+2,y+height-2,x+span//2,y+height-2),fill=grain)
            if height==10:
                pen.line((x+1,y+5,x+span-2,y+5),fill=grain)
            pen.point((x,y+1),fill=rim)
            x += span
    pen.rectangle((1,0,4,0),fill="#ccbeb0")
    pen.rectangle((0,1,5,4),fill="#7b756d")
    pen.rectangle((1,1,2,3),fill="#d4cec0")
    return sheet


def projectile():
    sheet = Image.new("RGBA",(32,32))
    side = render_pixel_matrix(["............HH..","FF.........HHHH.","BBFFFFFFFFFFFHHH","FF.........SSSS.","............SS.."],
                               {"B":"#826449","F":"#b99b72","H":"#d7e3e3","S":"#91a5ae"})
    tail = render_pixel_matrix(["H...H",".H.H.","..S..",".H.H.","H...H"],{"H":"#c5cdca","S":"#89715c"})
    for y in (0,10):
        sheet.paste(side,(0,y))
        sheet.paste(tail,(0,y+5))
    return sheet


def compass():
    # The red tip points down at index 0 and left at index 8 in the legacy client.
    face = render_pixel_matrix(["..HHHH..",".HBBBBHS","HBBBBBBS","HBBBBBBS","HBBBBBBS","HBBBBBBS",".SBBBBS.","..SSSS.."],
                               {"H":"#c7d1d2","B":"#343c47","S":"#697481"})
    sheet = Image.new("RGBA",(16,512))
    for index in range(32):
        tile = Image.new("RGBA",(16,16))
        tile.paste(face.resize((12,12),Image.Resampling.NEAREST),(2,2))
        pen = ImageDraw.Draw(tile)
        angle = math.tau*index/32
        x,y = -math.sin(angle)*4, math.cos(angle)*4
        pen.line((round(8-x),round(8-y),8,8),fill="#dedbd0")
        pen.line((8,8,round(8+x),round(8+y)),fill="#ef645b")
        pen.point((8,8),fill="#d4b789")
        sheet.paste(tile,(0,index*16))
    return sheet


def textures():
    prefix = "assets/minecraft/textures/"
    return {prefix+"entity/chest/normal.png":chest(14),
            prefix+"entity/chest/normal_double.png":chest(30),
            prefix+"entity/arrow.png":projectile(),
            prefix+"items/compass.png":compass()}
