"""Render CurseForge artwork from verified packs and existing vanilla captures."""
import hashlib
import json
import math
import random
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageColor, ImageDraw, ImageFont

OUT = Path("Publication")
PORTRAIT = Path("Gallery/branding/rafayshhh-bedwars.png")
PAPER = "#fff6df"
INK = "#10101b"
MUTED = "#b9bed2"
COLORS = {8: "#ff5554", 16: "#3ae2ce", 32: "#ffba46"}
SHOTS = {
    8: ("screenshots/8x8-phase-5", "hud", "crit"),
    16: ("in-game/16x16-phase7", "wool-lineup", "hit-particles"),
    32: ("in-game/32x32-phase8", "hud", "hit-particles"),
}
NEAR = Image.Resampling.NEAREST


def save(im, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    clean = im.convert("RGB")
    clean.info.clear()
    clean.save(path, optimize=True)


@lru_cache(None)
def font(size, face):
    return ImageFont.truetype(face + ".ttf", size)


def label(im, x, y, text, size, color=PAPER, face="impact", center=False, lean=False):
    """Use ink bounds so slanted lettering stays aligned to the grid."""
    f = font(size, face)
    l, t, r, b = f.getbbox(text)
    w, h = r - l, b - t
    mask = Image.new("L", (w, h))
    ImageDraw.Draw(mask).text((-l, -t), text, font=f, fill=255)
    if lean:
        w += math.ceil(.14*h)
        mask = mask.transform((w, h), Image.Transform.AFFINE,
                              (1, .14, -.14*h, 0, 1, 0), Image.Resampling.BICUBIC)
    if center:
        x -= w//2
    if x < 0 or x+w > im.width or y+h > im.height:
        raise ValueError((text, x, y, w, h))
    im.paste(color, (x, y, x+w, y+h), mask)
    return w


def mix(a, b, t):
    return tuple(round(u + (v-u)*t) for u, v in zip(a, b))


def field(n, height=900, hero=False):
    accent = ImageColor.getrgb(COLORS[n])
    small = Image.new("RGB", (200, height//8))
    for y in range(small.height):
        for x in range(200):
            r = math.hypot(x-(148 if hero else 100), (y-small.height/2)*1.3)
            small.putpixel((x, y), mix((13, 13, 24), accent, .24*max(0, 1-r/110)**2))
    im = small.resize((1600, height), Image.Resampling.BILINEAR)
    d = ImageDraw.Draw(im, "RGBA")
    for x in range(-400, 2100, 24):
        for y in range(0, height, 24):
            if abs(x-800) > 530:
                d.rectangle((x, y, x+3, y+3), (*accent, 48))
    if hero:
        for x, w, a in [(1000, 8, 170), (1032, 460, 65), (1504, 32, 160), (1560, 7, 140)]:
            shift = height//3
            d.polygon([(x+shift, 0), (x+w+shift, 0), (x+w-shift, height),
                       (x-shift, height)], (*accent, a))
        rng = random.Random(89)
        for _ in range(85):
            x, y = rng.randrange(810, 1600), rng.randrange(height)
            k = rng.choice([4, 8, 12])
            d.rectangle((x, y, x+k, y+k), (*accent, rng.randrange(50, 200)))
    return im


def edition(n):
    return f"{n}x{n}"


def brand(im, n, x, y, all_packs=False):
    accent = COLORS[n]
    im.paste(Image.open(PORTRAIT).resize((84, 84), NEAR), (x, y))
    label(im, x+106, y+6, "RafayShhh", 43, PAPER, "arialbd")
    line = "JAVA 1.8.9   /   PVP" if all_packs else f"BEDWARS   /   {edition(n)}"
    label(im, x+107, y+61, line, 24, accent, "consolab")


def sheet(n, title, info, k):
    im = field(n)
    d = ImageDraw.Draw(im)
    brand(im, n, 72, 56)
    label(im, 1528-115, 80, f"{k:02} / 10", 26, MUTED, "consolab")
    d.line((72, 172, 1528, 172), "#3b3746", 2)
    d.rectangle((72, 170, 226, 175), COLORS[n])
    label(im, 68, 211, title.upper(), 84, lean=True)
    label(im, 72, 809, info, 30, MUTED, "arialbd")
    label(im, 1315, 815, "JAVA   /   1.8.9", 24, COLORS[n], "consolab")
    return im


def pack(record):
    data = (Path("Builds") / record["filename"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != record["sha256"]:
        raise ValueError("Expected the official ZIP")
    with ZipFile(BytesIO(data)) as z:
        return {Path(p).stem: Image.open(BytesIO(z.read(p))).convert("RGBA")
                for p in z.namelist() if "/items/" in p or "/blocks/" in p
                if p.endswith(".png")}


def sprite(im, art, key, x, y, size):
    src = art[key]
    src = src.crop(src.getbbox())
    scale = size // max(src.size)
    w, h = src.width*scale, src.height*scale
    src = src.resize((w, h), NEAR)
    x, y = x-w//2, y-h//2
    im.paste(INK, (x, y+12, x+w, y+h+12), src.getchannel("A"))
    im.paste(src, (x, y), src)


def cube(im, art, key, x, y, s):
    """Orthographic preview. Preserve the palette on top, shade the two sides."""
    def face(name, light):
        a = art[name].resize((s, s), NEAR)
        return Image.blend(Image.new("RGBA", a.size, "black"), a, light)

    top = face(key+"_top" if key in ("tnt", "log_oak") else key, 1)
    side = key+"_side" if key == "tnt" else key
    transform = Image.Transform.AFFINE
    roof = top.transform((2*s, s), transform, (.5, 1, -s/2, -.5, 1, s/2), NEAR)
    im.paste(roof, (x-s, y-s), roof)
    for i, a in enumerate((.89, .68)):
        m = (1, 0, 0, i-.5, 1, -s*i/2)
        wall = face(side, a).transform((s, s*3//2), transform, m, NEAR)
        im.paste(wall, (x+(i-1)*s, y-s//2), wall)


def icon(n=None):
    im = Image.open(PORTRAIT).convert("RGB").resize((400, 400), Image.Resampling.LANCZOS)
    if n:
        d = ImageDraw.Draw(im)
        d.polygon([(128, 400), (174, 300), (400, 300), (400, 400)], INK)
        d.polygon([(142, 400), (184, 310), (400, 310), (400, 400)], COLORS[n])
        label(im, 289, 325, edition(n), 71, INK, center=True, lean=True)
    return im


def cover(n, art, banner=False, collection=False):
    h = 480 if banner else 900
    im = field(n, h, True)
    accent = COLORS[n]
    y = 54 if banner else 132
    brand(im, n, 80, y, True)
    for offset, col in [(12, "#900d2e"), (0, PAPER)]:
        label(im, 68, y+125+offset, "BEDWARS", 178 if collection else 196, col, lean=True)
    line = "PVP RESOURCE PACKS" if collection else edition(n)+"   /   RESOURCE PACK"
    if banner:
        label(im, 82, 388, line, 43, accent, "consolab")
    else:
        label(im, 70, 458, edition(n), 161, accent, lean=True)
        label(im, 84, 704, "PVP RESOURCE PACK", 36, PAPER, "consolab")
    if collection:
        for i, res in enumerate(COLORS):
            sprite(im, art[res], "diamond_sword", 963+236*i, 236, 224)
            label(im, 963+236*i, 390, edition(res), 34, PAPER if res == 8 else COLORS[res], "consolab", True)
    else:
        s = 86 if banner else 130
        cy = h//2
        cube(im, art, "wool_colored_red", 1020, cy+s, s)
        cube(im, art, "tnt", 1368, cy+s, s)
        cube(im, art, "end_stone", 982, cy-s-24, s*2//3)
        sprite(im, art, "emerald", 1490, cy-s*3//2+20, s)
        sprite(im, art, "diamond_sword", 1170, cy, 384 if banner else 506)
    return im


def capture(n, k):
    base, play, fx = SHOTS[n]
    name = {2: play, 7: "inventory", 8: fx}[k]
    source = Image.open(Path("Gallery", base, name+".png"))
    im = field(n)
    brand(im, n, 64, 34)
    title = {2: "FIELD TEST", 7: "INVENTORY", 8: "HIT PARTICLES"}[k]
    label(im, 800, 45, title, 67, center=True, lean=True)
    label(im, 1270, 63, "IN GAME   /   1.8.9", 25, COLORS[n], "consolab")
    if k == 7:
        box = (27, 65, 827, 437) if n == 8 else (227, 147, 627, 333)
    elif n == 32 and k == 8:
        box = (27, 70, 827, 442)
    else:
        box = (27, 108, 827, 480)
    area = source.crop(box)
    im.paste(area.resize((1600, 744), NEAR), (0, 156))
    ImageDraw.Draw(im).rectangle((0, 150, 1599, 155), COLORS[n])
    return im


def gallery(n, art):
    yield "01-cover", cover(n, art)
    yield "02-field-test", capture(n, 2)
    im = sheet(n, "Short swords", "Wood, stone, iron, gold and diamond", 3)
    for i, name in enumerate(("wood", "stone", "iron", "gold", "diamond")):
        x = 219+290*i
        sprite(im, art, name+"_sword", x, 511, 256)
        label(im, x, 696, name.upper(), 33, COLORS[n], "consolab", True)
    yield "03-swords", im

    im = sheet(n, "Breaking in", "Pickaxes, axes, shears and the four generator drops", 4)
    for i, key in enumerate(("wood_pickaxe", "iron_pickaxe", "diamond_pickaxe",
                             "gold_axe", "diamond_axe", "shears")):
        sprite(im, art, key, 200+240*i, 469, 205)
    for i, key in enumerate(("iron_ingot", "gold_ingot", "diamond", "emerald")):
        sprite(im, art, key, 485+210*i, 682, 120)
    yield "04-tools", im

    im = sheet(n, "Team colors", "All sixteen wool colors with oak, end stone and obsidian", 5)
    wool = ("white silver gray black red orange yellow pink lime green cyan light_blue "
            "blue purple magenta brown").split()
    for i, color in enumerate(wool):
        tile = art["wool_colored_"+color].resize((160, 160), NEAR)
        im.paste(tile, (100+180*(i%8), 334+176*(i//8)))
    for i, name in enumerate(("planks_oak", "end_stone", "obsidian")):
        tile = art[name].resize((80, 80), NEAR)
        for j in range(6):
            im.paste(tile, (80+480*i+j*80, 697))
    yield "05-wool", im

    im = sheet(n, "Suit up", "Chainmail, iron, gold and diamond equipment", 6)
    for i, material in enumerate(("chainmail", "iron", "gold", "diamond")):
        x = 258+360*i
        for j, slot in enumerate(("helmet", "chestplate", "leggings", "boots")):
            sprite(im, art, material+"_"+slot, x-82+164*(j%2), 426+177*(j//2), 144)
        label(im, x, 715, material.upper(), 30, COLORS[n], "consolab", True)
    yield "06-equipment", im
    yield "07-inventory", capture(n, 7)
    yield "08-particles", capture(n, 8)

    im = sheet(n, "Island materials", "Block study    /    Timber, stone, minerals and bed defense", 9)
    for i, trio in enumerate([("planks_oak", "brick", "log_oak"),
                              ("cobblestone", "stonebrick", "diamond_ore"),
                              ("end_stone", "obsidian", "tnt")]):
        x = 308+492*i
        for j in (0, 2, 1):
            key = trio[j]
            cube(im, art, key, x+(j-1)*116, (509, 626, 509)[j], 112)
    yield "09-blocks", im

    im = sheet(n, "The PvP loadout", "Combat, mobility and utility items", 10)
    keys = ("bow_pulling_2", "diamond_sword", "apple_golden", "ender_pearl",
            "fireball", "bucket_water", "arrow", "shears", "bed")
    for i, key in enumerate(keys[:3]):
        sprite(im, art, key, 350+450*i, 471, 286)
    for i, key in enumerate(keys[3:]):
        sprite(im, art, key, 272+211*i, 707, 116)
    yield "10-loadout", im


def compare(packs, blocks):
    im = field(8)
    brand(im, 8, 72, 56, True)
    label(im, 800, 57, "BEDWARS   /   "+("BLOCKS" if blocks else "COMBAT"), 73,
          center=True, lean=True)
    for i, (n, art) in enumerate(packs.items()):
        x = 300+500*i
        d = ImageDraw.Draw(im)
        d.rectangle((x-223, 181, x+223, 187), COLORS[n])
        label(im, x, 233, edition(n), 74, COLORS[n], center=True, lean=True)
        if blocks:
            for j, key in enumerate(("wool_colored_red", "end_stone", "planks_oak", "obsidian")):
                im.paste(art[key].resize((192, 192), NEAR),
                         (x-200+208*(j%2), 360+208*(j//2)))
        else:
            sprite(im, art, "diamond_sword", x, 510, 320)
            sprite(im, art, "iron_sword", x-132, 708, 124)
            sprite(im, art, "bow_pulling_2", x+132, 708, 124)
    note = "Red wool, end stone, oak and obsidian" if blocks else "Diamond, iron and a fully drawn bow"
    label(im, 800, 822, note+"    /    Enlarged artwork", 27, MUTED, "arialbd", True)
    return im


def main():
    records = json.loads(Path("Documentation/release-candidates.json").read_text("utf8"))
    packs = {int(r["edition"].split("x")[0]): pack(r) for r in records["packs"]}
    shared = OUT / "Shared"
    save(icon(), shared / "Branding/rafayshhh.png")
    save(cover(8, packs, True, True), shared / "Promotional/bedwars.png")
    for blocks in (True, False):
        name = "blocks" if blocks else "combat"
        save(compare(packs, blocks), shared / f"Comparison/{name}.png")
    for n, art in packs.items():
        root = OUT / edition(n)
        save(icon(n), root / f"Icon/rafayshhh-{edition(n)}.png")
        save(cover(n, art, True), root / f"Banner/bedwars-{edition(n)}.png")
        for slug, im in gallery(n, art):
            save(im, root / f"Gallery/{slug}-{edition(n)}.png")


if __name__ == "__main__":
    main()
