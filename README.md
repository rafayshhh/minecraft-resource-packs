# RafayShhh Bedwars

![RafayShhh Bedwars for Minecraft Java 1.8.9 — diamond sword, end stone and red wool](Publication/Gallery/bedwars.png)

Short swords, 16 team wool colors and a charcoal inventory with crimson highlights for **Minecraft Java 1.8.9**. Each edition covers the same 233 gameplay textures and works on its own in vanilla Minecraft.

[Downloads](#downloads) · [Installation](#installation) · [Compare editions](#compare-editions) · [Report an issue](https://github.com/rafayshhh/minecraft-resource-packs/issues/new?template=bug_report.md)

## Downloads

Choose one ZIP. Start with **16×16** if you like the scale of vanilla Minecraft.

| Download | What changes | Size | Checksum |
|---|---|---:|---|
| **[8×8 ZIP](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.8x8.Pack.1.8.9.Bedwars.zip)** | Bold shapes and broad steps along the sword blades. | 103,336 B | [SHA-256](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.8x8.Pack.1.8.9.Bedwars.sha256) |
| **[16×16 ZIP](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.16x16.Pack.1.8.9.Bedwars.zip)** | Outlined tools and shaded wool at the standard block resolution. | 109,184 B | [SHA-256](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.16x16.Pack.1.8.9.Bedwars.sha256) |
| **[32×32 ZIP](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.32x32.Pack.1.8.9.Bedwars.zip)** | Fine stitching on wool and narrow highlights on blades and gems. | 131,799 B | [SHA-256](https://github.com/rafayshhh/minecraft-resource-packs/releases/download/bedwars-1.8.9/RafayShhh.32x32.Pack.1.8.9.Bedwars.sha256) |

[GitHub release](https://github.com/rafayshhh/minecraft-resource-packs/releases/tag/bedwars-1.8.9) · [Verify a download](#verify-a-download)

**CurseForge** · [Upload confirmed on 18 December 2026](Publication/README.md). The listing is not yet public.

## Installation

1. Open **Minecraft Java 1.8.9 → Options → Resource Packs → Open resource pack folder**.
2. Copy the downloaded ZIP into that folder. Leave it zipped.
3. Return to Resource Packs, select the RafayShhh portrait for your edition and click **Done**. To switch resolutions, disable the previous edition first.

No OptiFine, shaders or additional packs are required. Compatibility is verified for Java 1.8.9 only. If a texture looks different on a server, check whether the server supplies its own pack or another pack has higher priority.

## Compare editions

Each image shows **8×8**, **16×16** and **32×32** from left to right. Select an image to see the full comparison.

<p>
  <a href="Publication/Gallery/weapons.png"><img src="Publication/Gallery/weapons.png" width="49%" alt="Diamond, iron and gold swords with a fully drawn bow"></a>
  <a href="Publication/Gallery/tools-and-resources.png"><img src="Publication/Gallery/tools-and-resources.png" width="49%" alt="Pickaxes, axes, ingots and gems at each resolution"></a>
</p>

<p>
  <a href="Publication/Gallery/armor.png"><img src="Publication/Gallery/armor.png" width="49%" alt="Diamond armor from helmet to boots"></a>
  <a href="Publication/Gallery/wool-and-blocks.png"><img src="Publication/Gallery/wool-and-blocks.png" width="49%" alt="Red wool, end stone, planks and obsidian"></a>
</p>

<p>
  <a href="Publication/Gallery/inventory-and-hud.png"><img src="Publication/Gallery/inventory-and-hud.png" width="49%" alt="The same inventory, armor slots and hotbar in each edition"></a>
  <a href="Publication/Gallery/gameplay.png"><img src="Publication/Gallery/gameplay.png" width="49%" alt="The same wool bridge from the same viewpoint in Minecraft Java 1.8.9"></a>
</p>

The cover and item comparisons use original pack textures in layouts made with AI-assisted scripts. The inventory and bridge views come from [matched Java 1.8.9 captures](Gallery/in-game/collection/) in an offline world. [How the images were made](Publication/Verification/METADATA_AUDIT.md#capture-sources)

## Features

- **Combat** — Five short swords, every bow stage, all tool families, visible low fire, hit particles and enchantment glint.
- **Building** — All 16 wool colors, defense blocks, ores, beds, single and double chests, and animated liquids.
- **Equipment** — Five armor sets, including dyeable leather, plus a shared HUD, hotbar, inventory and container screens.

Other textures use the vanilla artwork or the next active pack.

## Gameplay evidence

RafayShhh tested the packs in multiplayer and reported good FPS on a low-end PC. No comparative FPS or frame-time benchmarks were recorded. [Testing notes](Documentation/owner-signoff.md) · [Performance details](Documentation/collection-performance.md)

[Pack selection](Gallery/in-game/final-resource-pack-menu.png) · [Low fire](Gallery/screenshots/8x8-phase-5/low-fire.png) · [Team wool](Gallery/in-game/16x16-phase7/wool-lineup.png) · [Chest menus](Gallery/in-game/32x32-phase8/menus.png)

## Verify a download

Download the matching SHA-256 file from the table. In PowerShell, open your download folder and run this command with your ZIP's filename.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\RafayShhh.16x16.Pack.1.8.9.Bedwars.zip'
```

Compare the full hash with the first value in the checksum file. GitHub replaces spaces with dots and removes parentheses in attachment names. If your checker expects the original filename, use the name in the [release records](Documentation/release-candidates.json). If the hashes differ, download both files again before installing.

## Source and build tooling

For local builds, use Python 3.10 or newer. From the repository root, run the following commands.

```sh
python -m pip install -e ".[dev]"
python -m pytest
python -m Tools.validate --all
python -m Tools.build --all --output dist
```

Local builds go into `dist/` to keep the official ZIPs separate. Compression can vary across systems. [Build and release guide](Documentation/build-and-release.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

## Credits and licensing

**© 2026 RafayShhh. All Rights Reserved.** The [artwork terms](ARTWORK-LICENSE.md) allow personal gameplay and ordinary gameplay screenshots, videos and streams. The pack artwork, portrait, icons and branding remain reserved. The [MIT license](LICENSE) covers the tooling and associated documentation.

This unofficial Minecraft project is not approved by or affiliated with Mojang or Microsoft.
