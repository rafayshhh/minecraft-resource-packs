# Manual CurseForge submission

## Prepared

- [x] Three official ZIPs and sidecars matched the six downloaded GitHub assets. The published tag and files are unchanged.
- [x] Java 1.8.9, pack format 1, matching path coverage, textures, animations and ZIP structure checked. Existing vanilla captures and owner-reported multiplayer testing are separate evidence.
- [x] All seven unified gallery images visually reviewed for subject, edition, layout, legibility, privacy and stray overlays. The shared captions appear below.
- [x] Project fields, description, license text and file changelogs prepared. Keep the image disclosure, credits and performance caveat.

## Owner steps

1. Open the CurseForge Author Dashboard and create **one** Minecraft Resource Packs project. Use [these fields](../README.md), the shared portrait and the shared Markdown description. Review the rendered links, custom license and optional cover image.
2. Add the gallery from the Images tab. Upload the seven [gallery PNGs](../Gallery/) once in the order below. Keep the shared portrait as the project logo.
3. In Files → Upload file, add each of the three ZIPs in [Builds](../../Builds/) separately as a **Release**. Set game version 1.8.9 and use the matching file display name and changelog. Leave dependencies empty. The sidecars, directories, source code, gallery and verification documents stay outside the uploads.
4. Check the default download and that all three resolutions are easy to find in Files. Preview the summary, description, credits, captions and any disclosure prompts. Submit for moderation when ready.
5. After approval, download all three files from CurseForge and compare their SHA-256 values with the file sheets. Check the live image crops and links. Record the public URL only after verifying it.

## Gallery order and captions

Use the cover first. All comparisons run from 8x8 on the left through 16x16 in the middle to 32x32 on the right.

| Image | Caption |
|---|---|
| [Bedwars](../Gallery/bedwars.png) | RafayShhh Bedwars for Minecraft Java 1.8.9 in 8x8, 16x16 and 32x32. |
| [Weapons](../Gallery/weapons.png) | Compare diamond, iron and gold swords alongside a fully drawn bow. |
| [Tools & resources](../Gallery/tools-and-resources.png) | Diamond pickaxe, iron axe, gold ingot, diamond and emerald. |
| [Armor](../Gallery/armor.png) | Diamond helmet, chestplate, leggings and boots at the same display scale. |
| [Wool & blocks](../Gallery/wool-and-blocks.png) | Red wool, end stone, oak and obsidian in a shaded block study. |
| [Inventory & HUD](../Gallery/inventory-and-hud.png) | The same loadout in the shared interface, enlarged from two in-game views per edition. |
| [In game](../Gallery/gameplay.png) | The same wool bridge in an offline Java 1.8.9 test world. |

## Verification on Windows

From the repository root, run `Get-FileHash -Algorithm SHA256 -Path Builds/*.zip | Format-List` in PowerShell. Match every digest against the file sheets. For a fresh clone, use the [official downloads](../../README.md#downloads) and restore the official names listed in the file sheets. The repository intentionally ignores ZIPs and sidecars.
