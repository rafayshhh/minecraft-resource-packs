# 8x8 combat artwork design

**Status:** generated artwork; awaiting owner review and in-game testing. Phase 1 angular concept remains a working direction, not owner approval.

## Sword family

Five material-specific 8x8 logical matrices are placed at offset `[4, 4]` on transparent 16x16 PNG canvases. That preserves Minecraft's item icon dimensions without scaling. The family uses an upper-right blade, separately editable compact guard/grip components, and upper-left material highlights. At this grid size the guard remains subtle in the final icon; confirm its readability in Minecraft before treating the design as settled. The palette distinguishes wood (warm brown, no metallic glint), stone (cool gray), iron (silver), gold (warm yellow with deep brown), and diamond (cyan with one pale tip glint). The source JSON keeps separate blade, guard, and grip matrices.

Outputs are verified 1.8.9 paths: `wood_sword.png`, `stone_sword.png`, `iron_sword.png`, `gold_sword.png`, `diamond_sword.png` under `assets/minecraft/textures/items/`. The vanilla JAR was inspected read-only for names and 16x16 canvases; no vanilla pixels were copied.

## Resources

Diamond and emerald use paired compact crystal silhouettes with cyan and green ramps. Iron and gold share a short bar silhouette but use distinct cool and warm materials. These four icons are 16x16 item-canvas sprites composed at integer scale from explicit 8x8 source matrices.

## Wool

All 16 legacy wool textures use calm solid team colors and an 8x8 canvas. Repeated output previews show no seams because the surface has no border or periodic flecks. Identifiers come from the Phase 1 palette and local JAR, including `silver` for light gray.

## Reproducible workflow

Edit `Source/design-specs/8x8/combat-assets.json`, then run:

```sh
python -m Tools.generate_combat_assets
python -m Tools.generate_combat_assets --check
python -m Tools.generate_combat_previews
```

`--check` compares RGBA mode, dimensions, and pixel bytes without writing outputs. Matrices must match declared logical dimensions, item paths must use known legacy IDs, and output files stay under the 8x8 pack assets tree.
