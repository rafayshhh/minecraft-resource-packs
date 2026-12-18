# 8x8 palette and material system

Machine-readable colors are in `Source/palettes/rafayshhh_8x8_master.json`. The JSON groups interface colors, 14 material ramps, and two-tone ramps for all 16 legacy wool colors, with each legacy texture identifier recorded in the palette. The 1.8.9 name `silver` is Minecraft’s light-gray team color; `gray` remains the darker gray. For the exact released wool ramps, see the [combat and wool definitions](../Source/design-specs/8x8/combat-assets.json).

## Why the palette works

The charcoal interface reduces the amount of high-energy color in view during long sessions. Cyan diamond and green emerald remain distinct by both hue and value. Iron is a cool neutral, while gold has a warm bright center and brown shadow. Purple obsidian keeps enough chroma to remain visible against the dark interface. The 16 team bases span neutral, warm, cool, and earth hues; adjacent comparisons are generated in `Gallery/previews/8x8-concepts/wool-team-colors.png`.

White (`#E9E8DD`) is slightly warm and brighter than silver (`#AEB4B9`). Gray (`#707781`) is mid-value, black (`#30343B`) is dark but not identical to interface ink. Red (`#D84848`) is cooler and darker than pink (`#E895AA`). Blue (`#456FD0`) and cyan (`#3EABB0`) differ in both hue and lightness. Green (`#4C9A55`) and lime (`#83C84B`) differ in value and yellow content. Purple (`#8058B4`) and magenta (`#C85C9D`) separate by hue and brightness. Orange (`#E98435`) and yellow (`#E9C94B`) retain distinct hue while avoiding maximum saturation.

The comparisons are digital previews; they do not claim complete color-vision accessibility under every display, shader, or lighting condition. Confirm color recognition in-game and avoid relying only on hue for critical item identity.

## Preview command

Run `python -m Tools.artwork_concepts` to validate and render the current palette and concept boards.
