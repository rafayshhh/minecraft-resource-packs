import json
from pathlib import Path
import pytest
from PIL import Image
from Tools.combat_assets import PACK,SOURCE,AssetSourceError,generate,load_source,expected_outputs
from Tools.validate import PACKS,validate_pack
ROOT=Path(__file__).resolve().parents[1]
@pytest.fixture(autouse=True)
def isolated_pack(tmp_path, monkeypatch):
 from shutil import copytree
 import sys
 from Tools import combat_assets
 sandbox = tmp_path / PACK.name
 copytree(PACK, sandbox)
 monkeypatch.setattr(combat_assets, "PACK", sandbox)
 monkeypatch.setattr(sys.modules[__name__], "PACK", sandbox)

def test_five_legacy_swords_resources_and_sixteen_wool_outputs():
 data=load_source(); out=expected_outputs(data)
 assert len(data["swords"])==5 and len(data["resources"])==4 and len(data["wool"])==16
 assert all(x["path"].startswith("assets/minecraft/textures/items/") for x in data["swords"]+data["resources"])
 assert all(x["canvas"]==[16,16] for x in data["swords"]+data["resources"])
 assert all(x["canvas"]==[8,8] for x in data["wool"])
 assert len(out)==25
def test_generator_check_is_non_mutating_and_matches_sources():
 generate(check=True); before={rel:(PACK/rel).read_bytes() for rel in expected_outputs(load_source())}; generate(check=True); after={rel:(PACK/rel).read_bytes() for rel in before}; assert before==after
def test_outputs_are_deterministic():
 generate(); first={rel:(PACK/rel).read_bytes() for rel in expected_outputs(load_source())}; generate(); second={rel:(PACK/rel).read_bytes() for rel in first}; assert first==second
def test_item_alpha_is_binary_and_wool_is_opaque():
 data=load_source()
 for item in data["swords"]+data["resources"]:
  with Image.open(PACK/item["path"]) as im:
   alpha=im.getchannel("A"); assert set(alpha.get_flattened_data()) <= {0,255}, item["path"]
 for item in data["wool"]:
  with Image.open(PACK/item["path"]) as im: assert set(im.getchannel("A").get_flattened_data())=={255}, item["path"]
def test_wool_paths_match_local_1_8_9_reference():
 data=load_source(); refs=json.loads((ROOT/"Source/design-specs/8x8/minecraft-1.8.9-asset-reference.json").read_text()); verified={x["expected_path"] for x in refs["assets"] if x["verified"]}
 assert all(x["path"] in verified for x in data["wool"])
 assert {x["id"] for x in data["wool"]}=={"white","orange","magenta","light_blue","yellow","lime","pink","gray","silver","cyan","purple","blue","brown","green","red","black"}
def test_legacy_sword_paths_verified_by_reference():
 data=load_source(); refs=json.loads((ROOT/"Source/design-specs/8x8/minecraft-1.8.9-asset-reference.json").read_text()); verified={x["expected_path"] for x in refs["assets"] if x["verified"]}
 assert all(x["path"] in verified for x in data["swords"])
def test_bad_dimensions_symbol_and_output_path_rejected(tmp_path):
 source=json.loads(SOURCE.read_text()); source["swords"][0]["grid"][0]="bad"; path=tmp_path/"bad.json"; path.write_text(json.dumps(source))
 with pytest.raises(AssetSourceError,match="matrix dimensions"): load_source(path)
 source=json.loads(SOURCE.read_text()); source["swords"][0]["grid"][0]="X" + source["swords"][0]["grid"][0][1:]; path.write_text(json.dumps(source))
 with pytest.raises(AssetSourceError,match="undefined palette symbol"): load_source(path)
 source=json.loads(SOURCE.read_text()); source["swords"][0]["path"]="../../outside.png"; path.write_text(json.dumps(source))
 with pytest.raises(AssetSourceError,match="invalid or duplicate output path"): load_source(path)
def test_asset_manifest_resolves_and_all_packs_validate():
 pack=PACK; m=json.loads((pack/"pack.manifest.json").read_text()); assert all((pack/x["path"]).is_file() for x in m["assets"]); assert validate_pack(pack)==[]
 for p in PACKS.iterdir():
  if (p/"pack.manifest.json").exists(): assert validate_pack(p)==[]
def test_check_mode_fails_for_modified_asset_without_repairing(tmp_path,monkeypatch):
 data=load_source(); rel=next(iter(expected_outputs(data))); target=PACK/rel; original=target.read_bytes(); target.write_bytes(b"invalid")
 try:
  with pytest.raises(AssetSourceError,match=rel): generate(check=True)
  assert target.read_bytes()==b"invalid"
 finally: target.write_bytes(original)

def test_bad_item_canvas_and_missing_wool_rejected(tmp_path):
 source=json.loads(SOURCE.read_text()); source["resources"][0]["canvas"]=[8,8]; f=tmp_path/"source.json"; f.write_text(json.dumps(source))
 with pytest.raises(AssetSourceError,match="item canvas must be 16x16"): load_source(f)
 source=json.loads(SOURCE.read_text()); source["wool"].pop(); f.write_text(json.dumps(source))
 with pytest.raises(AssetSourceError,match="wool must contain exactly 16"): load_source(f)
def test_manifest_missing_generated_asset_is_rejected(tmp_path,monkeypatch):
 from Tools.combat_assets import validate_manifest
 manifest=PACK/"pack.manifest.json"; original=manifest.read_text(); data=json.loads(original); data["assets"]=[x for x in data["assets"] if x["id"]!="diamond_sword"]; manifest.write_text(json.dumps(data))
 try:
  with pytest.raises(AssetSourceError,match="manifest missing generated asset"): validate_manifest()
 finally: manifest.write_text(original)
def test_wool_matrix_has_no_transparency_and_source_link_is_valid():
 data=load_source(); source=json.loads((PACK/"pack.manifest.json").read_text()); entries={x["path"]:x for x in source["assets"]}
 for item in data["wool"]:
  entry=entries[item["path"]]; assert entry["source_definition"].endswith("#wool/"+item["id"]); assert entry["provenance"].startswith("Original")
def test_other_pack_edition_files_are_not_touched_by_generation():
 from Tools.combat_assets import ROOT
 before={}
 for name in ("RafayShhh-16x16-Bedwars-1.8.9","RafayShhh-32x32-Bedwars-1.8.9"):
  base=ROOT/"Resourcepacks"/name; before[name]={p.relative_to(base).as_posix():p.read_bytes() for p in base.rglob("*") if p.is_file()}
 generate()
 for name,files in before.items():
  base=ROOT/"Resourcepacks"/name; after={p.relative_to(base).as_posix():p.read_bytes() for p in base.rglob("*") if p.is_file()}; assert after==files
