"""Independent native-grid 16x16 animations; legacy timing lives in artwork.json."""
import math
import json
from pathlib import Path
from PIL import Image, ImageDraw
from Tools.competitive_effects import rgb
from Tools.competitive_gui import PALETTE


def fire(layer):
    im=Image.new('RGBA',(16,512))
    # Explicit production heights avoid platform-dependent rounding at half-pixels.
    heights=json.loads((Path(__file__).resolve().parents[1]/'Source/design-specs/16x16/fire-heights.json').read_text())[str(layer)]
    for t in range(32):
        for x in range(16):
            height=heights[t][x]
            for depth in range(height):
                tone='tip' if depth>=height-2 else 'core' if depth<2 else 'body'
                im.putpixel((x,t*16+15-depth),rgb(PALETTE['flame'][tone]))
    return im


def liquid(kind,flow,frames):
    side=32 if flow else 16
    im=Image.new('RGBA',(side,side*frames))
    for t in range(frames):
        phase=math.tau*t/frames
        for y in range(side):
            for x in range(side):
                a,b=math.tau*x/side,math.tau*y/side
                ridge=math.sin((2*b if flow else b)+phase+1.2*math.sin(a+(0 if flow else phase)))
                facet=math.cos(3*a+b+phase)
                tone='crest' if ridge>.8 and facet>-.2 else 'deep' if ridge<-.52 else 'body'
                color=rgb(PALETTE[kind][tone])
                im.putpixel((x,t*side+y),color[:3]+((173,) if kind=='water' else (255,)))
    return im


def compass():
    im=Image.new('RGBA',(16,512))
    for t in range(32):
        tile=Image.new('RGBA',(16,16));d=ImageDraw.Draw(tile)
        d.polygon([(5,1),(10,1),(14,5),(14,10),(10,14),(5,14),(1,10),(1,5)],fill='#35404b',outline='#75838e')
        d.line((2,5,5,2,10,2,13,5),fill='#cfdbdb')
        for x,y in ((7,3),(3,7),(12,7),(7,12)):d.point((x,y),fill='#9aa7ae')
        a=math.tau*t/32;dx=-math.sin(a)*4;dy=math.cos(a)*4
        d.line((round(8-dx),round(8-dy),8,8),fill='#e6e2cc')
        d.line((8,8,round(8+dx),round(8+dy)),fill='#ef645b')
        d.point((8,8),fill='#e3bb88')
        im.paste(tile,(0,t*16))
    return im


def textures():
    result={'items/compass':compass()}
    for layer in (0,1):result[f'blocks/fire_layer_{layer}']=fire(layer)
    for kind,frames in (('water',32),('lava',20)):
        result[f'blocks/{kind}_still']=liquid(kind,False,frames)
        result[f'blocks/{kind}_flow']=liquid(kind,True,32 if kind=='water' else 16)
    return result
