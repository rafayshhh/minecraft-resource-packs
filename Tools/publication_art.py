"""Render the unified gallery from the published ZIPs and matched offline F2 captures."""
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path("Publication/Gallery")
SHOTS = Path("Gallery/in-game/collection")
SIZE = (2560, 1440)
INK = "#0b0c0e"
WHITE = "#f4f1ea"
RED = "#d62c43"
NEAR = Image.Resampling.NEAREST
CENTERS = (472, 1280, 2088)
RES = ("8x8", "16x16", "32x32")


def artwork():
    data = json.loads(Path("Documentation/release-candidates.json").read_text("utf8"))
    packs = {}
    for entry in data["packs"]:
        archive = (Path("Builds") / entry["filename"]).read_bytes()
        if sha256(archive).hexdigest() != entry["sha256"]:
            raise ValueError("Expected the official ZIP for " + entry["edition"])
        with ZipFile(BytesIO(archive)) as z:
            packs[entry["edition"]] = {
                Path(p).stem: Image.open(BytesIO(z.read(p))).convert("RGBA")
                for p in z.namelist()
                if p.endswith(".png") and ("/items/" in p or "/blocks/" in p)
            }
    return packs


@lru_cache(None)
def typeface(size, weight):
    font = ImageFont.truetype("SegUIVar.ttf", size)
    font.set_variation_by_axes([weight, 36])
    return font


def lettering(im, text, x, y, size, weight=600, color=WHITE, tracking=0, left=False):
    """Position by optical bounds, with explicit letterspacing in master pixels."""
    font = typeface(size, weight)
    mask = Image.new("L", (round(font.getlength(text)) + size*2 + len(text)*abs(tracking), size*2))
    draw = ImageDraw.Draw(mask)
    for i, ch in enumerate(text):
        advance = font.getlength(text[:i+1]) - font.getlength(ch)
        draw.text((round(size/2 + advance + i*tracking), size), ch, fill=255,
                  font=font, anchor="ls")
    mask = mask.crop(mask.getbbox())
    x = x if left else x-mask.width//2
    y -= mask.height//2
    if min(x, y) < 0 or x+mask.width > im.width or y+mask.height > im.height:
        raise ValueError(text)
    im.paste(color, (x, y, x+mask.width, y+mask.height), mask)


def glow(im, center, radii, color, amount):
    x, y = center
    w, h = radii
    spot = Image.radial_gradient("L").point(lambda v: amount * (1-v/255)**2)
    im.paste(color, (x-w, y-h, x+w, y+h), spot.resize((2*w, 2*h), Image.Resampling.BILINEAR))


def backdrop(hero=False):
    im = Image.new("RGB", (640, 360), INK)
    glow(im, (420 if hero else 320, 68), (485, 365), "#42434b", 155)
    if hero:
        glow(im, (492, 164), (204, 214), "#68232c", 129)
        glow(im, (463, 290), (212, 64), "#7a5f5a", 60)
    else:
        for x in CENTERS:
            glow(im, (x//4, 186), (144, 180), "#46434a", 65)
    return im.resize(SIZE, Image.Resampling.BILINEAR)


def comparison(title):
    im = backdrop()
    lettering(im, title, 1280, 156, 102, 630, tracking=-2)
    ImageDraw.Draw(im).rectangle((1232, 247, 1327, 253), RED)
    for x, label in zip(CENTERS, RES):
        lettering(im, label, x, 1292, 62, 540, tracking=1)
    return im


def shadow(im, layer, xy, blur, offset, opacity):
    # Only the projected shadow is diffused. Surface pixels stay untouched.
    pad = blur * 3
    alpha = Image.new("L", (layer.width+pad*2, layer.height+pad*2))
    alpha.paste(layer.getchannel("A"), (pad, pad))
    alpha = alpha.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v*opacity)
    x, y = xy[0]-pad+offset[0], xy[1]-pad+offset[1]
    im.paste("#020205", (x, y, x+alpha.width, y+alpha.height), alpha)


def sprite(im, art, name, x, y, size, depth=0):
    obj = art[name]
    obj = obj.crop(obj.getbbox())
    # Normalize by visible extent, retaining each original silhouette and aspect.
    factor = size / max(obj.size)
    obj = obj.resize(tuple(round(v*factor) for v in obj.size), NEAR)
    pos = x-obj.width//2, y-obj.height//2
    shadow(im, obj, pos, max(9, size//18), (depth, depth+size//13), .65)
    if depth:
        edge = obj.point([int(v*.49) for v in range(256)]*3 + list(range(256)))
        for d in range(depth, 0, -1):
            im.paste(edge, (pos[0]+d, pos[1]+d), edge)
    im.paste(obj, pos, obj)


def cube(im, art, key, x, y, side):
    """Project the top and two side faces onto an isometric grid."""
    s = side
    rise = s//2
    # Isolate the projected faces so shading never changes the stored texture.
    layer = Image.new("RGBA", (2*s, 2*s))
    source = art[key].resize((s, s), NEAR)
    roof = source.transform((2*s, s), Image.Transform.AFFINE,
                            (.5, 1, -rise, -.5, 1, rise), NEAR)
    layer.paste(roof)
    for i, light in enumerate((.9, .61)):
        face = Image.blend(Image.new("RGBA", source.size, "black"), source, light)
        wall = face.transform((s, s+rise), Image.Transform.AFFINE,
                              (1, 0, 0, i-.5, 1, -i*rise), NEAR)
        layer.paste(wall, (s*i, rise), wall)
    pos = x-s, y-s
    shadow(im, layer, pos, s//9, (6, s//6), .56)
    im.paste(layer, pos, layer)


def hero(packs):
    im = backdrop(True)
    d = ImageDraw.Draw(im)
    d.rectangle((171, 456, 248, 465), RED)
    lettering(im, "RafayShhh", 283, 460, 68, 600, left=True)
    lettering(im, "Bedwars", 165, 676, 278, 700, tracking=-10, left=True)
    lettering(im, "8x8   •   16x16   •   32x32", 169, 907, 63, 550, left=True)
    lettering(im, "Minecraft 1.8.9", 171, 1021, 49, 450, "#b3b2b4", left=True)
    glow(im, (1780, 1174), (624, 89), "#030305", 228)
    glow(im, (2048, 1197), (476, 56), "#050507", 198)
    cube(im, packs["8x8"], "end_stone", 1544, 572, 176)
    cube(im, packs["16x16"], "wool_colored_red", 2070, 880, 320)
    sprite(im, packs["32x32"], "diamond_sword", 1780, 682, 945, 22)
    return im


def weapons(im, x, art):
    sprite(im, art, "diamond_sword", x, 622, 486)
    for i, item in enumerate(("iron_sword", "gold_sword", "bow_pulling_2")):
        sprite(im, art, item, x+232*(i-1), 1044, 176)


def tools(im, x, art):
    sprite(im, art, "diamond_pickaxe", x-168, 622, 320)
    sprite(im, art, "iron_axe", x+178, 622, 288)
    for i, item in enumerate(("gold_ingot", "diamond", "emerald")):
        sprite(im, art, item, x+214*(i-1), 1010, 168)


def armor(im, x, art):
    for part, height, length in [("helmet", 443, 192), ("chestplate", 695, 250),
                                 ("leggings", 945, 186), ("boots", 1128, 144)]:
        sprite(im, art, "diamond_"+part, x, height, length)


def blocks(im, x, art):
    cube(im, art, "wool_colored_red", x, 582, 220)
    cube(im, art, "end_stone", x-178, 840, 160)
    cube(im, art, "planks_oak", x+178, 840, 160)
    cube(im, art, "obsidian", x, 990, 160)


def frame(edition, view):
    with Image.open(SHOTS / f"{view}-{edition}.png") as im:
        if im.size != (800, 880):
            raise ValueError("Unexpected viewport for " + edition)
        return im.convert("RGB")


def inventory(im, x, edition):
    # Isolate the entire 176 x 166 GUI panel at the client's double GUI scale.
    menu = frame(edition, "inventory").crop((224, 274, 576, 606))
    im.paste(menu.resize((704, 664), NEAR), (x-352, 327))
    bar = frame(edition, "bridge").crop((218, 784, 582, 880))
    im.paste(bar.resize((728, 192), NEAR), (x-364, 1026))


def gameplay(im, x, edition):
    im.paste(frame(edition, "bridge").crop((16, 0, 784, 880)), (x-384, 322))


def save(im, name):
    if im.size != SIZE or im.mode != "RGB":
        raise ValueError(name)
    im.info.clear()
    im.save(OUT / (name+".png"), optimize=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    packs = artwork()
    save(hero(packs), "bedwars")
    for name, title, compose in (
        ("weapons", "Weapons", weapons),
        ("tools-and-resources", "Tools & resources", tools),
        ("armor", "Armor", armor),
        ("wool-and-blocks", "Wool & blocks", blocks),
    ):
        im = comparison(title)
        for x, edition in zip(CENTERS, RES):
            compose(im, x, packs[edition])
        save(im, name)
    for name, title, compose in (
        ("inventory-and-hud", "Inventory & HUD", inventory),
        ("gameplay", "In game", gameplay),
    ):
        im = comparison(title)
        for x, edition in zip(CENTERS, RES):
            compose(im, x, edition)
        save(im, name)


if __name__ == "__main__":
    main()
