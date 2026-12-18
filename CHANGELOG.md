# Changelog

## 18 December 2026 — CurseForge upload

- RafayShhh confirmed the upload of the Bedwars collection. The listing was not yet public. [Submission and verification record](Publication/Verification/RELEASE_CHECKLIST.md)
- Replaced the separate promotional sets with [one cover and six comparisons](Publication/Verification/RELEASE_CHECKLIST.md#gallery-order-and-captions), including matched in-game views of the bridge and inventory.
- Checked the gallery and release files for [unwanted metadata](Publication/Verification/METADATA_AUDIT.md). The published ZIPs, checksums and release tag are unchanged.
- Fixed three tests that depended on filesystem directory order.

## 13 December 2026 — GitHub release

- Applied the official `RafayShhh <resolution> Pack (1.8.9) Bedwars` names to ZIPs and Minecraft descriptions. Recorded new hashes for the authorized metadata-only change; all 699 gameplay textures, icons and animations are unchanged.
- Verified final entries in vanilla Minecraft's resource-pack menu, retained All Rights Reserved terms, and recorded owner manual gameplay testing and acceptance of publication without benchmark claims. The owner authorized the [stable release](https://github.com/rafayshhh/minecraft-resource-packs/releases/tag/bedwars-1.8.9) and later confirmed multiplayer testing with satisfactory FPS on a low-end PC.

## Historical preparation records

The following entries describe past checkpoints and naming, not current distributable labels.

- Prepared local v1.0.0 candidates with release filenames and SHA-256 sidecars, preserving every verified ZIP byte. Pinned-hash CI exposed compressor/metadata line-ending portability differences; canonical-archive staging now preserves the reviewed hashes and rejects source drift. Added guarded candidate staging, finalized the README/release draft and documented owner gameplay, licensing, ETW and publication gates. [Phase 10 report](Documentation/phase10-report.md)

- Completed the three-edition consistency audit and draft joint-release presentation. Preserved all pack payloads, added collection contract checks and separated calibration diagnostics. The short foreground guard passed; PresentMon capture remains blocked by Windows ETW permissions. [Phase 9 report](Documentation/phase9-report.md)

- Completed 233-path 32x32 development coverage with native short swords, tools, resources, blocks, armor icons and integer-driven animations. Added strict source/metadata checks, deterministic standalone builds and scale-1 Minecraft captures. Existing 8x8/16x16 payloads are unchanged. [Phase 8 report](Documentation/32x32-phase8-report.md)

- Expanded 16x16 from three samples to 233 gameplay textures: independent native blocks, combat items, tools, armor icons, compass and animations; shared original legacy HUD, containers, entity/armor atlases and effects. Added source parity, strict payload validation and isolated 1.8.9 captures. [Phase 7 report](Documentation/16x16-phase7-report.md)

- Reviewed the 8x8 release candidate, extended chest layout coverage to all six row counts and recorded the controlled benchmark calibration. [Phase 6 report](Documentation/8x8-phase-6-report.md)

- Added the Phase 5 competitive HUD, survival and creative containers, low fire, particles, glint, liquids and sky to the 1.8.9 8x8 pack. See the [verification report](Documentation/8x8-phase-5-report.md).
- Added all five armor sets with dyeable leather, refined chest interiors, and captured equipped armor, tools, arrow flight, four compass headings and both chest sizes in Minecraft 1.8.9.
- Adopted the official crimson portrait for the 8x8 edition. Added 137 verified gameplay textures, revised four cool wool ramps and recorded a vanilla client and texture-footprint audit.
- Refined all 36 active 8x8 textures and verified the development ZIP in Minecraft 1.8.9. Added portable block verification, isolated generator tests and a before-and-after gallery.
- Established the studio foundation and three original Bedwars artwork proofs of concept.

## Phase 2 — 8x8 combat artwork
- Added deterministic source-driven swords, Bedwars resource icons, and all 16 8x8 wool textures, with concept previews and review documentation.

## Phase 3 — 8x8 defense blocks
- Added 11 source-driven 8x8 defense block faces and CI source-parity checks.
