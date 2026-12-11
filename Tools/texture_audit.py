"""Report manifest textures, dimensions, alpha, and legacy path status."""
import argparse,json
from pathlib import Path
from Tools.image_utils import inspect_image
from Tools.validate import PACKS
def audit(pack):
 m=json.loads((pack/"pack.manifest.json").read_text(encoding="utf8")); rows=[]
 for item in m["assets"]:
  path=pack/item["path"]
  if path.suffix.lower()==".png": rows.append((item["path"],inspect_image(path)))
 return rows
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("pack",nargs="?"); ap.add_argument("--all",action="store_true"); a=ap.parse_args(); packs=sorted(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()) if a.all or not a.pack else [Path(a.pack)]
 for p in packs:
  print(p.name)
  for path,info in audit(p): print(f"  {info['size'][0]}x{info['size'][1]} {info['mode']} alpha={info['has_alpha']} {path}")
if __name__=="__main__": main()
