"""Validate source pack structure and Minecraft-specific metadata."""
import argparse, json, re, sys
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
PACKS=ROOT/"Resourcepacks"
EXPECTED={"1.8.9":1}
ID_RE=re.compile(r"^[a-z0-9_.-]+$")
def validate_pack(pack):
    errors=[]
    for required in ("pack.mcmeta","pack.png","assets","pack.manifest.json"):
        if not (pack/required).exists(): errors.append(f"missing required {required}")
    if errors: return errors
    try:
        meta=json.loads((pack/"pack.mcmeta").read_text(encoding="utf8"))
        manifest=json.loads((pack/"pack.manifest.json").read_text(encoding="utf8"))
    except (OSError, json.JSONDecodeError) as exc: return [f"invalid JSON or unreadable file: {exc}"]
    if not isinstance(meta,dict) or not isinstance(meta.get("pack"),dict) or not isinstance(manifest,dict):
        return ["invalid pack metadata or manifest object"]
    version=manifest.get("minecraft_version")
    expected=EXPECTED.get(version)
    if expected is None: errors.append(f"unsupported/unregistered Minecraft version {version!r}; add explicit compatibility mapping")
    elif meta.get("pack",{}).get("pack_format") != expected: errors.append(f"pack_format must be {expected} for Minecraft {version}")
    desc=meta.get("pack",{}).get("description")
    if not isinstance(desc,str) or not desc.strip(): errors.append("pack description must be a non-empty string")
    if manifest.get("id") != pack.name: errors.append("manifest id must match pack folder name")
    if manifest.get("pack_format") != meta.get("pack",{}).get("pack_format"): errors.append("manifest pack_format disagrees with pack.mcmeta")
    if manifest.get("status") not in {"development","preview","prepared","released","archived"}: errors.append("invalid manifest status")
    icon=pack/"pack.png"
    try:
        with Image.open(icon) as im:
            im.verify()
        with Image.open(icon) as im:
            if im.format!="PNG": errors.append("pack.png must be PNG")
            if im.size!=(64,64): errors.append("pack.png must be 64x64")
    except Exception as exc: errors.append(f"corrupt pack.png: {exc}")
    assets=manifest.get("assets")
    if not isinstance(assets,list) or not assets: errors.append("manifest assets must be a non-empty list")
    else:
      seen=set()
      for entry in assets:
        if not isinstance(entry,dict):
            errors.append("invalid manifest entry"); continue
        rel=entry.get("path","")
        if not isinstance(rel,str) or not rel.startswith("assets/minecraft/") or "\\" in rel or ".." in Path(rel).parts or any(not ID_RE.fullmatch(part.lower()) for part in rel.split("/")):
            errors.append(f"invalid resource path {rel!r}"); continue
        if rel in seen: errors.append(f"duplicate manifest asset {rel}")
        seen.add(rel)
        if pack.name in {"RafayShhh-8x8-Bedwars-1.8.9", "RafayShhh-16x16-Bedwars-1.8.9", "RafayShhh-32x32-Bedwars-1.8.9"}:
          for field in ("id", "status", "source_definition", "provenance"):
            if not isinstance(entry.get(field), str) or not entry[field].strip():
              errors.append(f"manifest asset {rel} missing required {field}")
          source_ref=entry.get("source_definition", "").split("#",1)[0]
          if source_ref and not (ROOT/source_ref).is_file() and not source_ref.startswith("Existing "):
            errors.append(f"manifest source definition does not exist for {rel}: {source_ref}")
        if version=="1.8.9" and rel.startswith("assets/minecraft/textures/"):
          sub=rel.removeprefix("assets/minecraft/textures/")
          legacy_dirs={"blocks","items","gui","entity","environment","misc","map","combat"}
          if sub.split("/",1)[0] not in legacy_dirs and sub != "particle/particles.png" and not re.fullmatch(r"models/armor/(?:(?:chainmail|diamond|gold|iron|leather)_layer_[12]|leather_layer_[12]_overlay)\.png",sub):
            errors.append(f"non-legacy texture directory for 1.8.9: {rel}")
        target=pack/rel
        if not target.is_file(): errors.append(f"missing manifest asset {rel}"); continue
        if target.suffix.lower()==".png":
          try:
            with Image.open(target) as im: im.verify()
            with Image.open(target) as im:
              dims=entry.get("dimensions")
              if dims and dims != list(im.size): errors.append(f"manifest dimensions mismatch for {rel}: {dims} vs {list(im.size)}")
              if im.width<1 or im.height<1: errors.append(f"invalid dimensions for {rel}")
          except Exception as exc: errors.append(f"corrupt PNG {rel}: {exc}")
      if pack.name in {"RafayShhh-16x16-Bedwars-1.8.9", "RafayShhh-32x32-Bedwars-1.8.9"}:
        edition="16x16" if "16x16" in pack.name else "32x32"
        specs=json.loads((ROOT/f"Source/design-specs/{edition}/artwork.json").read_text())
        verified={entry["path"] for entry in specs}
        if seen != verified:
            errors.append(f"{edition} coverage differs from verified source inventory")
        permitted=set(verified)
        for spec in specs:
            path=spec["path"]
            try:
                with Image.open(pack/path) as im:
                    if list(im.size)!=spec["dimensions"]:
                        errors.append(f"incorrect native dimensions for {path}")
            except OSError as exc:
                errors.append(f"invalid native texture {path}: {exc}")
            if "metadata" in spec:
                permitted.add(path+".mcmeta")
                try:
                    if json.loads((pack/(path+".mcmeta")).read_text())!=spec["metadata"]:
                        errors.append(f"incorrect legacy metadata for {path}")
                except (ValueError,OSError) as exc:
                    errors.append(f"invalid metadata for {path}: {exc}")
        actual={file.relative_to(pack).as_posix() for file in (pack/"assets").rglob("*") if file.is_file()}
        errors.extend(f"unexpected distributed file {path}" for path in sorted(actual-permitted))
      if pack.name == "RafayShhh-8x8-Bedwars-1.8.9":
        permitted = seen | {path+".mcmeta" for path in seen if path.endswith("/items/compass.png")}
        specs=json.loads((ROOT/"Source/design-specs/8x8/competitive-atlases.json").read_text())
        gui_prefix="assets/minecraft/textures/gui/"
        gui_paths={"assets/minecraft/textures/"+key+".png" for key in specs if key.startswith("gui/")}
        errors.extend(f"unverified GUI atlas {path}" for path in sorted(seen)
                      if path.startswith(gui_prefix) and path not in gui_paths)
        for key,spec in specs.items():
            path="assets/minecraft/textures/"+key+".png"
            if path not in seen:
                continue
            if "metadata" in spec:
                sidecar=path+".mcmeta"
                permitted.add(sidecar)
                try:
                    data=json.loads((pack/sidecar).read_text())
                    if json.dumps(data,sort_keys=True)!=json.dumps(spec["metadata"],sort_keys=True):
                        errors.append(f"incorrect legacy metadata for {path}")
                except (ValueError,OSError) as exc:
                    errors.append(f"invalid metadata for {path}: {exc}")
            try:
                with Image.open(pack/path) as im:
                    if list(im.size)!=spec["dimensions"]:
                        errors.append(f"incorrect legacy dimensions for {path}")
            except OSError as exc:
                errors.append(f"invalid legacy atlas {path}: {exc}")
        actual = {file.relative_to(pack).as_posix() for file in (pack/"assets").rglob("*") if file.is_file()}
        errors.extend(f"unexpected distributed file {path}" for path in sorted(actual-permitted))
        if any(path.endswith("/items/compass.png") for path in seen) and permitted-actual:
            errors.append("incomplete distributed asset set")
    return errors
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("pack",nargs="?"); ap.add_argument("--all",action="store_true"); args=ap.parse_args()
    packs=sorted(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()) if args.all or not args.pack else [Path(args.pack)]
    failed=False
    for pack in packs:
      if not pack.is_dir(): print(f"FAIL {pack}: not a directory"); failed=True; continue
      errors=validate_pack(pack)
      if errors: failed=True; print(f"FAIL {pack.name}"); [print(f"  - {e}") for e in errors]
      else: print(f"OK   {pack.name}")
    return 1 if failed else 0
if __name__=="__main__": sys.exit(main())
