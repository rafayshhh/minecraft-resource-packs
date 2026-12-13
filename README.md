# RafayShhh Bedwars

Original pixel-art resource packs for **Minecraft Java 1.8.9**, available in **8x8, 16x16 and 32x32**. Each edition covers the same 233 gameplay texture paths, with native block/item artwork, a charcoal-and-crimson interface and the official RafayShhh portrait.

**v1.0.0 candidates are prepared for owner review. No official release has been published.** Final gameplay approval and publication authorization remain pending.

**Copyright © 2026 RafayShhh. All Rights Reserved for original artwork in all three editions, including the separately reserved portrait/logo.** [Artwork terms](ARTWORK-LICENSE.md) permit personal Minecraft use of officially distributed packs and ordinary gameplay screenshots, videos and streams, without separate redistribution of files or artwork.

![RafayShhh Bedwars — genuine gameplay from all three editions](Gallery/previews/collection/presentation.png)

## Choose your edition

| Edition | Visual style | Candidate ZIP | Decoded artwork estimate |
|---|---|---:|---:|
| **8x8** | Bold, compact pixel clusters | 103,330 bytes | 3,952,384 RGBA bytes |
| **16x16** | Defined silhouettes and material shading | 109,190 bytes | 4,277,248 RGBA bytes |
| **32x32** | Finer edges, facets and surface detail | 131,805 bytes | 5,914,624 RGBA bytes |

All three are standalone packs. Choose the pixel detail you prefer; these figures do **not** establish an FPS ranking or total runtime memory use.

![Side-by-side combat artwork at enlarged and inventory sizes](Gallery/previews/collection/combat.png)

Explore the [materials and team colors](Gallery/previews/collection/materials.png), [resources and utilities](Gallery/previews/collection/resources.png), and [armor comparison](Gallery/previews/collection/armor.png). Artwork remains provisional until owner approval.

## Features

- Five short swords, all tool families, bows and charging stages, resources and utility items.
- Sixteen wool colors, defense and building materials, ores, beds, and single/double chests.
- Leather, chainmail, iron, gold and diamond armor, including leather dye support.
- Competitive HUD, hotbar, inventory and common container interfaces.
- Visible low fire, critical-hit and potion particles, enchantment glint, animated liquids and lightweight sky artwork.
- Verified legacy atlas layouts, deterministic packaging and lossless PNG compression.

## Gameplay evidence

The built ZIPs have been loaded in isolated Minecraft Java 1.8.9 clients. These are genuine captures, not generated gameplay images:

| 8x8 | 16x16 | 32x32 |
|---|---|---|
| [HUD and armor](Gallery/screenshots/8x8-phase-5/hud.png) | [Inventory and leather tint](Gallery/in-game/16x16-phase7/inventory.png) | [First-person combat](Gallery/in-game/32x32-phase8/first-person-sword.png) |
| [Low fire](Gallery/screenshots/8x8-phase-5/low-fire.png) | [Team wool](Gallery/in-game/16x16-phase7/wool-lineup.png) | [Six chest-menu heights](Gallery/in-game/32x32-phase8/menus.png) |

Scenes and GUI scales differ between captures. Offline evidence does not establish complete public-server compatibility. Final owner-operated QA is [still pending](Documentation/owner-signoff.md).

## Downloads

**Official downloads: not published yet.** After owner authorization, the joint v1.0.0 release will contain these three ZIPs and SHA-256 sidecars:

- `RafayShhh-Bedwars-8x8-1.8.9-v1.0.0.zip`
- `RafayShhh-Bedwars-16x16-1.8.9-v1.0.0.zip`
- `RafayShhh-Bedwars-32x32-1.8.9-v1.0.0.zip`

No release links are available until publication. For local owner testing, run `python -m Tools.prepare_release`; candidates are staged in `Builds/`. Their [sizes and SHA-256 hashes](Documentation/release-candidates.json) match the verified development payloads. Cross-platform compression and metadata line endings can change rebuilt ZIP hashes; use `python -m Tools.prepare_release --reviewed-builds PATH_TO_CANONICAL_ZIPS` to stage verified originals elsewhere. The helper refuses mismatched hashes and source contents. Renaming the ZIPs does not alter their contents. [Prepared release notes](Documentation/joint-release-draft.md).

## Installation

1. Start **Minecraft Java 1.8.9**. Bedrock and other Java versions are not verified.
2. Copy one candidate ZIP into `.minecraft/resourcepacks` **without extracting it**.
3. Open **Options → Resource Packs**, activate the chosen edition, and click **Done**. Enable only one RafayShhh edition at a time.
4. Confirm the crimson portrait and custom hotbar/inventory. Switch editions through the same menu; no dependency on another pack is required.

All packs use **pack_format 1**. No OptiFine, shaders, PBR textures or extra models are required. Uncovered Minecraft assets use vanilla fallback. Server-forced resource packs and other active packs can override these textures.

## Performance and known limitations

No reliable comparative FPS, frame-time, 1% low, reload-time or process-memory benchmark has been completed. The short calibration passed, but Windows denied PresentMon's ETW trace permission. An owner-approved elevated session is needed before retrying. See the [measurement status and controlled protocol](Documentation/collection-performance.md).

ZIP size and PNG compression describe storage, not FPS. Final live Bedwars combat, bridging, shop readability and day/night sign-off are pending across all three editions. Report a confirmed defect with the edition, GUI scale, scene and a screenshot; completed artwork is changed only when evidence warrants it.

## Development

Python 3.10+ and Pillow; pytest for checks. Install with `python -m pip install -e ".[dev]"`.

```sh
python -m Tools.collection_review
python -m pytest
python -m Tools.validate --all
python -m Tools.build --all
python -m Tools.prepare_release
```

Generators and source-parity commands are listed in [CURRENT_STATE](Documentation/CURRENT_STATE.md). Source manifests and development files are excluded from ZIPs. Builds are reproducible outputs and are not committed as binaries. See the [development guide](Documentation/development-guide.md) and [roadmap](Documentation/roadmap.md).

## Credits and licensing

Original project artwork and tooling: **RafayShhh**. The collection uses the official owner-supplied crimson portrait. No vanilla or third-party texture copies are included in the packs.

**Original artwork: [All Rights Reserved](ARTWORK-LICENSE.md). Tooling and associated documentation: [existing MIT license](LICENSE).** No general artwork reuse, modification, redistribution, resale or incorporation permission is granted. The portrait/logo and branding are separately reserved; exceptions require prior written permission. A public repository does not grant a general artwork reuse license; applicable legal exceptions, hosting permissions and valid prior MIT grants remain intact. Licensing is approved; [gameplay and publication gates](Documentation/owner-signoff.md) remain open.

Minecraft is a trademark of Mojang Studios. This is an unofficial resource-pack project, not endorsed by Mojang or Microsoft.
