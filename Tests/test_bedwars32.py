"""Native32 source, immutable legacy layouts and standalone packaging contracts."""
import json
from pathlib import Path
from shutil import copytree
from PIL import Image
import pytest
from Tools import bedwars32 as art
from Tools.validate import validate_pack
from Tools.build import build_pack


def test_32_source_and_complete_coverage():
    art.generate(check=True)
    reference=json.loads((art.ROOT/'Source/design-specs/16x16/artwork.json').read_text())
    assert {e['path'] for e in reference}=={e['path'] for e in json.loads(art.SOURCE.read_text())}
    assert len(reference)==233


def test_32_native_detail_and_legacy_dimensions():
    reference={e['path']:e for e in json.loads((art.ROOT/'Source/design-specs/16x16/artwork.json').read_text())}
    for path,im in art.outputs().items():
        if path=='pack.png':continue
        old=reference[path]['dimensions']
        if old==[16,16]:
            assert im.size==(32,32)
            assert any(len({im.getpixel((x+dx,y+dy)) for dx in (0,1) for dy in (0,1)})>1 for x in range(0,32,2) for y in range(0,32,2))
        elif path.endswith('/compass.png') or any(name in path for name in ('fire_layer','water_still','water_flow','lava_still','lava_flow')):
            assert list(im.size)==[n*2 for n in old]
        else:assert list(im.size)==old


def test_32_integer_flames_and_legacy_animation_timing():
    from Tools.bedwars32_effects import fire
    reference={e['path']:e.get('metadata') for e in json.loads((art.ROOT/'Source/design-specs/16x16/artwork.json').read_text())}
    for entry in json.loads(art.SOURCE.read_text()):assert entry.get('metadata')==reference[entry['path']]
    heights=json.loads((art.SOURCE.parent/'fire-heights.json').read_text())
    for layer in (0,1):
        assert len(heights[str(layer)])==32
        assert all(len(row)==32 and all(type(n) is int and 3<=n<=21 for n in row) for row in heights[str(layer)])
        strip=fire(layer);frames=[strip.crop((0,t*32,32,t*32+32)) for t in range(32)]
        assert len({f.tobytes() for f in frames})==32
        assert all(f.getbbox()[1]>=11 and f.getchannel('A').crop((0,31,32,32)).getextrema()==(255,255) for f in frames)


@pytest.mark.parametrize('defect',['metadata','extra','dimensions'])
def test_32_rejects_invalid_payload(tmp_path,defect):
    pack=tmp_path/art.PACK.name;copytree(art.PACK,pack)
    if defect=='metadata':(pack/(art.PREFIX+'blocks/fire_layer_1.png.mcmeta')).write_text('{"animation":{"frametime":9}}')
    elif defect=='extra':(pack/(art.PREFIX+'items/unverified.png')).write_bytes(b'invalid')
    else:Image.new('RGBA',(16,16)).save(pack/(art.PREFIX+'items/diamond_sword.png'))
    assert validate_pack(pack)


def test_32_deterministic_independent_distribution(tmp_path):
    import zipfile
    first,_=build_pack(art.PACK,tmp_path/'first');second,_=build_pack(art.PACK,tmp_path/'second')
    assert first.read_bytes()==second.read_bytes()
    with zipfile.ZipFile(first) as archive:
        assert len([n for n in archive.namelist() if n.startswith('assets/') and n.endswith('.png')])==233
        assert 'pack.manifest.json' not in archive.namelist() and 'README.md' not in archive.namelist()
        for name in archive.namelist():assert archive.read(name)==(art.PACK/name).read_bytes()
