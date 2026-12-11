import json
from Tools.validate import validate_pack,PACKS
def test_all_pack_metadata_valid():
 for pack in PACKS.iterdir():
  if pack.is_dir(): assert validate_pack(pack)==[]
def test_invalid_json_rejected(tmp_path):
 from shutil import copytree
 src=next(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()); p=tmp_path/src.name; copytree(src,p); (p/"pack.mcmeta").write_text("{")
 assert any("invalid JSON" in e for e in validate_pack(p))
def test_wrong_pack_format_rejected(tmp_path):
 from shutil import copytree
 src=next(p for p in PACKS.iterdir() if p.is_dir() and (p/"pack.manifest.json").exists()); p=tmp_path/src.name; copytree(src,p); meta=json.loads((p/"pack.mcmeta").read_text()); meta["pack"]["pack_format"]=99; (p/"pack.mcmeta").write_text(json.dumps(meta))
 assert any("pack_format must be 1" in e for e in validate_pack(p))

