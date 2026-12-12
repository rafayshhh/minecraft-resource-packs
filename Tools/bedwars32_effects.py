"""Native 32px effects using integer cycles and explicit production heights."""
import json
from pathlib import Path
from PIL import Image, ImageDraw
from Tools.competitive_gui import PALETTE
from Tools.competitive_effects import rgb

# One signed integer cycle; stable on every Python/platform combination.
WAVE=(0,6,12,18,23,27,30,31,32,31,30,27,23,18,12,6,0,-6,-12,-18,-23,-27,-30,-31,-32,-31,-30,-27,-23,-18,-12,-6)


def fire(layer):
    heights=json.loads((Path(__file__).resolve().parents[1]/'Source/design-specs/32x32/fire-heights.json').read_text())[str(layer)]
    im=Image.new('RGBA',(32,1024))
    for t,row in enumerate(heights):
        for x,height in enumerate(row):
            for depth in range(height):
                tone='tip' if depth>=height-2 else 'core' if depth<3 else 'body'
                im.putpixel((x,t*32+31-depth),rgb(PALETTE['flame'][tone]))
    return im


def liquid(kind,flow,frames):
    side=64 if flow else 32;im=Image.new('RGBA',(side,side*frames))
    for t in range(frames):
        phase=t*32//frames
        for y in range(side):
            for x in range(side):
                u=x*32//side;v=y*32//side
                bend=WAVE[(u+phase*(not flow))%32]//4
                ridge=WAVE[((2*v if flow else v)+phase+bend)%32]
                detail=WAVE[(3*u+v+phase)%32]
                tone='crest' if ridge>=27 and detail>=-4 else 'deep' if ridge<=-18 else 'body'
                color=rgb(PALETTE[kind][tone]);im.putpixel((x,t*side+y),color[:3]+((173,) if kind=='water' else (255,)))
    return im


def compass():
    im=Image.new('RGBA',(32,1024))
    for t in range(32):
        tile=Image.new('RGBA',(32,32));d=ImageDraw.Draw(tile)
        d.ellipse((3,3,29,29),fill='#273642',outline='#70828d',width=2)
        d.arc((4,4,28,28),155,315,fill='#d0d9d7');d.ellipse((6,6,26,26),outline='#4a5b68')
        for x,y in ((16,7),(7,16),(25,16),(16,25)):d.point((x,y),fill='#c7b88f')
        dx=-WAVE[t]*9//32;dy=WAVE[(t+8)%32]*9//32
        d.polygon([(16-dx,16-dy),(15,15),(17,17)],fill='#ece8d6')
        d.polygon([(16+dx,16+dy),(17,15),(15,17)],fill='#ed6264')
        d.ellipse((15,15,17,17),fill='#d7b476');im.paste(tile,(0,t*32))
    return im


def textures():
    result={'items/compass':compass()}
    for layer in (0,1):result[f'blocks/fire_layer_{layer}']=fire(layer)
    for kind,frames in (('water',32),('lava',20)):
        result[f'blocks/{kind}_still']=liquid(kind,False,frames)
        result[f'blocks/{kind}_flow']=liquid(kind,True,32 if kind=='water' else 16)
    return result
