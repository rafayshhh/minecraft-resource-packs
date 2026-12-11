"""Deterministic source renderer for the 8x8 Bedwars combat asset set."""
import json
from pathlib import Path
from Tools.image_utils import render_pixel_matrix

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"Source/design-specs/8x8/combat-assets.json"
PACK=ROOT/"Resourcepacks/RafayShhh-8x8-Bedwars-1.8.9"

class AssetSourceError(ValueError):
    """Invalid or unsafe source definition."""

def load_source(path=SOURCE):
    try: data=json.loads(Path(path).read_text(encoding="utf8"))
    except (OSError,json.JSONDecodeError) as exc: raise AssetSourceError(f"cannot read asset source {path}: {exc}") from exc
    if data.get("schema_version") != 1 or data.get("minecraft_version") != "1.8.9": raise AssetSourceError("unsupported source schema or Minecraft version")
    required={"swords":5,"resources":4,"wool":16}
    ids=set(); paths=set()
    for group,count in required.items():
        entries=data.get(group)
        if not isinstance(entries,list) or len(entries)!=count: raise AssetSourceError(f"{group} must contain exactly {count} definitions")
        for item in entries:
            ident=item.get("id"); rel=item.get("path")
            if not isinstance(ident,str) or not ident or ident in ids: raise AssetSourceError(f"duplicate or invalid asset id {ident!r}")
            ids.add(ident)
            if not isinstance(rel,str) or not rel.startswith("assets/minecraft/textures/") or ".." in Path(rel).parts or "\\" in rel or rel in paths: raise AssetSourceError(f"invalid or duplicate output path for {ident}: {rel!r}")
            paths.add(rel)
            expected_prefix="items/" if group in {"swords","resources"} else "blocks/"
            suffix=Path(rel).relative_to("assets/minecraft/textures").as_posix()
            if not suffix.startswith(expected_prefix): raise AssetSourceError(f"unexpected output category for {ident}: {rel}")
            if group=="swords" and Path(rel).name != ident+".png": raise AssetSourceError(f"sword filename must match legacy ID {ident}: {rel}")
            if group=="wool" and Path(rel).name != "wool_colored_"+ident+".png": raise AssetSourceError(f"wool filename does not match legacy ID {ident}: {rel}")
            logical=item.get("source_resolution"); canvas=item.get("canvas"); grid=item.get("grid"); transparent=item.get("transparent_symbol")
            if not isinstance(logical,list) or len(logical)!=2 or not all(isinstance(v,int) and v>0 for v in logical): raise AssetSourceError(f"invalid logical dimensions for {ident}")
            if not isinstance(canvas,list) or len(canvas)!=2 or not all(isinstance(v,int) and v>0 for v in canvas): raise AssetSourceError(f"invalid canvas dimensions for {ident}")
            if len(grid)!=logical[1] or any(not isinstance(row,str) or len(row)!=logical[0] for row in grid): raise AssetSourceError(f"matrix dimensions disagree with source_resolution for {ident}")
            try:
                sprite=render_pixel_matrix(grid,item.get("palette",{}),transparent=transparent or ".")
                if group=="swords":
                    for component_name in ("guard","grip"):
                        component=item.get(component_name)
                        if not isinstance(component,dict): raise ValueError(f"missing {component_name} component")
                        part=render_pixel_matrix(component.get("grid"),component.get("palette",{}),transparent=".")
                        placement=component.get("offset",[0,0])
                        if placement != [0,0] or part.size != sprite.size: raise ValueError(f"{component_name} must match logical canvas at offset [0,0]")
                        sprite.alpha_composite(part,(0,0))
            except (ValueError,TypeError) as exc: raise AssetSourceError(f"invalid matrix or palette for {ident}: {exc}") from exc
            if group=="wool" and (logical!=[8,8] or canvas!=[8,8]): raise AssetSourceError(f"wool must use an 8x8 canvas: {ident}")
            if group in {"swords","resources"} and canvas!=[16,16]: raise AssetSourceError(f"item canvas must be 16x16: {ident}")
            offset=item.get("offset",[0,0])
            if not isinstance(offset,list) or len(offset)!=2 or not all(isinstance(v,int) for v in offset): raise AssetSourceError(f"invalid offset for {ident}")
            if offset[0]<0 or offset[1]<0 or offset[0]+sprite.width>canvas[0] or offset[1]+sprite.height>canvas[1]: raise AssetSourceError(f"sprite placement exceeds canvas for {ident}")
            item["_sprite"]=sprite
    if {x["id"] for x in data["wool"]}!={"white","orange","magenta","light_blue","yellow","lime","pink","gray","silver","cyan","purple","blue","brown","green","red","black"}: raise AssetSourceError("wool definitions must match all 16 legacy dye identifiers")
    return data

def compose(item):
    sprite=item["_sprite"]; w,h=item["canvas"]; ox,oy=item.get("offset",[0,0])
    from PIL import Image
    canvas=Image.new("RGBA",(w,h),(0,0,0,0)); canvas.alpha_composite(sprite,(ox,oy))
    return canvas

def expected_outputs(data):
    result={}
    for group in ("swords","resources","wool"):
        for item in data[group]: result[item["path"]]=compose(item)
    return result

def generate(check=False):
    data=load_source(); outputs=expected_outputs(data); differences=[]
    for rel,image in outputs.items():
        target=PACK/rel
        if check:
            try:
                from PIL import Image
                with Image.open(target) as current:
                    current.load(); same=current.mode=="RGBA" and current.size==image.size and current.tobytes()==image.tobytes()
            except (OSError,ValueError): same=False
            if not same: differences.append(rel)
        else:
            target.parent.mkdir(parents=True,exist_ok=True)
            image.save(target,format="PNG",optimize=False,compress_level=9)
    if check and differences: raise AssetSourceError("generated outputs differ or are missing: "+", ".join(differences))
    return outputs

def validate_manifest(data=None):
    """Verify pack manifest outputs and source links match the production source."""
    data=data or load_source(); manifest_path=PACK/"pack.manifest.json"
    try: manifest=json.loads(manifest_path.read_text(encoding="utf8"))
    except (OSError,json.JSONDecodeError) as exc: raise AssetSourceError(f"cannot read pack manifest: {exc}") from exc
    by_path={entry.get("path"):entry for entry in manifest.get("assets",[])}
    expected=expected_outputs(data); errors=[]
    source=json.loads(SOURCE.read_text(encoding="utf8"))
    source_groups={"swords":"swords","resources":"resources","wool":"wool"}
    for group,items in ((g,source[g]) for g in source_groups):
        for item in items:
            rel=item["path"]; entry=by_path.get(rel)
            if entry is None: errors.append(f"manifest missing generated asset {rel}"); continue
            if entry.get("id") != item["id"]: errors.append(f"manifest id mismatch for {rel}")
            if entry.get("dimensions") != item["canvas"]: errors.append(f"manifest dimensions mismatch for {rel}")
            if entry.get("source_definition") != f"Source/design-specs/8x8/combat-assets.json#{group}/{item['id']}": errors.append(f"manifest source link mismatch for {rel}")
            if entry.get("status") != "Generated": errors.append(f"manifest status must be Generated for {rel}")
            if entry.get("validation_status") != "Awaiting owner review": errors.append(f"manifest review status mismatch for {rel}")
            if rel in expected and (PACK/rel).is_file():
                from PIL import Image
                with Image.open(PACK/rel) as im:
                    if im.mode != "RGBA" or im.size != tuple(item["canvas"]): errors.append(f"output mode or dimensions mismatch for {rel}")
                    alpha=im.getchannel("A").get_flattened_data()
                    allowed={255} if group=="wool" else {0,255}
                    if not set(alpha).issubset(allowed) or (group=="wool" and set(alpha)!={255}): errors.append(f"unexpected alpha values for {rel}")
    if errors: raise AssetSourceError("; ".join(errors))
    return len(expected)
