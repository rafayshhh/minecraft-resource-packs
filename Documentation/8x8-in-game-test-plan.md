# Minecraft Java 1.8.9 manual test plan

No Minecraft session was run for Phase 2. For a repeat check, use the [official 8×8 ZIP](../README.md#downloads). See [owner testing](owner-signoff.md) for the released collection. Record the exact client, launcher, resolution, GUI scale, and enabled mods. Do not infer FPS changes.

## Setup

1. Copy the ZIP into `.minecraft/resourcepacks/` and launch Java Edition 1.8.9.
2. Open Options → Resource Packs and confirm the pack appears with its icon and no compatibility warning beyond the normal target-version behavior.
3. Enable the pack and check the client log for missing or malformed resource warnings.

## Tests and pass criteria

- **Inventory:** obtain wood, stone, iron, gold, and diamond swords plus diamond, emerald, iron ingot, and gold ingot. Pass if each icon loads, remains recognizable at native UI scale, and transparent margins are clean.
- **Hotbar:** place the five swords and four resource items in adjacent slots. Pass if materials are distinguishable and slot selection remains obvious.
- **First person:** view each sword in first-person and third-person, including attack swings. Pass if blade visibility is comfortable and does not cover the crosshair or target more than expected for vanilla item rendering. No altered item model is claimed.
- **Dropped items:** drop each item on stone, wool, end stone, and obsidian. Pass if icon silhouettes remain visible and no transparent-edge artifacts appear.
- **Wool:** place all 16 wool colors in adjacent rows and build a long bridge/wall. Pass if the colors are distinct, tile edges do not show a repeating grid, and surfaces stay comfortable to view.
- **Legacy loading:** inspect logs/resource reload for missing-texture messages. Pass if all five swords, four resources, and 16 wool assets resolve under the verified 1.8.9 paths.
- **Distribution:** activate the ZIP directly. Pass if root metadata/icon/assets load without nested-folder issues.

Record each as Pass/Fail/Not tested, attach genuine screenshots only, and file issues with the exact asset path. The test must not be described as completed until performed.
