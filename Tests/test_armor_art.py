from PIL import Image
from Tools.armor_art import textures
from Tools.combat_assets import PACK


def test_armor_uv_sizes_and_parity():
    images = textures()
    assert len(images) == 36
    for path, expected in images.items():
        assert expected.size == ((64,32) if "/models/" in path else (16,16))
        with Image.open(PACK/path) as actual:
            assert actual.mode == "RGBA" and actual.tobytes() == expected.tobytes()
        assert set(expected.getchannel("A").tobytes()) == {0,255}


def test_leather_tint_planes_align():
    images = textures()
    for path, trim in images.items():
        if "_overlay" not in path:
            continue
        base = images[path.replace("_overlay","")]
        assert base.getchannel("R").tobytes() == base.getchannel("G").tobytes() == base.getchannel("B").tobytes()
        assert all(not a or base.getpixel((x,y))[3] for y in range(trim.height)
                   for x in range(trim.width) for a in [trim.getpixel((x,y))[3]])
        assert 0 < sum(trim.getchannel("A").tobytes()) < sum(base.getchannel("A").tobytes())/2
