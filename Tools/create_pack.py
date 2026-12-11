"""Scaffold a new version-scoped resource pack without overwriting files."""
import argparse,json,re,sys
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
FORMATS={"1.8.9":1}
def create(name,version,resolution,replace=False):
 if version not in FORMATS: raise ValueError(f"No verified pack format mapping for {version}; add one after checking official version details")
 if resolution not in {8,16,32,64,128}: raise ValueError("resolution must be one of 8, 16, 32, 64, 128")
 slug=re.sub(r"[^a-z0-9]+","-",f"{name}-{version}".lower()).strip("-"); dest=ROOT/"Resourcepacks"/slug
 if dest.exists(): raise FileExistsError(dest)
 desc=f"{name} | Minecraft {version}"; (dest/"assets").mkdir(parents=True)
 (dest/"pack.mcmeta").write_text(json.dumps({"pack":{"pack_format":FORMATS[version],"description":desc}},indent=2)+"\n",encoding="utf8")
 icon=Image.new("RGBA",(64,64),(20,24,36,255)); d=ImageDraw.Draw(icon); d.rounded_rectangle((5,5,58,58),radius=8,outline=(90,200,255,255),width=3); d.text((16,22),"RS",fill=(235,245,255,255)); icon.save(dest/"pack.png")
 manifest={"schema_version":1,"id":slug,"name":name,"minecraft_version":version,"pack_format":FORMATS[version],"nominal_resolution":resolution,"status":"development","assets":[]}; (dest/"pack.manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf8")
 (dest/"README.md").write_text(f"# {name}\n\nMinecraft Java {version}; nominal resolution {resolution}x{resolution}. Status: development scaffold.\n")
 return dest
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--name",required=True); ap.add_argument("--version",required=True); ap.add_argument("--resolution",required=True,type=int); a=ap.parse_args()
 try: print(create(a.name,a.version,a.resolution))
 except (ValueError,FileExistsError,OSError) as e: print(f"ERROR: {e}",file=sys.stderr); return 1
 return 0
if __name__=="__main__": sys.exit(main())
