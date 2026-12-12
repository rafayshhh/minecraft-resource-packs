# Current state — RafayShhh Bedwars

**Milestone:** Phase 7 implemented: 16x16 now matches all 233 gameplay texture paths of the 8x8 edition. Java 1.8.9, pack format 1. Artwork remains provisional; owner approval and licensing are pending. No official release.

**Starting checkpoint:** `e39ee581c0e8ef74e9d20cdcccdfdfc8b46e6eac`. The Phase 7 commit contains the report and this handoff; consult Git for its full hash.

| Verified local result | 8x8 | 16x16 | 32x32 |
|---|---:|---:|---:|
| Gameplay textures | 233 | 233 | 3 |
| ZIP bytes | 103,330 | 109,190 | 2,019 |
| Decoded gameplay texels | 988,096 | 1,069,312 | 3,072 |
| Estimated RGBA bytes | 3,952,384 | 4,277,248 | 12,288 |

**Complete coverage:** swords, wool, resources, defense/building materials, ores, tools, bow stages, utility items, beds/chests, five armor sets, HUD and common containers, low fire, particles/glint, liquids and sky. Specialized legacy atlases reuse original project source drawings. Ordinary 16px art and animations have dedicated sources; no doubled 8px bitmap implementation. 8x8 and 32x32 payloads stayed unchanged.

**Sources:** `Tools/bedwars16.py`, `bedwars16_items.py`, `bedwars16_blocks.py`, `bedwars16_effects.py`; contract `Source/design-specs/16x16/artwork.json`. Shared sources: competitive_gui/effects, legacy_sprites, armor_art and established team palette. Do not edit shared artwork casually: parity checks protect the completed editions.

**Validation:** 53 tests passing; all packs validate/build; source parity and deterministic 16x16 packaging pass. CI checks native16 parity. [Validate CI](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/validate.yml) · [Build CI](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/build.yml).

**Runtime evidence:** actual 16x16 ZIP loaded and reloaded in isolated 1.8.9 at GUI scale 1. Inventory/chests, HUD, armor, wool and liquid captures are in `Gallery/in-game/16x16-phase7/`; artwork sheets in `Gallery/previews/16x16/`. See only the [Phase 7 report](16x16-phase7-report.md) when those details are needed.

**Performance:** storage and decoded footprint measured; no reliable comparative FPS/1% lows yet. Do not claim an FPS gain. Prior benchmark calibration did not yield valid results.

**Known gaps:** owner visual approval; live Bedwars shop/combat playtest; comprehensive status/container interactions; licensing; controlled benchmarks. Other vanilla assets remain fallback. No release until all editions are complete and approved.

**Exact next priority:** Phase 8 — replace the 32x32 sample with original native art matching the 233-path inventory, preserving completed 8x8/16x16 payloads. Inspect only relevant sources; do not reload historical reports or scan all prior textures.

**Checks:** `python -m Tools.bedwars16 --check --previews`, `python -m Tools.gameplay_essentials --check`, `python -m Tools.phase5_art --check`, `python -m pytest`, `python -m Tools.validate --all`, `python -m Tools.build --all`, `python -m Tools.texture_audit --all`.

Fire heights are explicit integer production matrices in `Source/design-specs/16x16/fire-heights.json`, avoiding cross-platform trigonometric rounding differences while preserving the reviewed PNGs and ZIP hash.
