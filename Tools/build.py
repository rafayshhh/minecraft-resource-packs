"""Build deterministic, independently installable resource-pack ZIPs."""
import argparse, hashlib, json, sys, zipfile
from pathlib import Path
from Tools.validate import PACKS, validate_pack
INCLUDE={"pack.mcmeta","pack.png","assets"}
def build_pack(pack,outdir,check_only=False):
    errors=validate_pack(pack)
    if errors: raise ValueError(f"{pack.name}: " + "; ".join(errors))
    manifest=json.loads((pack/"pack.manifest.json").read_text(encoding="utf-8"))
    filename=manifest.get("distribution_filename",pack.name+".zip")
    if Path(filename).name!=filename or "\\" in filename or not filename.endswith(".zip"):
        raise ValueError("invalid distribution filename")
    target=outdir/filename
    files=[f for f in pack.rglob("*") if f.is_file() and (f.relative_to(pack).parts[0] in INCLUDE)]
    files.sort(key=lambda p:p.relative_to(pack).as_posix())
    if check_only: return target,files
    outdir.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(target,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as zf:
      for f in files:
        info=zipfile.ZipInfo(f.relative_to(pack).as_posix(),date_time=(2020,1,1,0,0,0))
        info.compress_type=zipfile.ZIP_DEFLATED; info.external_attr=0o100644<<16
        zf.writestr(info,f.read_bytes())
    with zipfile.ZipFile(target) as zf:
      bad=zf.testzip()
      if bad: raise ValueError(f"corrupt archive member: {bad}")
      names=zf.namelist()
      if len(names)!=len(set(names)): raise ValueError("duplicate archive paths")
      if not {"pack.mcmeta","pack.png"}.issubset(names) or not any(x.startswith("assets/") for x in names): raise ValueError("invalid archive root")
      if any(Path(x).parts[0]!=x.split("/")[0] for x in names): raise ValueError("invalid archive nesting")
      if any(Path(x).parts[0] not in INCLUDE for x in names): raise ValueError("unexpected development file in archive")
    digest=hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_suffix(".sha256").write_text(f"{digest}  {target.name}\n",encoding="ascii")
    return target,files
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("pack",nargs="?"); ap.add_argument("--all",action="store_true"); ap.add_argument("--output",default="Builds"); ap.add_argument("--check-only",action="store_true"); a=ap.parse_args()
    packs=sorted(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()) if a.all or not a.pack else [Path(a.pack)]
    try:
      for p in packs:
        target,files=build_pack(p,Path(a.output),a.check_only); print(f"OK   {p.name}: {len(files)} files"+(" (build plan)" if a.check_only else f" -> {target}"))
    except (ValueError,OSError,zipfile.BadZipFile) as exc: print(f"ERROR: {exc}",file=sys.stderr); return 1
    return 0
if __name__=="__main__": sys.exit(main())
