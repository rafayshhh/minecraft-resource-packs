# 8x8 Bedwars Phase 2 report

## Implementation

Generated 25 original outputs from editable source matrices: five combat swords, four Bedwars resource items, and all 16 team wool blocks. The built ZIP contains those 25 outputs plus the preserved Phase 1 oak-planks concept (26 asset files total). Sword and item matrices are composed at 1x into centered transparent 16x16 canvases; wool uses native 8x8 opaque canvases. Source path: `Source/design-specs/8x8/combat-assets.json`.

Swords use the verified legacy item paths `wood_sword`, `stone_sword`, `iron_sword`, `gold_sword`, and `diamond_sword`. The gold identifier is `gold_sword`, not a modernized name. Wool identifiers match the local 1.8.9 JAR, including `silver`. The JAR was opened read-only; no vanilla assets were copied.

## Preview gallery

`Gallery/previews/8x8-phase-2/` contains sword family, silhouettes, material comparison, eight-background contrast, all wool colors, 4x4 wool repeat, resource icons, contact sheet, and a scene-color mockup. These are generated comparisons, not Minecraft screenshots.

## Validation

- The generator and `--check` mode verify deterministic source parity without mutating output in check mode.
- 36 automated tests passed. Tests cover legacy path mapping, source dimensions, alpha rules, manifest resolution, deterministic bytes, malformed input, missing/changed output handling, and confirm the 16x16/32x32 pack files remain unchanged. The nominal wool dimension test now selects the white wool entry independent of manifest ordering.
- The pack manifest records generated status, validation status, provenance, source location, and owner-review limitation for every Phase 2 asset. All archives had expected roots and clean CRC checks; no development manifests or README files were bundled.

## Review and limitations

All new art remains Generated / Awaiting owner review. Nothing is owner-approved or released. No in-game test, gameplay capture, FPS benchmark, or performance claim was made. The 8x8 style is a deliberate design treatment; 16x16 icon canvases retain Minecraft 1.8.9 item rendering compatibility. Iron-on-light backgrounds and first-person sword comfort require manual review.

## Next phase

After the owner reviews this set, Phase 3 can cover selected Bedwars blocks and ores, with manual 1.8.9 integration testing first. Avoid expanding GUI or effects until the combat art is approved.
