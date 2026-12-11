"""Generate selected original 8x8 Bedwars defense blocks."""
import argparse,io,json,sys,zipfile
from pathlib import Path
from Tools.image_utils import render_pixel_matrix
ROOT=Path(__file__).resolve().parents[1]; SOURCE=ROOT/"Source/design-specs/8x8/block-assets.json"; PACK=ROOT/"Resourcepacks/RafayShhh-8x8-Bedwars-1.8.9"
def generate(check=False):
 data=json.loads(SOURCE.read_text(encoding="utf8")); assert data["minecraft_version"]=="1.8.9"
 jar=Path.home()/"AppData/Roaming/.minecraft/versions/1.8.9/1.8.9.jar"
 with zipfile.ZipFile(jar) as z: verified=set(z.namelist())
 for item in data["blocks"]:
  rel=item["path"]
  if rel not in verified: raise ValueError(f"unverified 1.8.9 path: {rel}")
  if rel != f"assets/minecraft/textures/blocks/{item['id']}.png": raise ValueError(f"invalid output path: {rel}")
  image=render_pixel_matrix(item["grid"],item["palette"]); image.load()
  if image.size!=(8,8): raise ValueError(f"wrong dimensions: {rel}")
  target=PACK/rel
  if check:
   from PIL import Image
   with Image.open(target) as current: current.load(); same=current.mode=="RGBA" and current.size==image.size and current.tobytes()==image.tobytes()
   if not same: raise ValueError(f"output differs: {rel}")
  else:
   target.parent.mkdir(parents=True,exist_ok=True); image.save(target,format="PNG",compress_level=9)
 return len(data["blocks"])
def main():
 a=argparse.ArgumentParser(); a.add_argument("--check",action="store_true"); opts=a.parse_args()
 try: print(("Verified" if opts.check else "Generated"),generate(opts.check),"blocks")
 except Exception as exc: print(f"ERROR: {exc}",file=sys.stderr); return 1
 return 0
if __name__=="__main__": sys.exit(main())
