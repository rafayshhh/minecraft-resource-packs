# Phase 5 · Competitive GUI and effects

The 1.8.9 8x8 development pack adds 24 original PNGs and seven sidecars. The 209 previous textures and official portrait are byte-identical in the built ZIP. Artwork is provisional.

| Area | Implemented |
|---|---|
| HUD | Nine charcoal slots, crimson selection, compact inverse-blend crosshair, health and damage states, absorption, hunger, armor, air, experience and mount indicators |
| Containers | Survival and creative inventories, tabs and search, variable-row chest menus, crafting, furnace, dispenser/dropper and hopper |
| PvP | Two low-fire strips, crit and enchanted crit, potion, smoke, flame, explosion, interaction particles and filtered glint |
| Environment | Still and flowing water and lava, sun, eight moon phases and tiled clouds |

**Compatibility.** Direct lookups in the local vanilla JAR supplied the path, dimensions and timing for every new texture. Six animated strips keep the original frame order and ticks. The glint sidecar preserves filtering. Art is generated from original drawing sources. GUI titles use a light backing under the client's dark text. Chest rendering joins a variable-height upper slice to a 96-pixel lower slice beginning at atlas row 126. [Chest renderer](https://github.com/Marcelektro/MavenMCP-1.8.9/blob/master/src/main/java/net/minecraft/client/gui/inventory/GuiChest.java) · [Inventory renderer](https://github.com/Marcelektro/MavenMCP-1.8.9/blob/master/src/main/java/net/minecraft/client/gui/inventory/GuiInventory.java)

**Visual QA.** Compare the previous and current interfaces in the [side-by-side client captures](../Gallery/previews/8x8-phase-5/in-game-comparison.png). The [HUD](../Gallery/previews/8x8-phase-5/hud.png), [container](../Gallery/previews/8x8-phase-5/containers.png) and [effects](../Gallery/previews/8x8-phase-5/effects.png) boards show native coordinates, enlarged indicators and tiled animation samples.

**Runtime.** An isolated unmodified 1.8.9 client loaded the final ZIP and rebuilt its 512×256 block/item atlas on resource reload. Logs showed no missing texture or animation errors. The framebuffer captures cover survival HUD states and XP, air underwater, health absorption, armor, inventory labels, three- and six-row chests, creative building blocks, four workstations, low fire, hit particles, liquid frames and the crosshair over red, blue and black wool. In-game review caught the survival crafting label extending below its backing. The corrected atlas was rebuilt and recaptured. An eight-chunk run also captured the sun, full moon and clouds. See the [full-resolution gallery](../Gallery/screenshots/8x8-phase-5/).

**Local checks.** All 46 tests passed. Both art generators checked source parity, all three packs validated and built, and repeated builds produced identical ZIP bytes. The 16x16 and 32x32 pack sources have no changes. The [performance audit](8x8-performance-audit.md) compares storage and decoded footprint. Live server play, controlled frame timing and owner approval remain open.
