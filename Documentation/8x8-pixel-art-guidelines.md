# 8x8 pixel-art guidelines

## Source and output

Keep an editable matrix or explicit drawing source for each new conventional 8x8 texture. Map one character to one explicit `#RRGGBB` palette color; `.` means fully transparent. Render directly at the target dimensions with `Tools.image_utils.render_pixel_matrix` or `save_pixel_matrix`. Never produce a large painting and blindly reduce it.

```python
from Tools.image_utils import save_pixel_matrix
rows = ["...D....", "..DHD...", ".DDBD...", "..DB....", "...B....", "........", "........", "........"]
palette = {"D": "#22D3EE", "H": "#CFFAFE", "B": "#155E75"}
save_pixel_matrix(rows, palette, "diamond.png")
```

Use lossless PNG, intentional alpha, no antialiasing, and no embedded metadata. Keep sprites on integer pixel boundaries. Inspect the native grid and a nearest-neighbor enlargement; look for stray pixels, accidental clipping, unintended semi-transparent pixels, and poor silhouette recognition.

## Lighting and composition

Default item light comes from upper-left. Let material determine the shading pattern: a gemstone gets a facet and glint, metal a specular band, wood directional grain, stone broad quiet planes, fabric low-contrast weave. Outlines are optional; use a thin value edge only when it separates silhouette from the background. Preserve negative space around item silhouettes.

## Tiles and transparency

Review a block as a single tile and as a 4x4 nearest-neighbor repeat. Avoid seams, edge frames, obvious checker grids, and high-frequency noise. Keep opaque materials opaque. Use transparency only for assets whose Minecraft rendering supports it, such as item icons or particles. Do not add X-ray effects.

## Resolution exception

The 8x8 label applies to nominal block/item design direction, not every asset's required dimensions. The local 1.8.9 JAR shows the default diamond sword and ingot icons at 16x16, GUI widgets at 256x256, particle atlas at 128x128, and the fire strip at 16x512. Preserve specialized UV layouts and animation requirements; never apply a universal resize.

## Review

Record status per asset as Planned, Concept, Generated, Reviewed, Owner approved, Validated, In-game tested, or Released. These are separate facts: passing automated checks does not mean visual or in-game approval.
