import json
from shutil import copytree
from PIL import Image
from Tools import phase5_art as art
from Tools.validate import validate_pack


def test_phase5_source_parity():
    art.generate(check=True)


def test_inventory_label_and_chest_slot_centres():
    inventory=art.gui.container("inventory")
    assert inventory.getpixel((86,16))==inventory.getpixel((127,23))==art.fx.rgb("#cfdae3")
    atlas=art.gui.container("generic_54")
    ink=art.fx.rgb(art.gui.INK)
    for rows in range(1,7):
        split=17+rows*18
        screen=Image.new("RGBA",(176,split+96))
        screen.paste(atlas.crop((0,0,176,split)),(0,0))
        screen.paste(atlas.crop((0,126,176,222)),(0,split))
        # Chest title starts at (8,6). Exercise the full 163-pixel light backing.
        for title_y in (6, split+4):
            title=screen.crop((8,title_y,171,title_y+8))
            assert title.getcolors()==[(163*8,art.fx.rgb("#cfdae3"))]
        starts=[18+18*i for i in range(rows)]+[split+y for y in (14,32,50,72)]
        for y in starts:
            for col in range(9):
                x=8+18*col
                assert screen.crop((x,y,x+16,y+16)).getcolors()==[(256,ink)]


def test_fire_visibility_and_timing():
    specs=json.loads(art.SPEC.read_text())
    for layer in range(2):
        strip=art.fx.fire(layer)
        frames=[strip.crop((0,i*8,8,i*8+8)) for i in range(32)]
        assert len({frame.tobytes() for frame in frames})>12
        for frame in frames:
            assert frame.getbbox()[1]>=2
            assert frame.getchannel("A").crop((0,7,8,8)).getextrema()==(255,255)
        animation=specs[f"blocks/fire_layer_{layer}"]["metadata"]["animation"]
        assert animation.get("frames",list(range(32)))==[(i+(16 if layer==0 else 0))%32 for i in range(32)]


def test_validator_rejects_changed_animation_and_unknown_particle(tmp_path):
    pack=tmp_path/art.PACK.name
    copytree(art.PACK,pack)
    (pack/(art.PREFIX+"blocks/fire_layer_1.png.mcmeta")).write_text('{"animation":{"frametime":2}}')
    path=pack/"pack.manifest.json"
    manifest=json.loads(path.read_text())
    source=next(e for e in manifest["assets"] if e["path"].endswith("/particles.png"))
    bad=art.PREFIX+"particle/unverified.png"
    (pack/bad).write_bytes((pack/source["path"]).read_bytes())
    manifest["assets"].append(dict(source,path=bad))
    path.write_text(json.dumps(manifest))
    errors=validate_pack(pack)
    assert any("incorrect legacy metadata" in e for e in errors)
    assert any("non-legacy texture directory" in e and bad in e for e in errors)
