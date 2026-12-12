import json
from pathlib import Path
from shutil import copytree

from PIL import Image
import pytest

from Tools import gameplay_essentials as art
from Tools.texture_audit import measure
from Tools.validate import validate_pack


def test_phase4_parity_and_legacy_compass_frames(tmp_path, monkeypatch):
    pack = tmp_path / art.PACK.name
    copytree(art.PACK, pack)
    monkeypatch.setattr(art, "PACK", pack)
    art.generate(check=True)
    with Image.open(pack / "assets/minecraft/textures/items/compass.png") as image:
        assert image.size == (16, 512)
        assert image.getpixel((8, 12))[:3] == (239,100,91)
        assert image.getpixel((4, 8*16+8))[:3] == (239,100,91)
    path = pack / "assets/minecraft/textures/items/iron_hoe.png"
    path.write_bytes((path.with_name("gold_hoe.png")).read_bytes())
    with pytest.raises(ValueError, match="output differs"):
        art.generate(check=True)


def test_distributed_manifest_coverage(tmp_path):
    pack = tmp_path / art.PACK.name
    copytree(art.PACK, pack)
    (pack / "assets/notes.txt").write_text("fixture")
    assert any("unexpected distributed file" in e for e in validate_pack(pack))
    (pack / "assets/minecraft/textures/items/compass.png.mcmeta").unlink()
    assert "incomplete distributed asset set" in validate_pack(pack)


def test_gameplay_audit_excludes_brand_from_decoded_estimate():
    names = {p.relative_to(art.PACK).as_posix() for p in art.PACK.rglob("*") if p.is_file()}
    stats = measure(names, lambda n: (art.PACK/n).open("rb"))
    manifest = json.loads((art.PACK/"pack.manifest.json").read_text())
    assert stats["textures"] == len(manifest["assets"])
    assert stats["texels"] == sum(a["dimensions"][0]*a["dimensions"][1] for a in manifest["assets"])
    assert stats["rgba_bytes"] == 4*stats["texels"]
    phase4_names = {a["path"] for a in manifest["assets"] if "competitive-atlases.json#" not in a["source_definition"]}
    phase4 = measure(phase4_names, lambda n: (art.PACK/n).open("rb"))
    assert phase4["alpha"]["translucent"] == 16
