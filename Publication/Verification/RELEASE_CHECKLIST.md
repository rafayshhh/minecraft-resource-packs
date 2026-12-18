# CurseForge release record

The [submission record](../README.md) covers all three editions under one project.

## Completed

- [x] Three official ZIPs and sidecars matched the six downloaded GitHub assets. The published tag and files are unchanged.
- [x] Java 1.8.9, pack format 1, matching path coverage, textures, animations and ZIP structure checked. Existing vanilla captures and owner-reported multiplayer testing are separate evidence.
- [x] All seven unified gallery images visually reviewed for subject, edition, layout, legibility, privacy and stray overlays. The shared captions appear below.
- [x] Project fields, description, license text and file changelogs prepared.
- [x] RafayShhh confirmed the CurseForge upload on 18 December 2026.
- [x] The GitHub release and README use the seven gallery masters. Five earlier image URLs match their replacements byte for byte.

## Public listing

The checks below apply once the project is publicly accessible. The GitHub checks above cover the original distribution files.

- [ ] Verify the public project name, author, Java 1.8.9 target and Files tab. Check the default download and confirm that 8×8, 16×16 and 32×32 are easy to distinguish.
- [ ] Download each CurseForge ZIP and compare its SHA-256 digest with the corresponding [release file](../README.md#release-files). Investigate any mismatch before linking to the download.
- [ ] Review the portrait, cover, six comparisons, captions, image disclosure, license, credits and links on the public page.
- [ ] Record the verified public URL and verification date here. Update the [download section](../../README.md#downloads), [publication summary](../README.md) and [release records](../../Documentation/release-candidates.json) together. Refresh both indexes as described in the [audit](METADATA_AUDIT.md#repeat-locally).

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

## Verify downloaded files

In PowerShell, open the folder containing the downloaded ZIPs and run the following command.

```powershell
Get-FileHash -Algorithm SHA256 -Path ./*.zip | Format-List Path, Hash
```

Compare the full hashes with the [8×8](../8x8/CurseForge/File.md), [16×16](../16x16/CurseForge/File.md) and [32×32](../32x32/CurseForge/File.md) records. A different filename does not change a file's hash.
