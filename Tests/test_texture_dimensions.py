import json
from PIL import Image
from Tools.validate import PACKS,validate_pack
def test_nominal_wool_dimensions():
 for p in PACKS.iterdir():
  if not p.is_dir() or not (p/"pack.manifest.json").exists(): continue
  m=json.loads((p/"pack.manifest.json").read_text()); n=m["nominal_resolution"]; block=next(a for a in m["assets"] if a["path"].endswith("wool_colored_white.png")); im=Image.open(p/block["path"]); assert im.size==(n,n)
def test_manifest_dimension_mismatch_rejected(tmp_path):
 from shutil import copytree
 src=next(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()); p=tmp_path/src.name; copytree(src,p); m=json.loads((p/"pack.manifest.json").read_text()); m["assets"][0]["dimensions"]=[1,1]; (p/"pack.manifest.json").write_text(json.dumps(m))
 assert any("manifest dimensions mismatch" in e for e in validate_pack(p))
