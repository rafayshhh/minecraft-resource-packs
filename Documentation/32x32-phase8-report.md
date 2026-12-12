# Phase 8 — complete 32x32 development coverage

Starting checkpoint: `7d6dc9e87241be39e40b9bbcc41da3398b8fc58d`. Java 1.8.9, pack format 1. No release published. Artwork and licensing remain pending owner approval.

## Artwork and architecture

233 gameplay texture paths: 230 added and three samples replaced. Coverage matches both completed editions exactly: five short swords, all tools, bow stages, resources/utilities, sixteen wool colors, defense/building materials, ores, beds/chests, five armor sets, HUD/containers, low fire, PvP effects, glint, liquids and sky. This is the established target coverage, not replacement of every vanilla texture.

`Tools/bedwars32_items.py` and `bedwars32_blocks.py` draw independent native silhouettes, facets, woven yarn, masonry, timber, ore clusters and bed surfaces. No ordinary bitmap is upscaled. Established material ramps/team palettes are reused. Armor icons have native highlights, articulated panels and chain links; grayscale leather retains tinting.

`Tools/bedwars32_effects.py` uses explicit flame-height matrices in `Source/design-specs/32x32/fire-heights.json` and integer lookup cycles for liquids/compass. All frame counts, animation order and legitimate metadata match the established contract. Still/fire frames are 32px, flowing frames 64px; these are legacy animation tiles, not oversized ordinary blocks.

`Tools/bedwars32.py` renders, checks decoded-pixel parity and creates review sheets. `Source/design-specs/32x32/artwork.json` is the path/dimension/metadata contract. The fixed-layout original GUI, particles, sky, armor models, chests and projectile reuse existing project drawing sources at verified dimensions. These specialized assets are shared original artwork, not newly detailed 32px replacements. The driver supports independent overrides without changing completed packs. Shared sources were not modified.

Only lossless PNG encodings are used; no custom geometry, shaders, emissive/PBR assets or OptiFine dependency. Source manifests remain outside ZIPs.

## Measured footprint

| Metric | 8x8 | 16x16 | 32x32 |
|---|---:|---:|---:|
| Gameplay textures | 233 | 233 | 233 |
| ZIP bytes | 103,330 | 109,190 | 131,805 |
| Gameplay PNG bytes | 51,147 | 56,253 | 78,511 |
| Decoded gameplay texels | 988,096 | 1,069,312 | 1,478,656 |
| Estimated RGBA bytes | 3,952,384 | 4,277,248 | 5,914,624 |

The old 32x32 sample ZIP was 2,019 bytes. The completed edition adds 22,615 ZIP bytes and 1,637,376 estimated decoded RGBA bytes over 16x16. Estimates exclude the pack icon and are not GPU memory or frame-time measurements. Comprehensive benchmarking is deferred to Phase 9; no FPS gain is claimed.

32x32 dimension counts: 196 at 32x32; four at 32x1024; one each at 64x1024, 32x640 and 64x2048; one at 64x64; two each at 128x64 and 128x128; thirteen at 256x256; twelve at 64x32. Seven animation sidecars plus glint filtering metadata are retained.

ZIP SHA-256:
- 8x8 unchanged: `b9b4f9ce96079c1bf2022e2f7ada3c47e2e0222df923f8694d8969df0810cb3a`.
- 16x16 unchanged: `07b846cbdc42987eb23eb5397b7d24f29925fc75a7ebc729827935074117428c`.
- 32x32: `16087266a39f76b70036782c05212ff298fff195f1f658dc2433b29fc297cc5e`.

## QA evidence

Reviewed native, enlarged and 16px inventory views for [items/tools](../Gallery/previews/32x32/items.png), [blocks/materials](../Gallery/previews/32x32/blocks.png), [armor](../Gallery/previews/32x32/armor.png), [GUI](../Gallery/previews/32x32/gui.png), [effects](../Gallery/previews/32x32/effects.png) and [repeated tiling](../Gallery/previews/32x32/tiling.png).

The actual built ZIP loaded in the existing isolated Java 1.8.9 fixture: offline StudioQA identity, GUI scale 1, render distance 3, mipmaps 0. Reflection-driven commands and captures exercised the vanilla renderer. No OptiFine or shaders. [Gameplay overview](../Gallery/in-game/32x32-phase8/review.png), [all six menu heights](../Gallery/in-game/32x32-phase8/menus.png) and [resource log excerpt](../Gallery/in-game/32x32-phase8/runtime-log-excerpt.txt).

Observed first/third-person swords, glint, inventory slots, health/absorption/armor/XP HUD, equipped armor including two leather dyes, single/double chest lids and menus, all six chest-menu row counts, wool/defense blocks, beds, low-fire overlay, critical particles, water/lava and resource reload. No missing-texture, animation or exception errors appeared in the client log. Initial block captures were obscured by armor stands; a corrected fixture camera provides the final evidence. Fixture command chat is not a resource error. These checks do not establish live-server behavior or comprehensive gameplay-state coverage.

## Validation and next milestone

60 tests passed, including seven new coverage/native-detail/legacy-layout/animation/rejection/packaging checks. All editions validate and build independently; deterministic 32x32 packaging passed. Existing gameplay, Phase 5 and 16x16 source checks and the new 32x32 parity check passed. CI now runs the 32x32 parity check. The validator extends the existing strict verified-inventory rules to 32x32 without relaxing older checks.

Next: Phase 9 — three-edition consistency review, controlled vanilla/three-pack benchmarks and final competitive QA. Remaining: owner artwork approval, licensing, live Bedwars shops/combat, broader status/container cases and reliable FPS/1% lows. All three packs remain development builds until joint release approval.
