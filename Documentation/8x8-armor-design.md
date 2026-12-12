# Armor and interaction verification

The 8x8 edition includes all four armor pieces for leather, chainmail, iron, gold and diamond. The 36 new PNGs comprise 20 inventory icons, four leather icon overlays, ten equipped sheets and two leather model overlays. Inventory silhouettes occupy an 8×8 grid centered on transparent 16×16 canvases. The equipped sheets retain the vanilla 64×32 biped layout. Layer 1 supplies helmet, chest, sleeves and boots. Layer 2 supplies the waist and leggings.

The leather base uses neutral values so Minecraft can multiply it by the item dye. The undyed overlay adds narrow straps and buckles. Chainmail uses small openings and alternating highlights. The plate sets use a stepped breastplate, raised shoulder edge and shaded greaves. The original matrices, panel coordinates and palettes are in [armor_art.py](../Tools/armor_art.py). Run `python -m Tools.gameplay_essentials --check` for pack parity and `python -m Tools.phase4_previews` to regenerate the [inventory comparison](../Gallery/previews/8x8-phase-4/armor.png).

The Survival inventory also shows each dyed icon beside its equipped model. [Red inventory](../Gallery/screenshots/8x8-armor/inventory-red.png) · [Blue inventory](../Gallery/screenshots/8x8-armor/inventory-blue.png)

## Vanilla Java 1.8.9 results

The client loaded the built ZIP in an isolated Overworld. Screenshots came from Minecraft's framebuffer at 854×480. The QA harness selected real inventory slots, rotated the player, operated containers and invoked the ordinary bow use binding. The daylight fixture held time and camera position fixed for paired comparisons.

| Check | Observed result |
| --- | --- |
| Equipped armor | All five materials appeared on equipped models. The player wore a complete diamond set and two complete dyed leather sets. In the paired shots the tunic, cap, pants and boots changed color while the straps retained their warm brown. [Lineup](../Gallery/screenshots/8x8-armor/equipped-lineup.png) · [Red](../Gallery/screenshots/8x8-armor/leather-player-red.png) · [Blue](../Gallery/screenshots/8x8-armor/leather-player-blue.png) |
| Third-person tools | Five tiers of picks, axes, shovels and hoes, plus shears, were held in front-facing third person. Faces become narrow at this angle, especially the shears. [All held-tool captures](../Gallery/screenshots/8x8-armor/tools/) |
| Arrow flight | A fully drawn bow fired. A separate side-on fixture launched a moving arrow entity across the same view. Two frames show its head and shaft moving from right to left as the pitch changes. [Release](../Gallery/screenshots/8x8-armor/bow-release.png) · [First flight frame](../Gallery/screenshots/8x8-armor/arrow-flight-a.png) · [Second flight frame](../Gallery/screenshots/8x8-armor/arrow-flight-b.png) |
| Compass | With spawn due south, the red needle pointed up facing south, down facing north, left facing west and right facing east. The same held compass and hotbar slot were used for all four headings. [South](../Gallery/screenshots/8x8-armor/compass-south.png) · [North](../Gallery/screenshots/8x8-armor/compass-north.png) · [West](../Gallery/screenshots/8x8-armor/compass-west.png) · [East](../Gallery/screenshots/8x8-armor/compass-east.png) |
| Chest opening | The single chest opened a 27-slot container and the double chest a 54-slot container with contents from both halves. Capturing each lid just after dismissing its inventory exposed the interior. A darker inset on the body top now separates the opening from the oak rim. [Single chest](../Gallery/screenshots/8x8-armor/single-chest-lid.png) · [Double chest](../Gallery/screenshots/8x8-armor/double-chest-lid.png) |

The pack now contains 209 gameplay textures. The development ZIP has 212 entries and occupies 81,534 bytes. The decoded gameplay estimate is 293,632 RGBA bytes. Forty-two automated tests passed, including checks for binary alpha, UV dimensions, neutral leather bases, overlay alignment and source parity. The other editions retain their prior contents. These checks cover local vanilla rendering. Owner art review and competitive match testing remain open.
