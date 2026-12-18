# RafayShhh Bedwars release status

[Published on GitHub](https://github.com/rafayshhh/minecraft-resource-packs/releases/tag/bedwars-1.8.9) for Minecraft Java 1.8.9, pack format 1. The tag `bedwars-1.8.9` remains at [f06f6771f35eb1bf2c5356cf06ce31615f51409e](https://github.com/rafayshhh/minecraft-resource-packs/commit/f06f6771f35eb1bf2c5356cf06ce31615f51409e). Later changes update presentation and source records only.

## Verified baseline

| Standalone edition | Gameplay textures | ZIP bytes | Estimated RGBA bytes |
|---|---:|---:|---:|
| RafayShhh 8x8 Pack (1.8.9) Bedwars | 233 | 103,336 | 3,952,384 |
| RafayShhh 16x16 Pack (1.8.9) Bedwars | 233 | 109,184 | 4,277,248 |
| RafayShhh 32x32 Pack (1.8.9) Bedwars | 233 | 131,799 | 5,914,624 |

- The [release record](release-candidates.json) pins filenames, SHA-256 digests and public URLs. All six downloads matched the official local files. All 699 gameplay PNGs, icons and animation metadata are unchanged.
- The [pack menu](../Gallery/in-game/final-resource-pack-menu.png) shows the final ZIPs. RafayShhh [confirmed multiplayer testing](owner-signoff.md) and satisfactory FPS on a low-end PC. RGBA estimates describe image data only. No comparative frame-rate or frame-time results are available.
- The local suite passed 65 tests. All three editions passed validation, texture audits and build checks. Windows Python 3.15.2 with zlib-ng reproduced all three ZIP hashes. Use [local builds](build-and-release.md#local-builds) in `dist/` to protect the official files in `Builds/`.
- [Artwork rights](../ARTWORK-LICENSE.md), including personal gameplay and media permissions, and the [MIT scope](../LICENSE) for tooling and associated documentation remain unchanged.

## Distribution and maintenance

The [player guide](../README.md) and [release notes](joint-release-draft.md) use the [seven gallery masters](../Publication/Gallery/). The [publication audit](../Publication/Verification/METADATA_AUDIT.md) covers 910 tracked PNGs, including the five legacy URLs synchronized by `python -m Tools.collection_review`. Preserve the [matched captures](../Gallery/in-game/collection/) and historical review material.

RafayShhh confirmed the CurseForge upload on 18 December 2026. The next distribution step is [public listing verification](../Publication/Verification/RELEASE_CHECKLIST.md#public-listing). Keep the tag, attachments and licenses fixed.
