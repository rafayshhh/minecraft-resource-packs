"""Report distributed PNG storage and decoded RGBA estimates."""
import argparse
import json
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from PIL import Image
from Tools.validate import PACKS


def measure(names, open_file):
    sizes, alpha = Counter(), Counter()
    pixels = png_bytes = animations = 0
    oversized = []
    icon_bytes = 0
    for name in sorted(names):
        if not name.endswith(".png"):
            continue
        with open_file(name) as file, Image.open(file) as image:
            image.load()
            file.seek(0,2)
            length = file.tell()
            if name == "pack.png":
                icon_bytes = length
                continue
            if not name.startswith("assets/"):
                continue
            sizes[image.size] += 1
            pixels += image.width * image.height
            png_bytes += length
            values = set(image.convert("RGBA").getchannel("A").tobytes())
            alpha["opaque" if values=={255} else "cutout" if values<={0,255} else "translucent"] += 1
            if name+".mcmeta" in names:
                with open_file(name+".mcmeta") as sidecar:
                    animations += int("animation" in json.load(sidecar))
            if max(image.size)>16:
                oversized.append(name)
    return dict(textures=sum(sizes.values()),sizes=dict(sizes),texels=pixels,rgba_bytes=pixels*4,
                alpha=dict(alpha),animated=animations,larger_than_16=oversized,png_bytes=png_bytes,icon_bytes=icon_bytes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack",nargs="?")
    parser.add_argument("--all",action="store_true")
    parser.add_argument("--baseline-zip",type=Path,help="compare a single pack with a previous distributable ZIP")
    args=parser.parse_args()
    packs=[Path(args.pack)] if args.pack and not args.all else sorted(p.parent for p in PACKS.glob("*/pack.manifest.json"))
    if args.baseline_zip and len(packs)!=1:
        parser.error("--baseline-zip needs one pack")
    for pack in packs:
        names={p.relative_to(pack).as_posix() for p in pack.rglob("*") if p.is_file()}
        stats=measure(names,lambda n: (pack/n).open("rb"))
        print(pack.name,stats)
        built=PACKS.parent/"Builds"/(pack.name+".zip")
        if built.is_file():
            print("Built ZIP bytes",built.stat().st_size)
        if args.baseline_zip:
            with ZipFile(args.baseline_zip) as archive:
                base=measure(set(archive.namelist()),archive.open)
            print("Change from baseline",{k:stats[k]-base[k] for k in ("textures","texels","rgba_bytes","animated","png_bytes","icon_bytes")})
            if built.is_file():
                print("ZIP byte change",built.stat().st_size-args.baseline_zip.stat().st_size)


if __name__=="__main__":
    main()
