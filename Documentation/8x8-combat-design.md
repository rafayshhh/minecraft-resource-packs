# 8x8 combat artwork design

[Released weapons comparison](../Publication/Gallery/weapons.png). See the [refinement report](8x8-refinement-report.md) for gameplay coverage.

## Sword family

The five swords use an 11×11 logical silhouette at offset [2, 3] on the 16×16 item canvas. All share a stepped crossguard, leather grip and pommel. Light falls on the upper-left blade edge. Wood and stone interrupt the highlight, iron has a continuous bevel, and diamond has a bright clipped tip.

Outputs are verified 1.8.9 paths: `wood_sword.png`, `stone_sword.png`, `iron_sword.png`, `gold_sword.png`, `diamond_sword.png` under `assets/minecraft/textures/items/`. The vanilla JAR was inspected read-only for names and 16x16 canvases; no vanilla pixels were copied.

## Resources

Diamond and emerald use a wide pointed cut and a tall stepped cut respectively with cyan and green ramps. Iron and gold share a short bar silhouette but use distinct cool and warm materials. These four icons are 16x16 item-canvas sprites composed at integer scale from explicit 8x8 source matrices.

## Wool

All 16 legacy wool textures use soft three-tone clusters and an 8x8 canvas. Short staggered tufts cross the tile edges. Identifiers come from the Phase 1 palette and local JAR, including `silver` for light gray.

## Reproducible workflow

Check parity before editing [combat definitions](../Source/design-specs/8x8/combat-assets.json). For [authorized changes](contributing-artwork.md), regenerate and verify the affected files.

```sh
python -m Tools.generate_combat_assets
python -m Tools.generate_combat_assets --check
python -m Tools.generate_refinement_previews
```

`--check` compares RGBA mode, dimensions, and pixel bytes without writing outputs. Matrices must match declared logical dimensions, item paths must use known legacy IDs, and output files stay under the 8x8 pack assets tree.
