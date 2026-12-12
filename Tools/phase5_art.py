"""Render or check the competitive 1.8.9 interface and effects batch."""
import argparse
import io
import json

from PIL import Image, ImageDraw
from Tools import competitive_effects as fx, competitive_gui as gui
from Tools.combat_assets import PACK, ROOT

PREFIX = "assets/minecraft/textures/"
CONTAINERS = ("inventory", "generic_54", "crafting_table", "furnace", "hopper", "dispenser")
CREATIVE = ("tab_items", "tab_item_search", "tab_inventory", "tabs")
SPEC = ROOT / "Source/design-specs/8x8/competitive-atlases.json"


def textures():
    output = {"gui/icons": gui.icons(), "gui/widgets": gui.widgets(),
              "particle/particles": fx.particles(), "entity/explosion": fx.explosion(),
              "misc/enchanted_item_glint": fx.glint()}
    output.update({"gui/container/"+name: gui.container(name) for name in CONTAINERS})
    output.update({"gui/container/creative_inventory/"+name: gui.creative(name) for name in CREATIVE})
    output.update(fx.sky())
    output["environment/clouds"]=fx.clouds()
    for i in range(2):
        output[f"blocks/fire_layer_{i}"] = fx.fire(i)
    for kind, still, flowing in (("water",32,32), ("lava",20,16)):
        output["blocks/"+kind+"_still"] = fx.liquid(kind,False,still)
        output["blocks/"+kind+"_flow"] = fx.liquid(kind,True,flowing)
    return output


def png_bytes(image):
    """Choose the smaller exact encoding, retaining the full RGBA palette."""
    direct = io.BytesIO()
    image.save(direct, format="PNG", optimize=True)
    pixels = image.load()
    colors = sorted(color for _,color in image.getcolors(image.width*image.height))
    if len(colors)>256:
        return direct.getvalue()
    indices = {color:i for i,color in enumerate(colors)}
    indexed = Image.frombytes("P", image.size, bytes(indices[pixels[x,y]] for y in range(image.height) for x in range(image.width)))
    indexed.putpalette(bytes(channel for color in colors for channel in color[:3]))
    indexed.info["transparency"] = bytes(color[3] for color in colors)
    compact = io.BytesIO()
    indexed.save(compact, format="PNG", optimize=True)
    return min((direct.getvalue(), compact.getvalue()), key=len)


def generate(check=False):
    definitions=json.loads(SPEC.read_text())
    images=textures()
    manifest=json.loads((PACK/"pack.manifest.json").read_text())
    entries={e["path"]:e for e in manifest["assets"] if e["source_definition"].startswith(SPEC.relative_to(ROOT).as_posix()+"#")}
    if set(definitions)!=set(images) or set(entries)!={PREFIX+k+".png" for k in images}:
        raise ValueError("Phase 5 manifest, verified references and drawing sources disagree")
    for key, im in images.items():
        path=PREFIX+key+".png"
        dims=list(im.size)
        if dims!=definitions[key]["dimensions"] or dims!=entries[path]["dimensions"]:
            raise ValueError(f"dimension mismatch for {key}")
        dest=PACK/path
        if check:
            with Image.open(dest) as actual:
                if actual.size != im.size or actual.convert("RGBA").tobytes()!=im.tobytes():
                    raise ValueError(f"source output differs for {dest.name}")
        else:
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(png_bytes(im))
        if "metadata" in definitions[key]:
            sidecar=PACK/(path+".mcmeta")
            metadata=json.dumps(definitions[key]["metadata"],separators=(",",":"))+"\n"
            if check:
                if sidecar.read_text()!=metadata:
                    raise ValueError(f"source output differs for {sidecar.name}")
            else:
                sidecar.write_bytes(metadata.encode())



def boards():
    images=textures()
    dest=ROOT/"Gallery/previews/8x8-phase-5"
    dest.mkdir(parents=True,exist_ok=True)
    def board(name,tiles,columns):
        w=max(im.width for _,im in tiles)+16
        h=max(im.height for _,im in tiles)+32
        canvas=Image.new("RGB",(columns*w,((len(tiles)+columns-1)//columns)*h),gui.BASE)
        d=ImageDraw.Draw(canvas)
        for i,(label,im) in enumerate(tiles):
            x,y=(i%columns)*w+8,(i//columns)*h+6
            d.text((x,y),label,fill=gui.WHITE)
            canvas.paste(im,(x,y+19),im)
        canvas.save(dest/(name+".png"),optimize=True)
    chest=images["gui/container/generic_54"]
    single=Image.new("RGBA",(176,167))
    single.paste(chest.crop((0,0,176,71)),(0,0))
    single.paste(chest.crop((0,126,176,222)),(0,71))
    tiles=[("Single chest",single)]
    for key in (*CONTAINERS,*CREATIVE):
        path="gui/container/"+("creative_inventory/" if key in CREATIVE else "")+key
        im=images[path]
        tiles.append((key,im.crop(im.getbbox())))
    board("containers",tiles,3)
    icons=images["gui/icons"]
    bar=images["gui/widgets"].crop((0,0,182,22))
    bar.alpha_composite(images["gui/widgets"].crop((0,22,24,44)),(59,0))
    tiles=[("Hotbar / slot four",bar),("HUD / native",icons.crop((0,0,182,94)))]
    tiles.append(("HUD / 2x",tiles[-1][1].resize((364,188),Image.Resampling.NEAREST)))
    preview=Image.new("RGBA",(8*24,24))
    for i,color in enumerate(("#98caef",gui.INK,"#bd3346","#2865aa","#dcb638","#419953","#d0c9c1","#69417b")):
        panel=Image.new("RGBA",(24,24),color)
        for x,y in ((x,y) for x in range(16) for y in range(16) if icons.getpixel((x,y))[3]):
            old=panel.getpixel((x+4,y+4))
            src=icons.getpixel((x,y))
            panel.putpixel((x+4,y+4),tuple(round((src[c]*(255-old[c])+old[c]*(255-src[c]))/255) for c in range(3))+(255,))
        preview.paste(panel,(i*24,0))
    tiles.append(("Crosshair / legacy invert blend",preview))
    board("hud",tiles,2)
    tiles=[(key,images[key]) for key in ("particle/particles","entity/explosion","misc/enchanted_item_glint","environment/moon_phases")]
    for key in images:
        if key.startswith("blocks/"):
            im=images[key]
            w=im.width
            frames=Image.new("RGBA",(w*8,w*4))
            for i in range(8):
                frame=im.crop((0,i*w, w,(i+1)*w))
                for j in range(4):
                    frames.paste(frame,(i*w,j*w))
            tiles.append((key,frames.resize((frames.width*2,frames.height*2),Image.Resampling.NEAREST)))
    tiles.extend((name,images["environment/"+name]) for name in ("sun","clouds"))
    board("effects",tiles,3)
    captures=ROOT/"Gallery/screenshots"
    pairs=[("Inventory","inventory-red","inventory"), ("Single chest","single-chest-inventory","single-inventory"),
           ("Double chest","double-chest-inventory","double-inventory")]
    comparison=[]
    for label,previous,current in pairs:
        for edition,folder,file in (("Armor checkpoint","8x8-armor",previous),("Phase 5","8x8-phase-5",current)):
            with Image.open(captures/folder/(file+".png")) as capture:
                comparison.append((label+" / "+edition,capture.convert("RGBA").resize((427,240),Image.Resampling.NEAREST)))
    board("in-game-comparison",comparison,2)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--boards",action="store_true")
    args=parser.parse_args()
    generate(args.check)
    if args.boards:
        boards()
