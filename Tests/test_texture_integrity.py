from PIL import Image
from Tools.validate import PACKS,validate_pack
from Tools.image_utils import nearest_preview
def test_all_sample_pngs_decode():
 for p in PACKS.iterdir():
  for f in p.rglob("*.png"):
   with Image.open(f) as im: im.verify()
def test_corrupted_png_rejected(tmp_path):
 from shutil import copytree
 src=min(PACKS.glob("*/pack.manifest.json")).parent; p=tmp_path/src.name; copytree(src,p); asset=p/"assets/minecraft/textures/items/diamond_sword.png"; asset.write_bytes(b"broken")
 assert any("corrupt PNG" in e for e in validate_pack(p))
def test_transparent_sprite_and_nearest_scaling():
 im=Image.new("RGBA",(2,2),(1,2,3,0)); im.putpixel((0,0),(4,5,6,255)); scaled=nearest_preview(im,3); assert scaled.size==(6,6) and scaled.getpixel((5,5))[3]==0 and scaled.getpixel((0,0))[3]==255
