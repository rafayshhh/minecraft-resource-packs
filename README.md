# RafayShhh Bedwars

Original pixel-art resource packs for **Minecraft Java 1.8.9**, available in **8x8, 16x16 and 32x32**. Each edition covers the same 233 gameplay texture paths, with native block/item artwork, a charcoal-and-crimson interface and the official RafayShhh portrait.

[Choose an edition](#choose-your-edition) · [Download a ZIP](#downloads) · [Install](#installation) · [Build from source](#source-and-build-tooling)

Each edition installs independently. **[Official release](https://github.com/rafayshhh/minecraft-resource-packs/releases/tag/bedwars-1.8.9) is available.**

**Copyright © 2026 RafayShhh. All Rights Reserved for original artwork in all three editions, including the separately reserved portrait/logo.** [Artwork terms](ARTWORK-LICENSE.md) permit personal Minecraft use of officially distributed packs and ordinary gameplay screenshots, videos and streams, without separate redistribution of files or artwork.

[CurseForge publication kit](Publication/) · [Owner upload checklist](Publication/Verification/RELEASE_CHECKLIST.md). CurseForge submission remains manual.

![RafayShhh Bedwars — genuine gameplay from all three editions](Gallery/previews/collection/presentation.png)

## Choose your edition

| Edition | Visual style | ZIP size | Decoded artwork estimate |
|---|---|---:|---:|
| **RafayShhh 8x8 Pack (1.8.9) Bedwars** | Bold, compact pixel clusters | 103,336 bytes | 3,952,384 RGBA bytes |
| **RafayShhh 16x16 Pack (1.8.9) Bedwars** | Defined silhouettes and material shading | 109,184 bytes | 4,277,248 RGBA bytes |
| **RafayShhh 32x32 Pack (1.8.9) Bedwars** | Finer edges, facets and surface detail | 131,799 bytes | 5,914,624 RGBA bytes |

All three are standalone packs. Choose the pixel detail you prefer; these figures do **not** establish an FPS ranking or total runtime memory use.

![Side-by-side combat artwork at enlarged and inventory sizes](Gallery/previews/collection/combat.png)

Explore the [materials and team colors](Gallery/previews/collection/materials.png), [resources and utilities](Gallery/previews/collection/resources.png), and [armor comparison](Gallery/previews/collection/armor.png).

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

Scenes and GUI scales differ between captures. Offline evidence does not establish complete public-server compatibility. The owner also tested the packs in multiplayer and reports satisfactory FPS on a low-end PC. No per-match checklist or benchmark data was supplied. [Recorded owner decisions](Documentation/owner-signoff.md).

## Downloads

**[Official GitHub release](https://github.com/rafayshhh/minecraft-resource-packs/releases/tag/bedwars-1.8.9)** — three separate, independently installable packs.

| Pack | Download | Checksum |
|---|---|---|
| RafayShhh 8x8 Pack (1.8.9) Bedwars | [Download ZIP](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.8x8.Pack.1.8.9.Bedwars.zip) | [SHA-256](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.8x8.Pack.1.8.9.Bedwars.sha256) |
| RafayShhh 16x16 Pack (1.8.9) Bedwars | [Download ZIP](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.16x16.Pack.1.8.9.Bedwars.zip) | [SHA-256](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.16x16.Pack.1.8.9.Bedwars.sha256) |
| RafayShhh 32x32 Pack (1.8.9) Bedwars | [Download ZIP](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.32x32.Pack.1.8.9.Bedwars.zip) | [SHA-256](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.32x32.Pack.1.8.9.Bedwars.sha256) |

GitHub replaces spaces with dots and removes parentheses in downloaded filenames; official display labels are retained. These files are byte-identical to the reviewed packs. Before using a filename-based checksum checker, rename the downloaded ZIP to its official display filename, or compare its SHA-256 digest directly. Full hashes and published filenames are recorded in the [release records](Documentation/release-candidates.json).

## Installation

1. Start **Minecraft Java 1.8.9**. Bedrock and other Java versions are not verified.
2. Copy one ZIP into `.minecraft/resourcepacks` **without extracting it**.
3. Open **Options → Resource Packs**, activate the chosen edition, and click **Done**. Enable only one RafayShhh edition at a time.
4. Confirm the crimson portrait and custom hotbar/inventory. Switch editions through the same menu; no dependency on another pack is required.

All packs use **pack_format 1**. No OptiFine, shaders, PBR textures or extra models are required. Uncovered Minecraft assets use vanilla fallback. Server-forced resource packs and other active packs can override these textures.

## Verify a download

Download the matching `.sha256` file from the same release. In PowerShell, open the download folder and run the command below for the 16×16 edition. Substitute your ZIP filename for the other sizes.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\RafayShhh.16x16.Pack.1.8.9.Bedwars.zip'
```

Compare the full hash with the value in the checksum file. If they differ, check the edition and download both files again. If Minecraft cannot see the pack, check that `pack.mcmeta`, `pack.png` and `assets/` are at the ZIP root.

## Performance and known limitations

Comparative FPS and frame-time performance were not independently measured. No FPS improvement or relative performance ranking is claimed. ZIP size and decoded artwork estimates do not establish runtime performance. [Technical measurement record](Documentation/collection-performance.md).

## Source and build tooling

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

**Original artwork: [All Rights Reserved](ARTWORK-LICENSE.md). Tooling and associated documentation: [existing MIT license](LICENSE).** No general artwork reuse, modification, redistribution, resale or incorporation permission is granted. The portrait/logo and branding are separately reserved; exceptions require prior written permission. A public repository does not grant a general artwork reuse license; applicable legal exceptions, hosting permissions and valid prior MIT grants remain intact. Licensing and this release’s publication were explicitly authorized by the owner. [Recorded decisions](Documentation/owner-signoff.md).

Minecraft is a trademark of Mojang Studios. This is an unofficial resource-pack project, not endorsed by Mojang or Microsoft.
