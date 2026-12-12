# Current state — RafayShhh Bedwars

**Milestone:** Phase 8 implements 32x32 coverage. All three independently installable editions cover the same 233 gameplay texture paths. Minecraft Java 1.8.9, pack format 1. Development artwork awaits owner approval; licensing remains pending. No official release.

**Starting checkpoint:** `7d6dc9e87241be39e40b9bbcc41da3398b8fc58d`. The Phase 8 completion commit contains this handoff; consult Git for its full hash.

| Verified local result | 8x8 | 16x16 | 32x32 |
|---|---:|---:|---:|
| Gameplay textures | 233 | 233 | 233 |
| ZIP bytes | 103,330 | 109,190 | 131,805 |
| Decoded gameplay texels | 988,096 | 1,069,312 | 1,478,656 |
| Estimated RGBA bytes | 3,952,384 | 4,277,248 | 5,914,624 |

**Completed:** five swords, wool/team colors, resources, building/defense blocks, ores, tools, bow stages, utilities, beds/chests, five armor sets, HUD/common containers, low fire, particles/glint, liquids and sky. Ordinary artwork is native at each edition's resolution. Fixed-layout original GUI/entity/armor/effect sources are shared. Other vanilla assets remain fallback. 8x8/16x16 payloads and ZIP hashes stayed unchanged.

**Sources:** `Tools/bedwars32.py`, `bedwars32_items.py`, `bedwars32_blocks.py`, `bedwars32_effects.py`; contract `Source/design-specs/32x32/artwork.json`; integer flame matrices `fire-heights.json`. Equivalent bedwars16 modules handle 16px. Shared palettes and legacy sources must not be edited casually; preserve completed payloads.

**Validation:** 60 local tests pass, all packs validate/build, all generator checks pass, deterministic standalone packaging verified. CI includes 32px parity. [Validate](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/validate.yml) · [Build](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/build.yml).

**Runtime:** all three built ZIPs have isolated Java 1.8.9 evidence. Phase 8 captured scale-1 inventory, six menu heights, first/third-person items, glint, armor/leather tint, wool/blocks/beds, chest lids, low fire, particles, liquids and reload. New screenshots: `Gallery/in-game/32x32-phase8/`; review sheets: `Gallery/previews/32x32/`. Read the [Phase 8 report](32x32-phase8-report.md) only when details are relevant.

**Performance:** storage and decoded footprint measured; no controlled comparative FPS or 1% lows. Do not infer FPS from ZIP size. Benchmarking deferred explicitly to next milestone.

**Remaining:** live Bedwars playtest, comprehensive combat/status/container QA, owner approval, licensing and controlled benchmarks. No joint release without approval.

**Exact next priority:** Phase 9 — three-edition consistency, controlled vanilla/8x8/16x16/32x32 performance benchmarking and final competitive QA. Validate capture methodology before measurement. Fix demonstrated defects only; do not regenerate completed artwork or re-read historical reports routinely.

**Checks:** `python -m pytest`, `python -m Tools.validate --all`, `python -m Tools.build --all`, `python -m Tools.texture_audit --all`, `python -m Tools.gameplay_essentials --check`, `python -m Tools.phase5_art --check`, `python -m Tools.bedwars16 --check`, `python -m Tools.bedwars32 --check --previews`.
