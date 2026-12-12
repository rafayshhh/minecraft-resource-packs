"""Build the Phase 3.1 comparison gallery from the starting commit and active pack."""
import io
import json
import subprocess
import zipfile

from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from Tools.image_utils import render_pixel_matrix
from Tools.combat_assets import ROOT, PACK

BASE = "5b0299a08669fc12c0676b06445afe4d56e99d6d"
OUT = ROOT / "Gallery/previews/8x8-refinement"
NEAREST = Image.Resampling.NEAREST
INK = "#e9edf2"
CARD = "#293240"


def label(image, xy, value, size=13, color=INK):
    ImageDraw.Draw(image).text(xy, value, font=ImageFont.load_default(size=size), fill=color)


def panel(title, subtitle, names, columns, height, draw):
    rows = (len(names) + columns - 1) // columns
    sheet = Image.new("RGB", (24 + 168 * columns, 80 + rows * height), "#171b22")
    label(sheet, (16, 10), title, 24)
    label(sheet, (16, 44), subtitle, 14, "#aab9c9")
    for i, name in enumerate(names):
        x, y = 14 + i % columns * 168, 72 + i // columns * height
        ImageDraw.Draw(sheet).rectangle((x, y, x + 160, y + height - 6), fill=CARD)
        label(sheet, (x+5, y+4), name.replace("_", " "))
        draw(sheet, name, x+6, y+25)
    return sheet


def place(sheet, sprite, x, y, size, bg=None):
    tile = sprite.resize((size, size), NEAREST)
    if bg:
        ImageDraw.Draw(sheet).rectangle((x,y,x+size-1,y+size-1), fill=bg)
    sheet.paste(tile, (x,y), tile)


def surface(sprite):
    tile = Image.new("RGBA", (32,32))
    for x in range(0,32,8):
        for y in range(0,32,8):
            tile.paste(sprite, (x,y))
    return tile


def cube(top, side, bottom=False):
    # Project texture texels onto three parallelograms. Underside view uses the bottom face.
    cube_image = Image.new("RGBA",(65,66))
    faces = [((0,16),(4,2),(0,4),side,.85), ((32,32),(4,-2),(0,4),side,.68),
             ((0,16),(4,-2),(4,2),top,1)]
    if bottom:
        faces = [((0,16),(4,-2),(0,4),side,.85), ((32,0),(4,2),(0,4),side,.68),
                 ((0,48),(4,-2),(4,2),top,.86)]
    pen = ImageDraw.Draw(cube_image)
    for (ox,oy),(ux,uy),(vx,vy),sprite,brightness in faces:
        face = ImageEnhance.Brightness(sprite).enhance(brightness)
        for j in range(8):
            for i in range(8):
                x,y=ox+i*ux+j*vx,oy+i*uy+j*vy
                pen.polygon([(x,y),(x+ux,y+uy),(x+ux+vx,y+uy+vy),(x+vx,y+vy)],fill=face.getpixel((i,j)))
    return cube_image


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    # Reconstruct the two historical revisions even as the active pack grows.
    final = "61270079e73fd531da0f3020f0b1b13efb351d2d"
    folder = PACK.relative_to(ROOT)
    archive_after = subprocess.check_output(["git","archive","--format=zip",final,folder.as_posix(),
                                             "Source/design-specs/8x8/combat-assets.json"],cwd=ROOT)
    with zipfile.ZipFile(io.BytesIO(archive_after)) as after:
        manifest = json.loads(after.read((folder/"pack.manifest.json").as_posix()))
        spec = json.loads(after.read("Source/design-specs/8x8/combat-assets.json"))
        final_pngs = {p:after.read(p) for p in after.namelist() if p.endswith(".png")}
    archive=subprocess.check_output(["git","archive","--format=zip",BASE,PACK.relative_to(ROOT).as_posix()],cwd=ROOT)
    old,new={},{}
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        entries=[(a["id"],a["path"]) for a in manifest["assets"] if a["path"].startswith("assets/")]
        for name,path in entries+[("badge","pack.png")]:
            old[name]=Image.open(io.BytesIO(z.read((PACK.relative_to(ROOT)/path).as_posix()))).convert("RGBA")
            new[name]=Image.open(io.BytesIO(final_pngs[(folder/path).as_posix()])).convert("RGBA")
    names=[n for n,_ in entries]
    groups=[[i["id"] for i in spec[g]] for g in ("swords","wool","resources")]
    swords,wool,resources=groups
    blocks=[n for n in names if all(n not in g for g in groups)]
    for title,art in [("before",old),("after",new)]:
        def overview(s,n,x,y):
            place(s,art[n],x,y,64)
            place(s,art[n],x+65,y+2,art[n].width)
            place(s,art[n],x+98,y,48,"#deded2")
        panel("Complete inventory / "+title,"Enlarged   /   native pixels   /   light surround",names,6,91,overview).save(OUT/f"complete-{title}.png")
    for filename,group in [("sword-comparison",swords),("resource-comparison",resources),("defense-block-comparison",blocks),("branding-comparison",["badge"])]:
        def compare(s,n,x,y):
            place(s,old[n],x,y,64)
            place(s,new[n],x+80,y,64)
            place(s,new[n],x+63,y+71,16)
            if n in swords + resources or n in ("glass","ladder"):
                for i, art in enumerate((old,new)):
                    for j, bg in enumerate(("white","obsidian","planks_oak")):
                        px = x + 80*i + 16*j
                        place(s, art[bg], px, y+70, 16)
                        place(s, art[n], px, y+70, 16)
        panel(filename.replace("-"," ").title(),"Baseline at left   /   refinement at right",group,min(5,max(3,len(group))),119,compare).save(OUT/(filename+".png"))
    def wool_studies(sheet, name, x, y):
        # Suppress the highlight to isolate the shadow-only two-tone study.
        definition = next(item for item in spec["wool"] if item["id"] == name)
        palette = dict(definition["palette"])
        palette["H"] = palette["A"]
        two_tone = render_pixel_matrix(definition["grid"], palette)
        for i, swatch in enumerate((old[name], two_tone, new[name])):
            place(sheet, swatch, x + i*50, y, 48)
    panel("Wool surface studies", "Solid baseline   /   two-tone   /   selected soft clusters",
          wool, 4, 87, wool_studies).save(OUT/"wool-comparison.png")
    for filename,group in [("wool-tiled-surfaces",wool),("defense-block-tiled-surfaces",blocks)]:
        def tiles(s,n,x,y):
            place(s,surface(old[n]),x,y,64)
            place(s,surface(new[n]),x+80,y,64)
        panel(filename.replace("-"," ").title(),"4 x 4 repeats    /    baseline and refinement",group,4,102,tiles).save(OUT/(filename+".png"))
    def swords_on_surfaces(s,n,x,y):
        for i,bg in enumerate(["white","obsidian","planks_oak"]):
            place(s,new[bg],x+i*48,y,48)
            place(s,new[n],x+i*48,y,48)
        place(s,new[n],x+64,y+54,16)
    panel("Sword family","White wool   /   obsidian   /   oak   /   native icon below",swords,5,106,swords_on_surfaces).save(OUT/"sword-family-final.png")
    def mockup(s,n,x,y):
        art=old if n.endswith("before") else new
        material=n.split()[0]
        side=art[material+("_side" if material=="tnt" else "_normal")]
        for i,face in enumerate(["top","bottom"]):
            view=cube(art[material+"_"+face],side,bool(i))
            s.paste(view,(x+77*i,y),view)
    panel("Sandstone and TNT","Generated face mockups   /   top and underside",["sandstone before","sandstone after","tnt before","tnt after"],4,101,mockup).save(OUT/"multi-face-block-mockups.png")


if __name__=="__main__":
    main()
