# Current state — RafayShhh Bedwars

**State:** officially published stable release: [RafayShhh Bedwars Resource Packs — Minecraft 1.8.9](https://github.com/rafayshhh/minecraft-resource-packs/releases/tag/bedwars-1.8.9). Three finished standalone Java 1.8.9 packs, pack_format 1. Tag `bedwars-1.8.9` remains fixed at `f06f6771f35eb1bf2c5356cf06ce31615f51409e`.

**Starting checkpoint:** `d69e0caedfa71d467e2d005654cb99dfaca0f211`. Owner authorized final naming and descriptions, confirms multiplayer gameplay and satisfactory FPS on a low-end PC, and explicitly accepts publication without benchmark claims. No individual gameplay checklist outcomes were supplied or invented.

**Official names:** `RafayShhh 8x8 Pack (1.8.9) Bedwars`, `RafayShhh 16x16 Pack (1.8.9) Bedwars`, `RafayShhh 32x32 Pack (1.8.9) Bedwars`. ZIP filenames are exactly these names plus `.zip`, in `Builds/`, with matching `.sha256` sidecars.

| Edition | Gameplay PNGs | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| 8x8 | 233 | 103,336 | `ea774ebadbc6415c325cec8c03c8eca9f4fc0fa9b4cf5f4e0f7a71a6d1592418` |
| 16x16 | 233 | 109,184 | `a11c230bfa002d93ce59bea26b5026f9578eadacd4c2249b6be32806dc2ed19a` |
| 32x32 | 233 | 131,799 | `f9fc55032e7da39f8d910ac77786399e101b1c6b9180a2c8c4f7641d6679e0a3` |

**Payload change:** only pack.mcmeta descriptions/line endings changed. All 699 gameplay textures, icons and animation metadata remain byte-identical to the previous reviewed archives. Old hashes/sizes remain in `Documentation/release-candidates.json` as explicit previous values. Obsolete generated ZIPs/sidecars were removed only after verifying the replacements; unrelated files preserved.

**Footprints unchanged:** estimated RGBA bytes: 8x8 3,952,384; 16x16 4,277,248; 32x32 5,914,624. These are artwork estimates, not total runtime memory or performance measurements.

**Packaging:** `Tools/build.py` reads the official filename from each source manifest. `Tools.prepare_release` strictly verifies pinned bytes/source contents, building in temporary storage before replacing outputs. No checksum bypass. Canonical Windows Python 3.15.2/zlib-ng, UTF-8 LF metadata. Other compressors may differ; use `--reviewed-builds` with official-named pinned ZIPs for exact-hash staging. No claim of cross-platform byte-identical compression.

**Validation:** 65 automated tests passed; all packs validate and build. Packaging checks cover exact names/descriptions, sidecars, deterministic output and rejection of unreviewed bytes. Follow-up targeted packaging tests verify the temporary-build guard. Both release-commit CI workflows passed. Both workflows also passed at ab50f84. Validation at 1cc0009 exposed filesystem-order dependence in three tests on Linux. These now select an actual pack by manifest. All six GitHub downloads were rechecked against local bytes before CurseForge preparation.

**Runtime:** actual final ZIPs appear in the vanilla Java 1.8.9 selection menu, with official portraits and full wrapped descriptions. Vanilla truncates long filename labels with ellipses; no metadata defect. Genuine F2 capture: `Gallery/in-game/final-resource-pack-menu.png`. Existing gameplay captures retained; no multiplayer automation performed.

**Performance:** no comparative FPS/frame-time measurements. Owner explicitly accepts publication with: “Comparative FPS and frame-time performance were not independently measured. No FPS improvement or relative performance ranking is claimed.” Recorded ETW blocker was not reinvestigated.

**Rights:** Copyright © 2026 RafayShhh. All Rights Reserved under `ARTWORK-LICENSE.md`; existing personal gameplay/media permissions, separate portrait/logo/icons/branding reservation, MIT tooling/documentation grants and legal exceptions unchanged.

**Release:** published with explicit owner authorization. All six public downloads were fetched without authentication and verified byte-for-byte against local ZIPs/sidecars. GitHub-normalized attachment filenames were separately approved; official display labels remain. URLs and uploaded digests are in `Documentation/release-candidates.json`. The player guide and release notes use the canonical publication gallery. The release copy lives in `Documentation/joint-release-draft.md` (historical internal filename).

## CurseForge

RafayShhh confirmed the upload on 18 December 2026. The project was not yet public. The [GitHub release](../README.md#downloads) remains the download source. The [public listing checks](../Publication/Verification/RELEASE_CHECKLIST.md#public-listing) cover the project URL, three file hashes and gallery. Keep the release tag and original archives fixed.

The [project README](../README.md#compare-editions) shows the cover and six comparisons from the [unified gallery](../Publication/Gallery/). See the [gallery order and captions](../Publication/Verification/RELEASE_CHECKLIST.md#gallery-order-and-captions). Each optimized 2560 × 1440 PNG serves as both master and upload file. The separate project portrait is unchanged.

**Reproduction:** Use the official ZIPs, Windows Segoe UI Variable and `python -m Tools.publication_art`. The [six offline captures](../Gallery/in-game/collection/) were taken in Java 1.8.9 under matched conditions. See [capture settings and audit](../Publication/Verification/METADATA_AUDIT.md). No live match capture or new performance measurement was made. Run `python -m Tools.publication_audit` to compare against the [manifest](../Publication/Verification/ASSET_MANIFEST.md). For [local builds](build-and-release.md), use `--output dist` to leave the reviewed files in `Builds/` untouched. No gameplay artwork or license terms changed.

The five legacy collection URLs now mirror the release gallery. `python -m Tools.collection_review` refreshes only those copies. The publication audit verifies their bytes.

The [development guide](development-guide.md) links to source checks and archive verification. Source manifests record the published editions and owner multiplayer feedback. Combat and block entries reflect automated source parity.
