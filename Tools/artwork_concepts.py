"""Render editable 8x8 art concepts and comparison boards."""
import argparse, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from Tools.image_utils import parse_hex_color, render_pixel_matrix, nearest_preview, tile_preview
ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT/"Resourcepacks/RafayShhh-8x8-Bedwars-1.8.9"
SOURCE=ROOT/"Source/design-specs/8x8/concepts/concepts.json"
PALETTE=ROOT/"Source/palettes/rafayshhh_8x8_master.json"
OUT=ROOT/"Gallery/previews/8x8-concepts"
def load(): return json.loads(SOURCE.read_text(encoding="utf8")),json.loads(PALETTE.read_text(encoding="utf8"))
def color(hex_value): return (*parse_hex_color(hex_value),255)
def label(draw,xy,text,fill=(238,242,247,255)): draw.text(xy,text,fill=fill)
def wrap_text(text,limit):
 words=text.split(); lines=[]; line=""
 for word in words:
  candidate=(line+" "+word).strip()
  if len(candidate)>limit and line: lines.append(line); line=word
  else: line=candidate
 if line: lines.append(line)
 return lines
def card(title,image,subtitle=None,size=(210,190),scale=12):
 c=Image.new("RGBA",size,(23,27,34,255)); d=ImageDraw.Draw(c); label(d,(8,6),title[:25])
 enlarged=nearest_preview(image,scale); maxw,maxh=size[0]-20,size[1]-62
 factor=min(maxw/enlarged.width,maxh/enlarged.height,1); shown=enlarged.resize((max(1,int(enlarged.width*factor)),max(1,int(enlarged.height*factor))),Image.Resampling.NEAREST)
 c.alpha_composite(shown,((size[0]-shown.width)//2,28))
 if subtitle:
  lines=wrap_text(subtitle,max(20,size[0]//6))[:2]
  for i,line in enumerate(lines): label(d,(8,size[1]-29+i*10),line[:size[0]//5],(168,178,193,255))
 return c
def save_sheet(name,cards,cols=3):
 w,h=cards[0].size; rows=(len(cards)+cols-1)//cols; sheet=Image.new("RGBA",(cols*w,rows*h),(17,20,27,255))
 for i,c in enumerate(cards): sheet.alpha_composite(c,((i%cols)*w,(i//cols)*h))
 path=OUT/(name+".png"); path.parent.mkdir(parents=True,exist_ok=True); sheet.convert("RGB").save(path,optimize=False); return path
def concept_image(item): return render_pixel_matrix(item["grid"],item["palette"])
def make_icon(spec):
 im=Image.new("RGBA",(16,16),(0,0,0,0)); d=ImageDraw.Draw(im)
 if spec["name"]=="sword_wool":
  d.rectangle((1,9,7,15),fill=color('#E98435')); d.rectangle((2,10,6,14),fill=color('#B85B2B')); d.line((3,12,11,4),fill=color('#171B22'),width=3); d.line((3,11,11,3),fill=color('#22D3EE'),width=2); d.point((11,3),fill=color('#CFFAFE')); d.line((6,8,9,11),fill=color('#171B22'),width=2)
 elif spec["name"]=="bed_emblem":
  d.rectangle((2,9,13,13),fill=color('#D84848')); d.rectangle((3,7,6,10),fill=color('#F1F5F9')); d.rectangle((2,13,4,15),fill=color('#171B22')); d.rectangle((11,13,13,15),fill=color('#171B22')); d.polygon([(10,1),(11,4),(14,4),(12,6),(13,9),(10,7),(7,9),(8,6),(6,4),(9,4)],fill=color('#22D3EE'))
 else:
  d.rounded_rectangle((1,1,14,14),radius=2,fill=color('#303844'),outline=color('#22D3EE'),width=1); d.rectangle((4,4,6,12),fill=color('#F1F5F9')); d.rectangle((6,4,10,6),fill=color('#22D3EE')); d.rectangle((9,6,10,8),fill=color('#22D3EE')); d.rectangle((6,7,10,8),fill=color('#22D3EE')); d.rectangle((8,9,10,10),fill=color('#F1F5F9')); d.rectangle((10,10,12,12),fill=color('#F1F5F9'))
 return im
def palette_sheet(pal):
 mats=[(k,v) for k,v in pal.items() if isinstance(v,dict) and k!='wool']; w=180; h=106; sheet=Image.new('RGBA',(w*3,h*((len(mats)+2)//3)),(23,27,34,255)); d=ImageDraw.Draw(sheet)
 for i,(name,ramp) in enumerate(mats):
  x=(i%3)*w; y=(i//3)*h; label(d,(x+8,y+6),name.replace('_',' ').title()); vals=list(ramp.items()); cell=26
  for j,(step,hx) in enumerate(vals): d.rectangle((x+8+j*32,y+29,x+37+j*32,y+57),fill=color(hx)); label(d,(x+8+j*32,y+64),step[:5],(190,199,210,255))
  label(d,(x+8,y+82),' → '.join(v for _,v in vals[:2]),(156,168,184,255))
 path=OUT/'material-color-ramps.png'; path.parent.mkdir(parents=True,exist_ok=True); sheet.convert('RGB').save(path,optimize=False); return path
def wool_sheets(pal):
 names=list(pal['wool']); colors={n:pal['wool'][n]['base'] for n in names}; w,h=210,148; compare=Image.new('RGBA',(w*4,h*4),(23,27,34,255)); tiles=Image.new('RGBA',(w*4,h*4),(23,27,34,255)); d=ImageDraw.Draw(compare); td=ImageDraw.Draw(tiles)
 for i,n in enumerate(names):
  x=(i%4)*w; y=(i//4)*h; base=colors[n]; shadow=pal['wool'][n]['shadow']; label(d,(x+8,y+6),f'{n}  {base}')
  sq=Image.new('RGBA',(16,16),color(base)); sq.putpixel((0,0),color(shadow)); sq.putpixel((15,15),color(shadow)); compare.alpha_composite(nearest_preview(sq,4),(x+8,y+30))
  surface=Image.new('RGBA',(8,8),color(base)); surface.putpixel((0,0),color(shadow)); surface.putpixel((1,0),color(shadow)); repeated=tile_preview(surface,4,3,4,0); tiles.alpha_composite(repeated,(x+8,y+30)); label(td,(x+8,y+104),f'{n}: repeated 4x3',(170,180,195,255))
  label(d,(x+8,y+104),f'shadow {shadow}',(170,180,195,255))
 for name,img in [('wool-team-colors',compare),('wool-tiled-surfaces',tiles)]: img.convert('RGB').save(OUT/(name+'.png'),optimize=False)
 return OUT/'wool-team-colors.png',OUT/'wool-tiled-surfaces.png'
def icons_sheet(specs):
 cards=[]
 for s in specs: cards.append(card(s['name'].replace('_',' ').title(),make_icon(s),s['description'],(190,190),8))
 return save_sheet('pack-icon-concepts',cards,3)
def overall_board(data,pal):
 concepts=data["concepts"]
 chosen=[]
 chosen.extend(("swords",item) for item in concepts["swords"])
 chosen.extend(("wool",next(x for x in concepts["wool"] if x["name"]==name)) for name in ("red_clean","red_woven","blue_clean","white_border"))
 chosen.extend(("resources",item) for item in concepts["resources"])
 chosen.extend(("end stone",item) for item in concepts["end_stone"])
 chosen.extend(("obsidian",item) for item in concepts["obsidian"])
 cards=[card(item["name"].replace("_"," ").title(),concept_image(item),group,(210,190),9) for group,item in chosen]
 cards.extend(card(spec["name"].replace("_"," ").title(),make_icon(spec),spec["description"],(210,190),7) for spec in data["icon_concepts"])
 return save_sheet("8x8-visual-identity-board",cards,5)

def generate():
 data,pal=load(); OUT.mkdir(parents=True,exist_ok=True); saved=[]
 saved.append(palette_sheet(pal)); saved.extend(wool_sheets(pal)); saved.append(icons_sheet(data['icon_concepts']))
 for group,items in data['concepts'].items():
  if group=='wool':
   items=items  # all 16 teams × 3 pattern concepts
  cards=[card(item['name'].replace('_',' ').title(),concept_image(item),item['notes'],(210,190),12 if len(item['grid'])==8 else 8) for item in items]
  path=save_sheet(group+'-concepts',cards,3); saved.append(path)
 saved.append(overall_board(data,pal))
 return saved
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--all',action='store_true',help='render all 8x8 concept sheets'); ap.parse_args()
 for p in generate(): print(p.relative_to(ROOT))
if __name__=='__main__': main()
