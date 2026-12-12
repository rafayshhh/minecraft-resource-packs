"""Read-only three-edition coverage audit and targeted release comparison boards."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from Tools.validate import ROOT

EDITIONS=('8x8','16x16','32x32')
PACKS=[ROOT/'Resourcepacks'/f'RafayShhh-{e}-Bedwars-1.8.9' for e in EDITIONS]
DEST=ROOT/'Gallery/previews/collection'
PREFIX='assets/minecraft/textures/'
FAMILIES={
 'combat':('items/', ['wood_sword','stone_sword','iron_sword','gold_sword','diamond_sword','bow_standby','bow_pulling_0','bow_pulling_1','bow_pulling_2']),
 'materials':('blocks/', ['wool_colored_red','wool_colored_blue','wool_colored_lime','wool_colored_cyan','wool_colored_pink','end_stone','obsidian','planks_oak','glass']),
 'resources':('items/', ['diamond','emerald','iron_ingot','gold_ingot','apple_golden','ender_pearl','fireball','bucket_water','potion_bottle_drinkable']),
 'armor':('items/', ['leather_helmet','chainmail_helmet','iron_helmet','gold_helmet','diamond_helmet','leather_chestplate','iron_chestplate','gold_chestplate','diamond_chestplate']),
}


def audit():
    manifests=[json.loads((p/'pack.manifest.json').read_text()) for p in PACKS]
    coverage=[{e['path'] for e in m['assets']} for m in manifests]
    if not all(s==coverage[0] and len(s)==233 for s in coverage):raise ValueError('Coverage differs')
    shared=[]
    for path in sorted(coverage[0]):
        if any(t in path for t in ('/gui/','/models/armor/','/entity/','/particle/','/environment/','/misc/')):
            pixels=[]
            for p in PACKS:
                with Image.open(p/path) as im:pixels.append((im.size,im.convert('RGBA').tobytes()))
            if not all(data==pixels[0] for data in pixels):raise ValueError('Shared atlas differs: '+path)
            shared.append(path)
    icons=[Image.open(p/'pack.png').convert('RGBA').tobytes() for p in PACKS]
    if len(set(icons))!=1:raise ValueError('Branding pixels differ')
    for path in sorted(coverage[0]):
        sidecars=[p/(path+'.mcmeta') for p in PACKS]
        if any(p.exists() for p in sidecars):
            values=[json.loads(p.read_text()) for p in sidecars]
            if not all(v==values[0] for v in values):raise ValueError('Animation/filter metadata differs: '+path)
    return {'coverage_per_edition':233,'total_textures':699,'identical_specialized_atlases':len(shared),'branding_pixels':'identical','animation_and_filter_metadata':'identical'}


def boards():
    DEST.mkdir(parents=True,exist_ok=True)
    for family,(directory,names) in FAMILIES.items():
        board=Image.new('RGB',(1100,3*150+35),'#20252d');pen=ImageDraw.Draw(board)
        pen.text((12,10),'RafayShhh Bedwars | '+family+' | enlarged + 16px inventory | provisional',fill='#e3e5e9')
        for row,pack in enumerate(PACKS):
            y=35+row*150;pen.text((8,y+50),EDITIONS[row],fill='#e2737e')
            for col,name in enumerate(names):
                x=80+col*112
                with Image.open(pack/(PREFIX+directory+name+'.png')) as src:im=src.convert('RGBA')
                im=im.crop((0,0,im.width,min(im.height,im.width)))
                view=im.resize((80,80),Image.Resampling.NEAREST);board.paste(view,(x,y+20),view)
                small=im.resize((16,16),Image.Resampling.NEAREST);board.paste(small,(x+85,y+50),small)
                pen.text((x,y+106),name.replace('wool_colored_','').replace('_chestplate',' chest').replace('bow_pulling_','draw '),fill='#d2d9df')
        board.save(DEST/(family+'.png'),optimize=True)
    # A presentation cover uses genuine existing screenshots without implying identical cameras.
    shots=['Gallery/screenshots/8x8-phase-5/hud.png','Gallery/in-game/16x16-phase7/wool-lineup.png','Gallery/in-game/32x32-phase8/first-person-sword.png']
    cover=Image.new('RGB',(1280,640),'#171c24');pen=ImageDraw.Draw(cover)
    icon=Image.open(PACKS[0]/'pack.png').convert('RGBA').resize((128,128),Image.Resampling.NEAREST);cover.paste(icon,(32,32),icon)
    pen.text((190,48),'RAFAYSHHH BEDWARS',fill='#efb4ba',font=ImageFont.load_default(size=32))
    pen.text((190,94),'8x8 / 16x16 / 32x32  |  Minecraft Java 1.8.9  |  Three standalone packs',fill='#dde3eb',font=ImageFont.load_default(size=17))
    pen.text((190,118),'DEVELOPMENT PREVIEW - owner approval and artwork licensing pending',fill='#c69b80',font=ImageFont.load_default(size=15))
    for i,path in enumerate(shots):
        im=Image.open(ROOT/path).convert('RGB');im.thumbnail((400,270));cover.paste(im,(25+i*425,200))
        pen.text((25+i*425,450),['8x8 competitive HUD','16x16 team colors','32x32 combat view'][i],fill='#dce3ec',font=ImageFont.load_default(size=16))
    pen.text((32,510),'233 matching gameplay paths per edition. Original native blocks and items; verified legacy atlases.',fill='#dde3eb',font=ImageFont.load_default(size=16))
    pen.text((32,540),'No shaders or OptiFine required. Performance comparisons remain unmeasured.',fill='#dde3eb',font=ImageFont.load_default(size=16))
    pen.text((32,580),'Genuine isolated-client screenshots; different scenes. Not a controlled performance comparison.',fill='#9ba9bb',font=ImageFont.load_default(size=14))
    cover.save(DEST/'presentation.png',optimize=True)


if __name__=='__main__':
    print(json.dumps(audit(),indent=2));boards()
