"""Audit edition coverage and refresh compatibility copies of the release gallery."""
import json
from shutil import copyfile

from PIL import Image

from Tools.validate import ROOT

EDITIONS = ("8x8", "16x16", "32x32")
PACKS = [ROOT / "Resourcepacks" / f"RafayShhh-{e}-Bedwars-1.8.9" for e in EDITIONS]
GALLERY = ROOT / "Publication/Gallery"
DEST = ROOT / "Gallery/previews/collection"
LEGACY_IMAGES = {
    "presentation.png": "bedwars.png",
    "combat.png": "weapons.png",
    "materials.png": "wool-and-blocks.png",
    "resources.png": "tools-and-resources.png",
    "armor.png": "armor.png",
}


def audit():
    manifests=[json.loads((p/'pack.manifest.json').read_text()) for p in PACKS]
    coverage=[{e['path'] for e in m['assets']} for m in manifests]
    if not all(s==coverage[0] and len(s)==233 for s in coverage):raise ValueError('Coverage differs')
    shared=[]
    for path in sorted(coverage[0]):
        if any(t in path for t in ('/gui/','/models/armor/','/entity/','/particle/','/environment/','/misc/')):
            pixels=[]
            for p in PACKS:
                with Image.open(p/path) as im:pixels.append((im.size,im.convert('RGBA').tobytes()))
            if not all(data==pixels[0] for data in pixels):raise ValueError('Shared atlas differs: '+path)
            shared.append(path)
    icons=[Image.open(p/'pack.png').convert('RGBA').tobytes() for p in PACKS]
    if len(set(icons))!=1:raise ValueError('Branding pixels differ')
    for path in sorted(coverage[0]):
        sidecars=[p/(path+'.mcmeta') for p in PACKS]
        if any(p.exists() for p in sidecars):
            values=[json.loads(p.read_text()) for p in sidecars]
            if not all(v==values[0] for v in values):raise ValueError('Animation/filter metadata differs: '+path)
    return {'coverage_per_edition':233,'total_textures':699,'identical_specialized_atlases':len(shared),'branding_pixels':'identical','animation_and_filter_metadata':'identical'}


def boards():
    """Keep old raw GitHub URLs working without maintaining a second renderer."""
    DEST.mkdir(parents=True, exist_ok=True)
    for legacy, master in LEGACY_IMAGES.items():
        source, target = GALLERY / master, DEST / legacy
        if not target.exists() or target.read_bytes() != source.read_bytes():
            copyfile(source, target)


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
    boards()
