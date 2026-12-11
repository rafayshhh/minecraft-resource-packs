"""Generate deterministic nearest-neighbor contact sheets from manifest artwork."""
import argparse,json
from pathlib import Path
from PIL import Image,ImageDraw
from Tools.image_utils import open_rgba,nearest_preview
from Tools.validate import PACKS
def generate(pack,outdir):
 manifest=json.loads((pack/"pack.manifest.json").read_text(encoding="utf8")); tiles=[]
 for item in manifest["assets"]:
  path=pack/item["path"]
  if path.suffix.lower()!=".png": continue
  im=open_rgba(path); scale=max(1,128//max(im.size)); preview=nearest_preview(im,scale)
  canvas=Image.new("RGBA",(180,176),(23,26,38,255)); d=ImageDraw.Draw(canvas); canvas.alpha_composite(preview,((180-preview.width)//2,16))
  d.text((8,144),path.name,fill=(245,245,245,255)); d.text((8,158),f"{im.width}x{im.height}",fill=(165,175,195,255)); tiles.append(canvas.convert("RGB"))
 icon=open_rgba(pack/"pack.png"); tiles.insert(0,Image.new("RGB",(180,176),(23,26,38))); tiles[0].paste(icon.resize((96,96),Image.Resampling.NEAREST).convert("RGB"),(42,20)); ImageDraw.Draw(tiles[0]).text((8,140),pack.name[:26],fill="white")
 sheet=Image.new("RGB",(180*len(tiles),176),(12,14,22))
 for i,t in enumerate(tiles): sheet.paste(t,(i*180,0))
 outdir.mkdir(parents=True,exist_ok=True); path=outdir/(pack.name+".png"); sheet.save(path,optimize=True); return path
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("pack",nargs="?"); ap.add_argument("--all",action="store_true"); a=ap.parse_args(); packs=sorted(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()) if a.all or not a.pack else [Path(a.pack)]
 for p in packs: print(generate(p,PACKS.parent/"Gallery/previews"))
if __name__=="__main__": main()


