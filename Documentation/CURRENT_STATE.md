# Current state · RafayShhh 8x8 Bedwars

**Milestone** · Phase 6 release-candidate review of the Phase 5 payload, Minecraft Java 1.8.9, pack format 1. Development artwork awaits owner approval. Licensing is pending.

| Verified local build | Result |
|---|---:|
| Gameplay textures | 233 |
| Automated tests | 46 passing |
| Distributable ZIP | 103,330 bytes |
| Gameplay texels | 988,096 |
| Estimated decoded RGBA | 3,952,384 bytes |

ZIP SHA-256 is `b9b4f9ce96079c1bf2022e2f7ada3c47e2e0222df923f8694d8969df0810cb3a`. All editions validate and rebuild deterministically. Live CI status for main appears below.

[![Validate](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/validate.yml) [![Build packs](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/build.yml)

**Completed** · Official portrait, all five armor sets, weapons, tools, gameplay essentials, blocks, competitive HUD, chest and inventory screens, common containers, low fire, particles, glint, animated liquids and sky. The previous baseline was `b3f2fb1d4ab3fad07a83bbf4d80c202fd5d0ccb9` with 209 textures, 42 tests and an 81,534-byte ZIP.

**Evidence** · Vanilla client reload and frame captures from the built ZIP are linked in the [Phase 5 report](8x8-phase-5-report.md). The Phase 6 calibration rejected its capture window. Comparative FPS and 1% lows remain pending. See the [release review and match checklist](8x8-phase-6-report.md).

**Sources** · Phase 5 uses `Tools/competitive_gui.py`, `Tools/competitive_effects.py`, `Tools/phase5_art.py` and `Source/design-specs/8x8/competitive-atlases.json`. Palette ramps live in `Source/palettes/rafayshhh_8x8_master.json`. Existing artwork uses the combat, block and gameplay generators and `Tools/armor_art.py`.

**Verification** · Run `python -m Tools.phase5_art --check --boards`, `python -m Tools.gameplay_essentials --check`, `python -m pytest`, `python -m Tools.validate --all`, `python -m Tools.build --all` and `python -m Tools.texture_audit --all`. Generated ZIPs go in `Builds/`.

**Next priority** · Owner review at GUI scale 1 in a live Bedwars match. Check damage and hunger recognition, long shop titles, glint and hit feedback. Then run the [controlled benchmark](8x8-performance-audit.md). Single-player coverage does not exercise server-specific shop layouts. The remaining specialized containers use game fallback assets.
