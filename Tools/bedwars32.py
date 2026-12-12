"""Render independent native 32-pixel art and shared legacy-layout artwork."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw
from Tools import bedwars32_items as items, bedwars32_blocks as blocks
from Tools import armor_art, legacy_sprites, phase5_art, bedwars32_effects
from Tools.combat_assets import ROOT
from Tools.phase5_art import png_bytes

PACK=ROOT/"Resourcepacks/RafayShhh-32x32-Bedwars-1.8.9"
SOURCE=ROOT/"Source/design-specs/32x32/artwork.json"
PREFIX="assets/minecraft/textures/"


def outputs():
    spec=json.loads(SOURCE.read_text())
    wool=json.loads((ROOT/"Source/palettes/rafayshhh_8x8_master.json").read_text())["wool"]
    result={}
    specialized=legacy_sprites.textures()
    specialized.update({PREFIX+k+".png":v for k,v in phase5_art.textures().items()})
    specialized.update({PREFIX+k+".png":v for k,v in bedwars32_effects.textures().items()})
    for entry in spec:
        path=entry["path"]
        name=Path(path).stem
        if path in specialized:
            im=specialized[path]
        elif "/models/armor/" in path:
            material=name.split("_layer")[0]
            im=armor_art.model(material,int(name.split("_layer_")[1][0]),name.endswith("overlay"))
        elif "/blocks/" in path:
            im=blocks.tile(name,wool)
        else:
            parts=name.split("_")
            if name.endswith("_overlay") and name.startswith("leather"):
                im=Image.new("RGBA",(32,32))
                base=items.gear("leather",parts[1])
                pen=ImageDraw.Draw(im)
                for x,y in ((8,8),(23,8),(8,24),(23,24)):
                    if base.getpixel((x,y))[3]:
                        pen.line((x,y,x+2,y),fill="#ac855e")
            elif parts[0] in items.RAMPS and len(parts)==2:
                im=items.gear(*parts)
            elif name in ("diamond","emerald"):
                im=items.gear(name,"gem")
            else:
                im=items.utility(name)
        result[path]=im
    result["pack.png"]=Image.open(ROOT/"Gallery/branding/rafayshhh-bedwars.png").convert("RGB").resize((64,64),Image.Resampling.BOX).convert("RGBA")
    return result


def generate(check=False):
    spec=json.loads(SOURCE.read_text())
    manifest=json.loads((PACK/"pack.manifest.json").read_text())
    images=outputs()
    entries={e["path"]:e for e in manifest["assets"]}
    if set(entries)!=set(images)-{"pack.png"}:
        raise ValueError("32x32 manifest coverage differs")
    for path,im in images.items():
        if path!="pack.png" and list(im.size)!=entries[path]["dimensions"]:
            raise ValueError("dimensions differ "+path)
        target=PACK/path
        if check:
            with Image.open(target) as actual:
                if actual.size!=im.size or actual.convert("RGBA").tobytes()!=im.tobytes():
                    raise ValueError("source parity differs "+path)
        else:
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(png_bytes(im))
    for entry in spec:
        if "metadata" in entry:
            target=PACK/(entry["path"]+".mcmeta")
            value=json.dumps(entry["metadata"],separators=(",",":"))+"\n"
            if check:
                if target.read_text()!=value:raise ValueError("metadata differs")
            else:target.write_bytes(value.encode())


def previews():
    images=outputs()
    groups={}
    for path,im in images.items():
        if path=="pack.png":continue
        name=Path(path).stem
        group="gui" if "/gui/" in path else "armor" if "/models/" in path or any(x in name for x in ("helmet","chestplate","leggings","boots")) else "blocks" if "/blocks/" in path and im.height==32 else "items" if "/items/" in path else "effects"
        groups.setdefault(group,[]).append((name,im))
    dest=ROOT/"Gallery/previews/32x32"
    dest.mkdir(parents=True,exist_ok=True)
    for group,tiles in groups.items():
        size=280 if group=="gui" else 168
        columns=3 if group=="gui" else 6
        out=Image.new("RGB",(size*columns,((len(tiles)+columns-1)//columns)*size),"#222832")
        pen=ImageDraw.Draw(out)
        for i,(name,im) in enumerate(tiles):
            x=i%columns*size;y=i//columns*size
            pen.text((x+5,y+4),name,fill="#d4dde8")
            native=im.crop((0,0,im.width,min(im.height,im.width)))
            scale=max(1,min(3,(size-35)//max(native.size)))
            view=native.resize((native.width*scale,native.height*scale),Image.Resampling.NEAREST)
            out.paste(view,(x+6,y+24),view)
            if im.size==(32,32):
                out.paste(im,(x+112,y+25),im)
                inventory=im.resize((16,16),Image.Resampling.NEAREST)
                out.paste(inventory,(x+112,y+68),inventory)
        out.save(dest/(group+".png"),optimize=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--previews",action="store_true")
    args=parser.parse_args()
    generate(args.check)
    if args.previews:previews()
