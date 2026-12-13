# RafayShhh Bedwars v1.0.0 — release draft

**LOCAL DRAFT — NOT PUBLISHED. Artwork licensing is approved; owner QA and publication authorization remain pending.** Proposed title: **RafayShhh Bedwars v1.0.0 — 8x8, 16x16 & 32x32 for Java 1.8.9**. Proposed tag: `v1.0.0` (not created).

Three independent packs, one consistent collection: original native block/item artwork, the official crimson portrait and a charcoal/crimson interface. Each edition covers the same **233 gameplay texture paths**. Choose compact 8x8 clusters, 16x16 shading or finer 32x32 detail; these are visual choices, not measured FPS rankings.

![Genuine gameplay from the collection](https://raw.githubusercontent.com/rafayshhh/minecraft-resource-packs/main/Gallery/previews/collection/presentation.png)

## Features

Five short swords; all tools and bow stages; sixteen team wool colors; resources/utilities, defense/building blocks and ores; beds and chests; five armor sets with leather dye support; competitive HUD and common containers; low fire, critical/potion particles, glint, animated liquids and lightweight sky artwork. Specialized atlases preserve verified 1.8.9 layouts; uncovered textures retain vanilla fallback.

Compare [combat](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/Gallery/previews/collection/combat.png), [materials](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/Gallery/previews/collection/materials.png), [resources](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/Gallery/previews/collection/resources.png) and [armor](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/Gallery/previews/collection/armor.png). Screenshots use genuine isolated clients with different scenes/settings; they are not benchmark comparisons.

## Prepared attachments

**Copyright © 2026 RafayShhh. All Rights Reserved.** The original artwork in each exact filename/hash listed below is governed by the [custom artwork terms](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/ARTWORK-LICENSE.md). Personal use of officially distributed packs in Minecraft and ordinary gameplay screenshots/videos/streams are permitted; separate redistribution, extraction/reuse and unauthorized modifications are not. Portrait/logo and branding are separately reserved. Keep this notice and terms link beside the downloads when publishing; the reviewed ZIPs contain no added license file and remain byte-for-byte unchanged.

| Filename | Bytes | SHA-256 |
|---|---:|---|
| `RafayShhh-Bedwars-8x8-1.8.9-v1.0.0.zip` | 103,330 | `b9b4f9ce96079c1bf2022e2f7ada3c47e2e0222df923f8694d8969df0810cb3a` |
| `RafayShhh-Bedwars-16x16-1.8.9-v1.0.0.zip` | 109,190 | `07b846cbdc42987eb23eb5397b7d24f29925fc75a7ebc729827935074117428c` |
| `RafayShhh-Bedwars-32x32-1.8.9-v1.0.0.zip` | 131,805 | `16087266a39f76b70036782c05212ff298fff195f1f658dc2433b29fc297cc5e` |

Each ZIP has a matching `.sha256` sidecar. Local files are in `Builds/`; regenerate with `python -m Tools.prepare_release`. Different compressor versions and checkout line endings may change a rebuilt ZIP hash. Portable staging uses `--reviewed-builds PATH_TO_CANONICAL_ZIPS` and checks both pinned archive hashes and current source contents (allowing only CRLF/LF equivalence in pack.mcmeta). No alternate hash is silently accepted. Names identify the proposed release version without changing any reviewed payload bytes. No download URLs exist yet. Attach all six files only after authorization.

## Install

1. Use **Minecraft Java 1.8.9**, resource-pack format **1**. Other Java versions and Bedrock are unverified.
2. Copy the chosen ZIP into `.minecraft/resourcepacks` without extracting it.
3. Open **Options → Resource Packs**, activate one RafayShhh edition and click **Done**.
4. Verify the crimson icon and custom hotbar/inventory. Other active packs or a server-forced pack can override textures.

No OptiFine, shaders, PBR textures, extra models or another RafayShhh pack are required.

## Performance and limitations

The packs use lossless PNG encoding and deterministic standalone packaging. ZIP sizes are storage measurements, not FPS or total runtime memory. **Controlled FPS, frame-time, 1% low, reload-time and memory comparisons are unavailable.** PresentMon ETW permissions still require an owner-approved elevated calibration. No performance improvement is claimed. [Measurement status](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/Documentation/collection-performance.md).

All three built ZIPs have isolated 1.8.9 rendering evidence. Public-server combat, bridging, shop readability and day/night owner sign-off are still pending. [Owner checklist](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/Documentation/owner-signoff.md).

## Credits and licensing

Original project artwork/tooling: RafayShhh. Official owner-supplied portrait. Unofficial Minecraft resource-pack collection; not endorsed by Mojang or Microsoft. The [existing MIT license](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/LICENSE) covers tooling and associated documentation, not the packs as artwork. [All Rights Reserved artwork terms](https://github.com/rafayshhh/minecraft-resource-packs/blob/main/ARTWORK-LICENSE.md) cover all three editions and separately reserve the portrait/logo. Exceptions require prior written permission. Valid prior licenses, applicable legal exceptions and third-party rights are preserved; public source access is not a general artwork reuse license.

## Maintainer gate — remove only after completion

Do not publish or push a release tag until gameplay sign-off, benchmark decision and explicit publication authorization are recorded. Artwork licensing direction and portrait/logo scope are already approved. Recheck candidate hashes after any approved changes. The linked artwork terms provide the only new public artwork permissions; this draft does not authorize publication.
