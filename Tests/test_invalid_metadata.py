import json
from shutil import copytree
from Tools.validate import PACKS,validate_pack
def test_missing_pack_metadata_rejected(tmp_path):
 src=min(PACKS.glob("*/pack.manifest.json")).parent; p=tmp_path/src.name; copytree(src,p); (p/"pack.mcmeta").unlink(); assert any("missing required pack.mcmeta" in e for e in validate_pack(p))
def test_manifest_disagreement_rejected(tmp_path):
 src=min(PACKS.glob("*/pack.manifest.json")).parent; p=tmp_path/src.name; copytree(src,p); m=json.loads((p/"pack.manifest.json").read_text()); m["pack_format"]=2; (p/"pack.manifest.json").write_text(json.dumps(m)); assert any("manifest pack_format disagrees" in e for e in validate_pack(p))
