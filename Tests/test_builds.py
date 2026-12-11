import zipfile
from pathlib import Path
from Tools.build import build_pack
from Tools.validate import PACKS
def test_archive_root_and_reproducibility(tmp_path):
 for p in PACKS.iterdir():
  if not p.is_dir(): continue
  a,_=build_pack(p,tmp_path); first=a.read_bytes(); b,_=build_pack(p,tmp_path); assert first==b.read_bytes()
  with zipfile.ZipFile(a) as z:
   names=z.namelist(); assert "pack.mcmeta" in names and "pack.png" in names and any(x.startswith("assets/") for x in names); assert all(x.split("/")[0] in {"pack.mcmeta","pack.png","assets"} for x in names); assert z.testzip() is None
def test_development_files_excluded(tmp_path):
 p=next(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()); a,_=build_pack(p,tmp_path)
 with zipfile.ZipFile(a) as z: assert not any("manifest" in x.lower() or x.endswith("README.md") for x in z.namelist())
