"""Check publication files and pinned distribution bytes. Use --write after review."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile

from PIL import Image

from Tools.collection_review import LEGACY_IMAGES

ROOT = Path("Publication")
REPORT = ROOT / "Verification/ASSET_MANIFEST.md"
SUMS = REPORT.with_name("SHA256SUMS.txt")
RECORDS = Path("Documentation/release-candidates.json")
PRIVATE = re.compile(
    r"(?i)(?:file:///|\b[a-z]:[\\/]|/(?:home|users)/|[\w.+-]+@[\w.-]+\.\w{2,}"
    r"|\b(?:\d{1,3}\.){3}\d{1,3}\b|<!--|(?:^|\n)(?:author|creator|gps|device):)"
)


def require(ok, location):
    if not ok:
        raise ValueError(f"Publication verification failed for {location}")


def png(data, name, export=False):
    allowed = {b"IHDR", b"IDAT", b"IEND"}
    if not export:
        allowed.update({b"PLTE", b"tRNS"})
    pos = 8
    while pos < len(data):
        kind = data[pos+4:pos+8]
        require(kind in allowed, (name, kind))
        pos += 12 + int.from_bytes(data[pos:pos+4], "big")
        if kind == b"IEND":
            break
    require(pos == len(data), name)
    with Image.open(BytesIO(data)) as im:
        require(im.format == "PNG", name)
        im.verify()
    with Image.open(BytesIO(data)) as im:
        im.load()
        if export:
            require(im.mode == "RGB" and not im.info, name)
        return im.size, im.convert("RGBA").getchannel("A").getextrema()


def release(record):
    path = Path("Builds") / record["filename"]
    sidecar = path.with_suffix(".sha256")
    for asset in record["github_assets"]:
        data = (path.parent / asset["label"]).read_bytes()
        require("sha256:" + sha256(data).hexdigest() == asset["digest"], asset["name"])
    require(sha256(path.read_bytes()).hexdigest() == record["sha256"], path)
    require(sidecar.read_text().strip().split(maxsplit=1) == [record["sha256"], path.name], sidecar)
    source = Path("Resourcepacks") / record["pack_id"]
    expected = {p.relative_to(source).as_posix() for p in (source / "assets").rglob("*")
                if p.is_file()} | {"pack.mcmeta", "pack.png"}
    with ZipFile(path) as z:
        names = set(z.namelist())
        require(len(names) == len(z.infolist()) == 243 and names == expected, path)
        require(not z.comment and z.testzip() is None, path)
        require(json.loads(z.read("pack.mcmeta"))["pack"]["pack_format"] == 1, path)
        images = {}
        animations = 0
        for entry in z.infolist():
            name = entry.filename
            require(not entry.comment and not entry.extra and
                    entry.date_time == (2020, 1, 1, 0, 0, 0), name)
            data = z.read(name)
            require(data == (source / name).read_bytes(), name)
            if name.endswith(".png"):
                images[name] = png(data, name)
            elif name.endswith(".png.mcmeta"):
                image = name.removesuffix(".mcmeta")
                require(image in names, name)
                meta = json.loads(data)
                if "animation" in meta:
                    animations += 1
                    anim = meta["animation"]
                    w, h = Image.open(BytesIO(z.read(image))).size
                    require(h % w == 0 and anim.get("frametime", 1) > 0, name)
                    for frame in anim.get("frames", []):
                        if isinstance(frame, dict):
                            require(frame.get("time", 1) > 0, name)
                            frame = frame["index"]
                        require(0 <= frame < h // w, name)
                else:
                    require(meta == {"texture": {"blur": True}}, name)
        require(len(images) == 234 and animations == 7, path)
        transparent = sum(bounds[0] < 255 for _, bounds in images.values())
        require(transparent > 0, path)
        print(path.name, "PNG with transparency:", transparent)
    return path, sidecar, names


def inventory():
    rows = []
    sums = []

    def add(path, size, result):
        data = path.read_bytes()
        digest = sha256(data).hexdigest()
        sums.append(f"{digest}  {path.as_posix()}\n")
        rows.append(f"| {path.as_posix()} | {size} | {len(data):,} | {digest} | {result} |\n")

    tracked = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    count = 0
    for name in tracked:
        p = Path(name)
        if not name or ROOT in p.parents:
            continue
        require(p.suffix.lower() not in {".jpg", ".jpeg", ".webp"}, p)
        if p.suffix.lower() == ".png":
            png(p.read_bytes(), p)
            count += 1
    print("Existing PNGs checked:", count)
    coverage = []
    for record in json.loads(RECORDS.read_text("utf8"))["packs"]:
        path, sidecar, names = release(record)
        coverage.append(names)
        add(path, "—", "Pinned ZIP, headers and payload pass")
        add(sidecar, "—", "Pinned checksum pass")
        e = record["edition"]
        folder = ROOT / e
        file_sheet = (folder / "CurseForge/File.md").read_text("utf8")
        require(path.name in file_sheet and record["sha256"] in file_sheet, e)
    require(all(paths == coverage[0] for paths in coverage), "edition coverage")
    expected = {ROOT / "Gallery" / (name + ".png"): (2560, 1440) for name in (
        "bedwars", "weapons", "tools-and-resources", "armor", "wool-and-blocks",
        "inventory-and-hud", "gameplay",
    )}
    expected[ROOT / "Shared/Branding/rafayshhh.png"] = (400, 400)
    require(set(ROOT.rglob("*.png")) == set(expected), "unified gallery and portrait")
    for legacy, master in LEGACY_IMAGES.items():
        path = Path("Gallery/previews/collection") / legacy
        require(path.read_bytes() == (ROOT / "Gallery" / master).read_bytes(), path)
        add(path, "2560 × 1440", f"Matches {master}")
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or p in (REPORT, SUMS):
            continue
        if p.suffix == ".png":
            size, _ = png(p.read_bytes(), p, True)
            require(size == expected[p], p)
            add(p, f"{size[0]} × {size[1]}", "RGB, chunks pass")
        else:
            require(p.suffix in {".md", ".txt"}, p)
            text = p.read_text("utf8")
            require(not PRIVATE.search(text), p)
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if not link.startswith("https://"):
                    require((p.parent / link.split("#")[0]).exists(), (p, link))
            add(p, "—", "Plain text, privacy scan pass")
    report = ("# Publication inventory\n\nPaths are relative to the repository root. "
              "The two generated verification indexes exclude themselves. "
              "See [audit scope](METADATA_AUDIT.md) and [SHA-256 list](SHA256SUMS.txt).\n\n"
              "| File | Pixels | Bytes | SHA-256 | Verification |\n"
              "|---|---|---:|---|---|\n")
    return {REPORT: report + "".join(rows), SUMS: "".join(sums)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for p, text in inventory().items():
        if args.write:
            p.write_text(text, "utf8", newline="\n")
        else:
            require(p.read_bytes() == text.encode(), p)
    print("Publication verification passed")


if __name__ == "__main__":
    main()
