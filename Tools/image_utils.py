"""Small deterministic helpers for pixel-art workflows."""
from pathlib import Path
from PIL import Image

def open_rgba(path):
    with Image.open(path) as im:
        im.load()
        return im.convert("RGBA")

def nearest_preview(image, scale=8):
    if scale < 1:
        raise ValueError("scale must be at least 1")
    return image.resize((image.width * scale, image.height * scale), Image.Resampling.NEAREST)

def swap_palette(image, mapping):
    """Replace exact RGBA/RGB colors deterministically; preserve alpha."""
    im=image.convert("RGBA")
    src=im.load()
    lut={tuple(k):tuple(v) for k,v in mapping.items()}
    for y in range(im.height):
        for x in range(im.width):
            old=src[x,y]
            repl=lut.get(old[:3], lut.get(old))
            if repl is not None:
                src[x,y]=tuple(repl[:3]) + ((repl[3] if len(repl)>3 else old[3]),)
    return im

def inspect_image(path):
    with Image.open(path) as im:
        im.verify()
    with Image.open(path) as im:
        return {"format":im.format,"size":list(im.size),"mode":im.mode,"has_alpha":("A" in im.getbands() or "transparency" in im.info)}
