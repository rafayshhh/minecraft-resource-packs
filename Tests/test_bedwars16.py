"""Native art, animation contracts and standalone distribution regression checks."""
import json
from shutil import copytree
from PIL import Image
import pytest
from Tools import bedwars16 as art
from Tools.validate import validate_pack
from Tools.build import build_pack


def test_16_source_parity_and_coverage():
    art.generate(check=True)
    previous=json.loads((art.ROOT/'Resourcepacks/RafayShhh-8x8-Bedwars-1.8.9/pack.manifest.json').read_text())
    assert {e['path'] for e in previous['assets']}=={e['path'] for e in json.loads(art.SOURCE.read_text())}


def test_16_ordinary_art_is_native_not_doubled():
    for path,im in art.outputs().items():
        if im.size!=(16,16):continue
        # At least one adjacent texel within a 2x2 block differs: no doubled 8px bitmap.
        assert any(len({im.getpixel((x+dx,y+dy)) for dx in (0,1) for dy in (0,1)})>1
                   for x in range(0,16,2) for y in range(0,16,2)) or len(im.getcolors() or [])==1
        assert not im.info


def test_16_fire_visibility_and_animation_contract():
    for layer in (0,1):
        im=art.bedwars16_effects.fire(layer)
        frames=[im.crop((0,t*16,16,t*16+16)) for t in range(32)]
        assert len({f.tobytes() for f in frames})>=24
        assert all(f.getbbox()[1]>=5 and f.getchannel('A').crop((0,15,16,16)).getextrema()==(255,255) for f in frames)
    for spec in json.loads(art.SOURCE.read_text()):
        if 'metadata' not in spec:continue
        animation=spec['metadata'].get('animation',{})
        count=spec['dimensions'][1]//spec['dimensions'][0]
        for frame in animation.get('frames',[]):
            assert 0<=(frame if isinstance(frame,int) else frame['index'])<count


@pytest.mark.parametrize('defect',['timing','extra','dimensions'])
def test_16_validator_rejects_invalid_payload(tmp_path,defect):
    pack=tmp_path/art.PACK.name;copytree(art.PACK,pack)
    if defect=='timing':
        (pack/(art.PREFIX+'blocks/fire_layer_1.png.mcmeta')).write_text('{"animation":{"frametime":99}}')
    elif defect=='extra':
        (pack/(art.PREFIX+'items/unverified.txt')).write_text('test')
    else:Image.new('RGBA',(8,8)).save(pack/(art.PREFIX+'items/diamond_sword.png'))
    assert validate_pack(pack)


def test_16_standalone_deterministic_zip(tmp_path):
    import zipfile
    first,_=build_pack(art.PACK,tmp_path/'a');second,_=build_pack(art.PACK,tmp_path/'b')
    assert first.read_bytes()==second.read_bytes()
    with zipfile.ZipFile(first) as z:
        assert len([n for n in z.namelist() if n.startswith('assets/') and n.endswith('.png')])==233
        for name in z.namelist():assert z.read(name)==(art.PACK/name).read_bytes()
