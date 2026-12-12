"""Build Phase 4 review sheets from the distributed textures."""
import io
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageChops
from Tools.gameplay_essentials import PACK, ROOT, BRAND, SOURCE
from Tools.generate_refinement_previews import panel, place, surface

OUT = ROOT / "Gallery/previews/8x8-phase-4"
BASE = "61270079e73fd531da0f3020f0b1b13efb351d2d"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with Image.open(BRAND) as original:
        def brand(sheet,name,x,y):
            icon = original.resize((64,64),getattr(Image.Resampling,name)).convert("RGBA")
            for size,dx in [(64,0),(32,76),(16,122)]:
                place(sheet,icon.resize((size,size),Image.Resampling.BOX),x+dx,y,size)
        panel("Official pack icon","64, 32 and 16 pixel displays",["NEAREST","BOX","LANCZOS"],3,100,brand).save(OUT/"branding.png")
    assets=json.loads(SOURCE.read_text())["assets"]
    for group in sorted({a["group"] for a in assets.values()}):
        paths={Path(p).stem.removeprefix("hardened_clay_stained_"):p for p,a in assets.items() if a["group"]==group}
        def draw(sheet,name,x,y):
            path=paths[name]
            with Image.open(PACK/path) as image:
                place(sheet,image,x,y,64)
                place(sheet,image,x+66,y,image.width)
                if "/blocks/" in path:
                    place(sheet,surface(image),x+85,y,64,"#5a5860")
        panel(group,"Enlarged and native pixels   /   block faces repeat 4 x 4",list(paths),4,99,draw).save(OUT/(group.lower()+".png"))
    def armor_row(sheet, material, x, y):
        for idx, piece in enumerate(("helmet","chestplate","leggings","boots")):
            dye = {"leather red":"#d63045", "leather blue":"#396dd9"}.get(material)
            prefix = PACK / "assets/minecraft/textures/items"
            filename = ("leather" if dye else material) + "_" + piece
            with Image.open(prefix / (filename+".png")) as file:
                icon = file.convert("RGBA")
            if dye:
                tinted = ImageChops.multiply(icon.convert("RGB"),Image.new("RGB",icon.size,dye)).convert("RGBA")
                tinted.putalpha(icon.getchannel("A"))
                with Image.open(prefix / (filename+"_overlay.png")) as trim:
                    tinted.alpha_composite(trim)
                icon = tinted
            place(sheet,icon,x+36*idx,y,32)
            place(sheet,icon,x+36*idx+8,y+38,16)
    panel("Armor inventory", "32 px and native 16 px   /   leather trim composited after dye",
          ["leather red","leather blue","chainmail","iron","gold","diamond"],3,96,armor_row).save(OUT/"armor.png")
    def compare(sheet,name,x,y):
        path=f"assets/minecraft/textures/blocks/wool_colored_{name}.png"
        raw=subprocess.check_output(["git","show",BASE+":"+(PACK.relative_to(ROOT)/path).as_posix()],cwd=ROOT)
        for dx,image in [(0,Image.open(io.BytesIO(raw))),(80,Image.open(PACK/path))]:
            place(sheet,surface(image),x+dx,y,64)
    panel("Cool wool in daylight","Previous at left   /   revised at right",["blue","purple","cyan","light_blue"],4,100,compare).save(OUT/"wool.png")


if __name__=="__main__":
    main()
