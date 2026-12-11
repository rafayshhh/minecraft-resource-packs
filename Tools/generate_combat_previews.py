"""Generate review previews for Phase 2 assets; these are not gameplay captures."""
import json
from pathlib import Path
from PIL import Image,ImageDraw
from Tools.combat_assets import SOURCE,PACK,load_source,compose
from Tools.image_utils import nearest_preview,tile_preview,parse_hex_color
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"Gallery/previews/8x8-phase-2"
BG={"charcoal":"#171B22","light-gray":"#AEB4B9","white-wool":"#E9E8DD","blue-wool":"#456FD0","red-wool":"#D84848","end-stone":"#CBBE7C","obsidian":"#302548","scene-sky":"#628FA8"}
MATERIALS={"wood":"#A86D3B","stone":"#737D89","iron":"#94A3B8","gold":"#EAB308","diamond":"#22D3EE"}
def rgba(h): return (*parse_hex_color(h),255)
def text(draw,xy,s,fill=(239,243,248,255)): draw.text(xy,s,fill=fill)
def card(label,sprite,bg,size=(154,142),scale=5,caption=None):
 im=Image.new("RGBA",size,rgba(bg)); d=ImageDraw.Draw(im); text(d,(6,5),label[:21]); enlarged=nearest_preview(sprite,scale); x=(size[0]-enlarged.width)//2; y=27+(size[1]-34-enlarged.height)//2; im.alpha_composite(enlarged,(x,y))
 if caption: text(d,(6,size[1]-13),caption[:23],(185,194,207,255))
 return im
def sheet(name,cards,cols=5,gap=5,background=(20,23,30,255)):
 if not cards: raise ValueError('preview needs at least one card')
 w,h=cards[0].size; rows=(len(cards)+cols-1)//cols; out=Image.new('RGBA',(cols*w+(cols-1)*gap,rows*h+(rows-1)*gap),background)
 for i,c in enumerate(cards): out.alpha_composite(c,((i%cols)*(w+gap),(i//cols)*(h+gap)))
 path=OUT/name; path.parent.mkdir(parents=True,exist_ok=True); out.convert('RGB').save(path,optimize=False); return path
def build():
 src=load_source(); swords=src['swords']; outputs=[]
 # matching five-up family on neutral field
 family=[card(x['id'].replace('_',' ').title(),compose(x),'#222832',(154,142),5,x['id']) for x in swords]; outputs.append(sheet('sword-family.png',family))
 # monochrome silhouette comparison, black blade + pale handle against neutral
 sil=[]
 for x in swords:
  im=compose(x); pix=im.load()
  for y in range(im.height):
   for xx in range(im.width):
    if pix[xx,y][3]: pix[xx,y]=(17,20,27,255) if y<9 else ((119,130,145,255) if y==9 else (241,245,249,255))
  sil.append(card(x['id'].replace('_',' ').title(),im,'#8E9AA8',(210,190),8,'dark blade / mid guard / light grip'))
 outputs.append(sheet('sword-silhouettes.png',sil))
 # material palette study: same shapes as sprite, on one neutral canvas
 mat=[]
 for x in swords: mat.append(card(x['id'].replace('_',' ').title(),compose(x),'#303844',(154,142),5,x['notes'][:22]))
 outputs.append(sheet('sword-material-comparison.png',mat))
 # five swords × eight backgrounds, fixed scale and canvas
 contrast=[]
 for bg,bghex in BG.items():
  for x in swords: contrast.append(card(x['id'].replace('_',' ').title(),compose(x),bghex,(142,126),4,bg))
 outputs.append(sheet('sword-background-contrast.png',contrast,5,4))
 # Wool samples generated output and seamless tile previews
 wool=[]; tile=[]
 for x in src['wool']:
  with Image.open(PACK/x['path']) as im: sprite=im.convert('RGBA')
  wool.append(card(x['id'].replace('_',' ').title(),sprite,'#222832',(154,142),8,x['id']))
  repeated=tile_preview(sprite,4,4,8,0); tile.append(card(x['id'].replace('_',' ').title(),repeated,'#222832',(210,190),1,'actual output tiled 4x4'))
 outputs.append(sheet('wool-all-colors.png',wool,4)); outputs.append(sheet('wool-tiled-comparison.png',tile,4))
 # item icons shown in inventory-like and hotbar-like mockups
 resources=[]
 for x in src['resources']:
  with Image.open(PACK/x['path']) as im: sprite=im.convert('RGBA')
  resources.append(card(x['id'].replace('_',' ').title(),sprite,'#222832',(154,142),5,'inventory icon'))
 outputs.append(sheet('bedwars-resources.png',resources,4))
 # contact sheet focused on swords, then resources and representative wool
 contact=family+resources[:4]+wool[:8]
 outputs.append(sheet('phase-2-contact-sheet.png',contact,6))
 # scene comparison includes low-detail material backplates only, labeled mockup, no fake screenshot
 scene=[]
 for x in swords: scene.append(card(x['id'].replace('_',' ').title(),compose(x),'#628FA8',(154,142),5,'scene-color mockup'))
 outputs.append(sheet('sword-scene-background-mockup.png',scene))
 return outputs
def main():
 for p in build(): print(p.relative_to(ROOT))
if __name__=='__main__': main()
