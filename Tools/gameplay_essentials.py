"""Render the Phase 4 matrix library and the official icon."""
import argparse
import json
from pathlib import Path
from PIL import Image

from Tools.combat_assets import PACK, ROOT
from Tools import armor_art, legacy_sprites
from Tools.image_utils import render_pixel_matrix

SOURCE = ROOT / "Source/design-specs/8x8/gameplay-essentials.json"
REFERENCE = SOURCE.with_name("minecraft-1.8.9-asset-reference.json")
BRAND = ROOT / "Gallery/branding/rafayshhh-bedwars.png"


def generate(check=False):
    data = json.loads(SOURCE.read_text())
    verified = {a["expected_path"] for a in json.loads(REFERENCE.read_text())["assets"] if a["verified"]}
    manifest = json.loads((PACK / "pack.manifest.json").read_text())
    prefix = SOURCE.relative_to(ROOT).as_posix() + "#"
    expected = {a["path"]: a for a in manifest["assets"] if a["source_definition"].startswith(prefix)}
    if set(expected) != set(data["assets"]):
        raise ValueError("gameplay source and manifest coverage differ")
    with Image.open(BRAND) as original:
        outputs = {"pack.png": original.convert("RGB").resize((64, 64), Image.Resampling.BOX)}
    for path, asset in data["assets"].items():
        if path not in verified or ".." in Path(path).parts or not path.startswith("assets/minecraft/textures/"):
            raise ValueError(f"unverified path {path}")
        image = render_pixel_matrix(data["matrices"][asset["matrix"]], asset["palette"])
        if image.size != (8, 8):
            raise ValueError(f"wrong dimensions for {path}")
        if "/blocks/" in path and not asset.get("opacity"):
            cutout = asset["group"] == "Bed" and not path.endswith("_top.png") or path.endswith("/grass_side_overlay.png")
            required = {0,255} if cutout else {255}
            if set(image.getchannel("A").tobytes()) != required:
                raise ValueError(f"incorrect block alpha for {path}")
        if asset.get("opacity"):
            alphas = asset["opacity"]
            for y, row in enumerate(data["matrices"][asset["matrix"]]):
                for x, symbol in enumerate(row):
                    image.putpixel((x,y), image.getpixel((x,y))[:3] + (alphas[symbol],))
        if asset["group"] in ("Tools", "Ranged", "Utility") or path.endswith("/items/bed.png"):
            canvas = Image.new("RGBA", (16, 16))
            canvas.alpha_composite(image,(4,4))
            image = canvas
        if list(image.size) != expected[path]["dimensions"]:
            raise ValueError(f"manifest dimensions differ for {path}")
        outputs[path] = image
    sheets = legacy_sprites.textures()
    sheets.update(armor_art.textures())
    specialized = {a["path"]: a for a in manifest["assets"] if a["source_definition"].startswith(("Tools/legacy_sprites.py#", "Tools/armor_art.py#"))}
    if set(sheets) != set(specialized):
        raise ValueError("specialized sheets and manifest coverage differ")
    for path, sheet in sheets.items():
        if list(sheet.size) != specialized[path]["dimensions"]:
            raise ValueError(f"invalid legacy dimensions for {path}")
        if path not in verified:
            raise ValueError(f"unverified specialized sheet {path}")
        outputs[path] = sheet
    metadata = PACK / "assets/minecraft/textures/items/compass.png.mcmeta"
    if check:
        if json.loads(metadata.read_text()) != {"animation": {}}:
            raise ValueError("invalid compass metadata")
    else:
        metadata.write_bytes(b'{\n  "animation": {}\n}\n')
    for path, image in outputs.items():
        target = PACK / path
        if check:
            with Image.open(target) as actual:
                if actual.info or actual.mode != image.mode or actual.size != image.size or actual.tobytes() != image.tobytes():
                    raise ValueError(f"output differs: {path}")
        else:
            target.parent.mkdir(parents=True,exist_ok=True)
            image.info.clear()
            image.save(target, compress_level=9)
    print(f"{len(outputs)-1} gameplay textures and icon {'verified' if check else 'generated'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    generate(parser.parse_args().check)
