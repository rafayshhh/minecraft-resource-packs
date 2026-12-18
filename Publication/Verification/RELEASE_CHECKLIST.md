# Manual CurseForge submission

## Prepared

- [x] Three official ZIPs and sidecars matched the six downloaded GitHub assets. The published tag and files are unchanged.
- [x] Java 1.8.9, pack format 1, matching path coverage, textures, animations and ZIP structure checked. Existing vanilla captures and owner-reported multiplayer testing are separate evidence.
- [x] All 30 gallery images and 10 other PNGs visually reviewed for subject, edition, layout, legibility, privacy and stray overlays. Full captions are in each edition's file sheet.
- [x] Project fields, description, license text and file changelogs prepared. Keep the image disclosure, credits and performance caveat.

## Owner steps

1. Open the CurseForge Author Dashboard and create **one** Minecraft Resource Packs project. Use [these fields](../README.md), the shared portrait and the shared Markdown description. Review the rendered links, custom license and optional banner.
2. Add the gallery from the Images tab. Start with the selection below, including genuine in-game shots. Use the filename prefixes to find the images. Add more from the edition sheets as desired.
3. In Files → Upload file, add each of the three ZIPs in [Builds](../../Builds/) separately as a **Release**. Set game version 1.8.9 and use the matching file display name and changelog. Leave dependencies empty. The sidecars, directories, source code, gallery and verification documents stay outside the uploads.
4. Check the default download and that all three resolutions are easy to find in Files. Preview the summary, description, credits, captions and any disclosure prompts. Submit for moderation when ready.
5. After approval, download all three files from CurseForge and compare their SHA-256 values with the file sheets. Check the live image crops and links. Record the public URL only after verifying it.

## Suggested combined gallery

| Order | Image | Caption |
|---|---|---|
| 1 | [Combat comparison](../Shared/Comparison/combat.png) | Compare the diamond and iron swords and drawn bows at all three resolutions. |
| 2 | [8x8 in game](../8x8/Gallery/02-field-test-8x8.png) | 8x8 pickaxe, armor lineup and hotbar in Java 1.8.9. |
| 3 | [16x16 in game](../16x16/Gallery/02-field-test-16x16.png) | 16x16 team wool seen from the test world. |
| 4 | [32x32 in game](../32x32/Gallery/02-field-test-32x32.png) | 32x32 short sword and survival HUD. |
| 5 | [Block comparison](../Shared/Comparison/blocks.png) | Red wool, end stone, oak and obsidian at the same display size. |
| 6 | [8x8 tools](../8x8/Gallery/04-tools-8x8.png) | 8x8 pickaxes, axes, shears and generator drops. |
| 7 | [16x16 equipment](../16x16/Gallery/06-equipment-16x16.png) | Four 16x16 armor sets. |
| 8 | [32x32 inventory](../32x32/Gallery/07-inventory-32x32.png) | 32x32 inventory with the crimson slot accent. |
| 9 | [8x8 particles](../8x8/Gallery/08-particles-8x8.png) | Hit particles in the 8x8 test world. |
| 10 | [16x16 loadout](../16x16/Gallery/10-loadout-16x16.png) | A bow, short sword and utility items in 16x16. |

## Verification on Windows

From the repository root, run `Get-FileHash -Algorithm SHA256 -Path Builds/*.zip | Format-List` in PowerShell. Match every digest against the file sheets. For a fresh clone, use the [official downloads](../../README.md#downloads) and restore the official names listed in the file sheets. The repository intentionally ignores ZIPs and sidecars.
