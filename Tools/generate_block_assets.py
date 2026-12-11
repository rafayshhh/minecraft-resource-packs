"""Render original defense faces using verified Minecraft 1.8.9 paths."""
import argparse
import json
import os
from pathlib import Path
import sys
import zipfile

from PIL import Image
from Tools.combat_assets import PACK, ROOT
from Tools.image_utils import render_pixel_matrix

SOURCE = ROOT / "Source/design-specs/8x8/block-assets.json"
REFERENCE = SOURCE.with_name("minecraft-1.8.9-asset-reference.json")


def generate(check=False, jar=None):
    data = json.loads(SOURCE.read_text(encoding="utf8"))
    reference = json.loads(REFERENCE.read_text(encoding="utf8"))
    if data["minecraft_version"] != "1.8.9" or reference["minecraft_version"] != "1.8.9":
        raise ValueError("expected 1.8.9 source and reference")
    verified = {a["expected_path"] for a in reference["assets"] if a["verified"] and a["category"] == "block"}
    jar = jar or os.environ.get("MINECRAFT_1_8_9_JAR")
    if jar:
        with zipfile.ZipFile(jar) as archive:
            verified.intersection_update(archive.namelist())

    manifest = json.loads((PACK / "pack.manifest.json").read_text(encoding="utf8"))
    expected = {a["id"]: a for a in manifest["assets"]
                if a["source_definition"].startswith(SOURCE.relative_to(ROOT).as_posix() + "#")}
    outputs = {}
    for item in data["blocks"]:
        name, rel = item["id"], item["path"]
        if rel not in verified or rel != f"assets/minecraft/textures/blocks/{name}.png":
            raise ValueError(f"unverified 1.8.9 path: {rel}")
        entry = expected.get(name, {})
        if entry.get("path") != rel or rel in outputs:
            raise ValueError(f"duplicate or unlisted block: {rel}")
        image = render_pixel_matrix(item["grid"], item["palette"])
        if image.size != (8, 8) or list(image.size) != item["dimensions"] or entry["dimensions"] != [8, 8]:
            raise ValueError(f"wrong dimensions: {rel}")
        alpha = {0, 255} if name in {"glass", "ladder"} else {255}
        if set(image.getchannel("A").tobytes()) != alpha:
            raise ValueError(f"wrong alpha: {rel}")
        outputs[rel] = image
    if len(outputs) != len(expected):
        raise ValueError("block source does not cover the manifest")
    for rel, image in outputs.items():
        target = PACK / rel
        if check:
            with Image.open(target) as current:
                if current.mode != "RGBA" or current.size != image.size or current.tobytes() != image.tobytes():
                    raise ValueError(f"output differs: {rel}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            image.save(target, format="PNG", compress_level=9)
    return len(outputs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--jar", type=Path, help="also verify paths against this local 1.8.9 client JAR")
    args = parser.parse_args()
    try:
        count = generate(args.check, args.jar)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print("Verified" if args.check else "Generated", count, "blocks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
