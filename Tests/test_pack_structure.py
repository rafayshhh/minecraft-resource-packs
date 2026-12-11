from Tools.validate import validate_pack,PACKS
def test_required_files_exist():
 for p in PACKS.iterdir():
  if p.is_dir(): assert validate_pack(p)==[]
def test_missing_icon_rejected(tmp_path):
 from shutil import copytree
 src=next(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()); p=tmp_path/src.name; copytree(src,p); (p/"pack.png").unlink()
 assert any("missing required pack.png" in e for e in validate_pack(p))
def test_invalid_resource_path_rejected(tmp_path):
 import json
 from shutil import copytree
 src=next(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()); p=tmp_path/src.name; copytree(src,p); m=json.loads((p/"pack.manifest.json").read_text()); m["assets"][0]["path"]="assets/minecraft/textures/block/wool.png"; (p/"pack.manifest.json").write_text(json.dumps(m))
 assert any("non-legacy texture directory" in e for e in validate_pack(p))


