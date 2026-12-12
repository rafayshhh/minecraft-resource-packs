# Phase 7 — 16x16 implementation

Starting commit: `e39ee581c0e8ef74e9d20cdcccdfdfc8b46e6eac`. Target: Java 1.8.9, pack format 1. Development artwork awaits owner approval; licensing is unchanged. No release published.

## Coverage and sources

233 gameplay textures, exactly matching the 8x8 manifest paths: 230 added and three samples replaced. All five swords, sixteen wool colors, resources, defense/building blocks, ores, tools, bow stages, utility items, beds, chests, five armor sets, HUD/containers, low fire, particles, glint, liquids and sky are included. This is parity with the existing pack, not replacement of every vanilla asset; unsupported specialized containers retain vanilla fallback.

- `Tools/bedwars16_items.py`: independent 16px silhouettes, material ramps, facets and armor icons; grayscale leather/potion layers retain engine tinting.
- `Tools/bedwars16_blocks.py`: native weave, masonry, timber, ores and bed surfaces; shared established team-color bases.
- `Tools/bedwars16_effects.py`: independent 16px fire/still liquids, 32px flowing frames and native compass face. Legacy frame counts and timing retained.
- `Tools/bedwars16.py`: rendering, exact-pixel parity, lossless PNG encoding and review sheets. `Source/design-specs/16x16/artwork.json` records verified paths, dimensions and metadata.
- Existing original `competitive_gui`, `competitive_effects`, `legacy_sprites` and `armor_art` drawings supply the fixed-layout HUD, containers, particles, sky, chests, projectile and 64x32 armor layers. These are intentionally shared source artwork, not enlarged 8px block/item bitmaps. The 16px driver can override these independently; edit shared modules only when both editions should change.

All new artwork is generated from original project drawing sources. No third-party or vanilla textures were copied. Official portrait branding is retained. Standalone ZIPs contain no source manifests or dependencies on other packs.

## Metrics

| Metric | Previous 16x16 sample | Phase 7 |
|---|---:|---:|
| Gameplay textures | 3 | 233 |
| ZIP bytes | 2,386 | 109,190 |
| Gameplay PNG bytes | 552 | 56,253 |
| Decoded gameplay texels | 768 | 1,069,312 |
| Estimated RGBA bytes | 3,072 | 4,277,248 |

The completed 8x8 remains 103,330 ZIP bytes and 3,952,384 decoded RGBA bytes. 16x16 adds 5,860 ZIP bytes and 324,864 estimated RGBA bytes over that same-coverage pack. Fixed-layout atlases dominate both footprints. These are storage/decoded-image estimates, not GPU allocation or measured FPS.

16x16 ZIP SHA-256: `07b846cbdc42987eb23eb5397b7d24f29925fc75a7ebc729827935074117428c`.
8x8 ZIP remains `b9b4f9ce96079c1bf2022e2f7ada3c47e2e0222df923f8694d8969df0810cb3a`; 32x32 remains `2a257fd523b949baccfb6567e7929d01a903af467502cad790e15d87b76e7e9f` (2,019 bytes). Neither source pack was edited.

## Visual and runtime evidence

Reviewed native/enlarged [combat and tools](../Gallery/previews/16x16/items.png), [blocks/materials](../Gallery/previews/16x16/blocks.png), [tiled samples](../Gallery/previews/16x16/tiling.png), [armor](../Gallery/previews/16x16/armor.png), [HUD/GUI](../Gallery/previews/16x16/gui.png) and [effects](../Gallery/previews/16x16/effects.png).

The existing isolated 1.8.9 fixture loaded the actual standalone ZIP with an offline test identity, GUI scale 1, mipmaps 0 and render distance 3. Reflection-based QA commands/captures drove the vanilla renderer; no OptiFine or shaders were used. Genuine [capture overview](../Gallery/in-game/16x16-phase7/review.png), [inventory](../Gallery/in-game/16x16-phase7/inventory.png), [named shop](../Gallery/in-game/16x16-phase7/shop-inventory.png), [double chest](../Gallery/in-game/16x16-phase7/double-chest-inventory.png), [wool](../Gallery/in-game/16x16-phase7/wool-lineup.png) and [reload log excerpt](../Gallery/in-game/16x16-phase7/runtime-log-excerpt.txt) are retained.

Observed correct slot alignment, readable title backing, health/absorption/armor/XP HUD, equipped armor including two leather dyes, chest lids, wool distinctions, liquid rendering and successful reload. Two liquid captures show different animation states. The first fire fixture was extinguished by adjacent water; the corrected fixture isolates fire. A separate survival lava contact test confirms the [burning overlay stays low and visible](../Gallery/in-game/16x16-phase7/low-fire.png). Its red chat line reports an attempted clear of absent potion effects, not a resource error. [World fire and smoke](../Gallery/in-game/16x16-phase7/world-fire.png) and [critical particles](../Gallery/in-game/16x16-phase7/hit-particles.png) are also captured. Local fixtures do not establish live server-shop compatibility or combat fairness/readability under match conditions.

## Validation and remaining work

53 automated tests passed. Gameplay, Phase 5 and 16x16 source-parity checks passed; all three editions validate and build. The new tests cover path parity, native texel detail, animation contracts, visibility bounds, malformed payload rejection and deterministic standalone ZIPs. Validator restrictions extend narrowly to the verified 16x16 inventory. CI now checks its generator explicitly.

No controlled FPS, frame-time or 1% low results were collected. PNG compression reduces storage, not particle counts or demonstrated frame time. Owner review, live Bedwars playtesting, broader container/status-state checks and controlled benchmarks remain pending. Phase 8 priority: finish original 32x32 coverage, then review and benchmark all three editions before a joint approved release.

Fire heights are explicit integer production matrices in `Source/design-specs/16x16/fire-heights.json`, avoiding cross-platform trigonometric rounding differences while preserving the reviewed PNGs and ZIP hash.
