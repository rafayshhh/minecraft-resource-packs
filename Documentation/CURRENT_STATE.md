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

**Validation:** 64 automated tests passed; all packs validate and build. Packaging checks cover exact names/descriptions, sidecars, deterministic output and rejection of unreviewed bytes. Follow-up targeted packaging tests verify the temporary-build guard. Both release-commit CI workflows passed. Both workflows also passed at ab50f84. Validation at 1cc0009 exposed filesystem-order dependence in three tests on Linux. These now select an actual pack by manifest. All six GitHub downloads were rechecked against local bytes before CurseForge preparation.

**Runtime:** actual final ZIPs appear in the vanilla Java 1.8.9 selection menu, with official portraits and full wrapped descriptions. Vanilla truncates long filename labels with ellipses; no metadata defect. Genuine F2 capture: `Gallery/in-game/final-resource-pack-menu.png`. Existing gameplay captures retained; no multiplayer automation performed.

**Performance:** no comparative FPS/frame-time measurements. Owner explicitly accepts publication with: “Comparative FPS and frame-time performance were not independently measured. No FPS improvement or relative performance ranking is claimed.” Recorded ETW blocker was not reinvestigated.

**Rights:** Copyright © 2026 RafayShhh. All Rights Reserved under `ARTWORK-LICENSE.md`; existing personal gameplay/media permissions, separate portrait/logo/icons/branding reservation, MIT tooling/documentation grants and legal exceptions unchanged.

**Release:** published with explicit owner authorization. All six public downloads were fetched without authentication and verified byte-for-byte against local ZIPs/sidecars. GitHub-normalized attachment filenames were separately approved; official display labels remain. URLs and uploaded digests are in `Documentation/release-candidates.json`. Public notes are mirrored in `Documentation/joint-release-draft.md` (historical internal filename).

**Distribution:** GitHub publication complete. CurseForge only for the next channel. Both workflows passed at 8669e29. [Publication](../Publication/) now contains 30 reviewed gallery images, four icons, four banners and two comparisons. Rebuild with `python -m Tools.publication_art` using official ZIPs and the Windows fonts Impact, Consolas Bold and Arial Bold. The shared listing, file sheets and [owner checklist](../Publication/Verification/RELEASE_CHECKLIST.md) are prepared for a single project with three files. Both workflows passed for the galleries at 02d7007. The [manifest](../Publication/Verification/ASSET_MANIFEST.md) and [metadata audit](../Publication/Verification/METADATA_AUDIT.md) cover the complete kit and official files. All ZIPs and LF sidecars match GitHub. Use `python -m Tools.prepare_release --reviewed-builds Builds` after Windows builds to restore LF sidecars before `python -m Tools.publication_audit`. No corrected release needed. CurseForge upload and moderation remain with the owner. No live match capture was added. No additional development cycle or maintenance promise. Do not move the release tag when updating documentation. No gameplay artwork or license terms changed.

**Relevant sources:** `Tools/build.py`, `Tools/prepare_release.py`, pack manifests/pack.mcmeta, `Documentation/release-candidates.json`. Artwork generators remain unchanged; do not regenerate or reread historical reports without a specific defect.

**Gallery redesign in progress.** [Six new offline Java 1.8.9 captures](../Gallery/in-game/collection/) show the verified release ZIPs in identical copies of a test world. An 800 × 880 viewport, standard FOV, GUI scale 2, clear weather, fixed daylight and matching inventory were used. Bridge and inventory views are separate captures. The earlier gallery is superseded pending replacement. No multiplayer or performance measurements were made.
