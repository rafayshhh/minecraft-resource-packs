import json
from pathlib import Path
import pytest
from PIL import Image
from Tools.image_utils import parse_hex_color, render_pixel_matrix, save_pixel_matrix, nearest_preview, tile_preview, validate_palette
ROOT=Path(__file__).resolve().parents[1]
def test_palette_json_colors_are_valid():
 palette=json.loads((ROOT/"Source/palettes/rafayshhh_8x8_master.json").read_text()); assert len(palette["wool"])==16
 def walk(value):
  if isinstance(value,dict):
   for item in value.values(): walk(item)
  elif isinstance(value,str) and value.startswith("#"): parse_hex_color(value)
 walk(palette)
def test_pixel_matrix_rejects_bad_dimensions_and_symbols():
 with pytest.raises(ValueError,match="equal non-zero width"): render_pixel_matrix(["AB","A"],{"A":"#000000","B":"#FFFFFF"})
 with pytest.raises(ValueError,match="undefined palette symbol"): render_pixel_matrix(["AX"],{"A":"#000000"})
def test_palette_rejects_invalid_colors():
 with pytest.raises(ValueError): validate_palette({"A":"#xyzxyz"})
def test_matrix_render_dimensions_alpha_and_determinism(tmp_path):
 rows=["A.",".B"]; palette={"A":"#22D3EE","B":"#171B22"}; a=tmp_path/"a.png"; b=tmp_path/"b.png"
 save_pixel_matrix(rows,palette,a); save_pixel_matrix(rows,palette,b); assert a.read_bytes()==b.read_bytes()
 im=Image.open(a); assert im.size==(2,2) and im.mode=="RGBA" and im.getpixel((1,0))[3]==0 and im.getpixel((0,0))==(34,211,238,255)
def test_nearest_preview_and_tiling_preserve_hard_edges():
 im=render_pixel_matrix(["AB"],{"A":"#000000","B":"#FFFFFF"}); enlarged=nearest_preview(im,4); assert enlarged.size==(8,4); assert enlarged.getpixel((3,0))==(0,0,0,255) and enlarged.getpixel((4,0))==(255,255,255,255)
 tiled=tile_preview(im,2,2,2,0); assert tiled.size==(8,4) and tiled.getpixel((0,0))==tiled.getpixel((4,0))
def test_concept_source_matrices_are_valid():
 src=json.loads((ROOT/"Source/design-specs/8x8/concepts/concepts.json").read_text())
 for group,items in src["concepts"].items():
  for item in items:
   image=render_pixel_matrix(item["grid"],item["palette"]); assert image.size==(8,8), (group,item["name"])
