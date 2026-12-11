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


def parse_hex_color(value):
    """Parse #RRGGBB into an RGB tuple; reject shorthand and malformed values."""
    if not isinstance(value, str) or len(value) != 7 or not value.startswith("#"):
        raise ValueError(f"invalid hex color {value!r}; expected #RRGGBB")
    try:
        return tuple(int(value[i:i+2], 16) for i in (1, 3, 5))
    except ValueError as exc:
        raise ValueError(f"invalid hex color {value!r}") from exc

def validate_palette(palette):
    """Validate a flat symbol-to-hex palette and return parsed RGB colors."""
    if not isinstance(palette, dict) or not palette:
        raise ValueError("palette must be a non-empty mapping")
    parsed = {}
    for symbol, value in palette.items():
        if not isinstance(symbol, str) or len(symbol) != 1 or symbol == ".":
            raise ValueError(f"invalid palette symbol {symbol!r}; use one character other than '.'")
        parsed[symbol] = parse_hex_color(value)
    return parsed

def render_pixel_matrix(rows, palette, *, transparent="."):
    """Render a rectangular explicit character matrix without scaling or antialiasing."""
    colors = validate_palette(palette)
    if not isinstance(rows, (list, tuple)) or not rows or any(not isinstance(row, str) for row in rows):
        raise ValueError("pixel matrix must be a non-empty list of strings")
    width = len(rows[0])
    if width == 0 or any(len(row) != width for row in rows):
        raise ValueError("pixel matrix rows must have equal non-zero width")
    image = Image.new("RGBA", (width, len(rows)), (0, 0, 0, 0))
    pixels = image.load()
    for y, row in enumerate(rows):
        for x, symbol in enumerate(row):
            if symbol == transparent:
                continue
            if symbol not in colors:
                raise ValueError(f"undefined palette symbol {symbol!r} at ({x}, {y})")
            pixels[x, y] = (*colors[symbol], 255)
    return image

def save_pixel_matrix(rows, palette, path, *, transparent="."):
    """Save deterministic RGBA PNG output from an explicit editable matrix."""
    image = render_pixel_matrix(rows, palette, transparent=transparent)
    image.save(path, format="PNG", optimize=False, compress_level=9)
    return image

def tile_preview(image, columns=4, rows=4, scale=8, gutter=1):
    """Show seamless repetition on a checkerboard-neutral background."""
    if columns < 1 or rows < 1 or gutter < 0:
        raise ValueError("tile counts must be positive and gutter non-negative")
    source = image.convert("RGBA")
    tile = nearest_preview(source, scale)
    w, h = columns * tile.width + (columns - 1) * gutter, rows * tile.height + (rows - 1) * gutter
    canvas = Image.new("RGBA", (w, h), (31, 36, 45, 255))
    for y in range(rows):
        for x in range(columns):
            canvas.alpha_composite(tile, (x * (tile.width + gutter), y * (tile.height + gutter)))
    return canvas
