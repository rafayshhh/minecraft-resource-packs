# 8x8 Bedwars artwork refinement

Compared the active pack with commit `5b0299a08669fc12c0676b06445afe4d56e99d6d`. All 36 gameplay textures changed. The 64×64 cyan R badge stayed because its open counter and stepped leg read at 16 pixels. The pack description now reads “RafayShhh 8x8 Bedwars 1.8.9”. The pack retains format 1.

| Assets | Baseline observation | Selected refinement |
| --- | --- | --- |
| Five swords | Handle and blade merged at inventory size. | An 11×11 silhouette on the existing 16×16 canvas gives the guard room to cross the blade. Wood and stone break up the blade highlight. Iron, gold and diamond carry a longer bevel. |
| Sixteen wool colors | Clear team colors, flat surfaces. | Compared solid, shadow-only and three-tone clusters. The third treatment gives nearby wool a fiber texture while distant colors still read as broad fields. Kept the base dyes and legacy names. |
| Diamond and emerald | Shapes were nearly identical. | Wide crown and pointed pavilion for diamond, tall clipped corners for emerald. Color and silhouette both distinguish the drops. |
| Iron and gold ingots | The central stripe read like a slot. | Raised top plane, lit lip and darker end. The same casting shape connects the pair. |
| End stone, obsidian and oak | Isolated flecks repeated conspicuously. Oak had no board divisions. | Shallow mineral pits, fractured violet planes and staggered plank joints give each surface a different structure. |
| Glass and ladder | Uniform borders and narrow rungs flattened their form. | Broken glass reflections leave a visible frame. Two-tone ladder rungs have a lit edge and a shaded underside. |
| Sandstone and TNT | Sandstone lacked directional bedding. The TNT band read as a black slot. | Fine strata link sandstone faces. Four red charges align across the TNT top and bottom, with a small fuse and simple binding marks. |

## Review evidence

Open the [complete baseline](../Gallery/previews/8x8-refinement/complete-before.png), [complete refinement](../Gallery/previews/8x8-refinement/complete-after.png) and [eleven-sheet gallery](../Gallery/previews/8x8-refinement/). The review included native icons, nearest-neighbor enlargements, light and dark surrounds, item overlays, 4×4 repeats and generated cube views. Rebuild the sheets from the repository root with `python -m Tools.generate_refinement_previews`. The generator retrieves baseline pixels from Git.

The installed vanilla 1.8.9 client loaded the built ZIP in an isolated game directory. Two local Creative worlds exposed all 16 wool colors, a bridge, adjacent defense materials, TNT and sandstone tops and undersides, glass cutouts and the mounted ladder. All nine item icons appeared in inventory and hotbar. All four resources appeared as drops. The diamond sword was inspected in first and third person. The client log confirmed the ZIP was active and showed no missing-texture errors. See the [original Minecraft screenshots](../Gallery/screenshots/8x8-refinement/).

### Held swords in Minecraft 1.8.9

In the daylight Creative world, all four swords left the crosshair and bridge ahead clear. The crossguard was visible at the lower-right edge in first person. From the front-facing third-person camera the blade appeared nearly edge-on. Material color was easier to read than guard shape at that distance.

| Sword | First person | Third person | Observation |
| --- | --- | --- | --- |
| Wood | [Held view](../Gallery/screenshots/8x8-refinement/wood-first-person.png) | [Avatar view](../Gallery/screenshots/8x8-refinement/wood-third-person.png) | The warm brown blade stayed distinct against grass. Its grip blended most with the avatar’s hand. |
| Stone | [Held view](../Gallery/screenshots/8x8-refinement/stone-first-person.png) | [Avatar view](../Gallery/screenshots/8x8-refinement/stone-third-person.png) | The subdued gray edge was visible in hand. It appeared darker than iron in both views. |
| Iron | [Held view](../Gallery/screenshots/8x8-refinement/iron-first-person.png) | [Avatar view](../Gallery/screenshots/8x8-refinement/iron-third-person.png) | The pale bevel separated the silver blade from the gray shadow even at avatar scale. |
| Gold | [Held view](../Gallery/screenshots/8x8-refinement/gold-first-person.png) | [Avatar view](../Gallery/screenshots/8x8-refinement/gold-third-person.png) | The yellow edge and amber shadow made gold easy to distinguish from wood in both views. |

### Wool at midnight

In a separate Creative world, the clock was held at tick 18000. All 16 wool strips faced the same direction under open sky with no placed lights. In the screenshot, left to right, they are black, red, green, brown, blue, purple, cyan, light gray, gray, pink, lime, yellow, light blue, magenta, orange and white. Compare the [midnight wall](../Gallery/screenshots/8x8-refinement/wool-midnight.png) with the [daylight color wall](../Gallery/screenshots/8x8-refinement/color-and-face-study.png).

Black, gray, light gray and white kept their brightness order. Red and orange retained a visible hue difference. Lime was lighter than green, and pink was lighter than magenta. Blue and purple were harder to tell apart, as were cyan and light blue. At this light level the fiber detail largely disappeared. Inspecting central patches in the original screenshot confirmed how narrow some differences were: cyan averaged RGB (8, 23, 39) and light blue (14, 24, 46).

The client log confirmed the active pack, and the installed test ZIP matched the development build byte for byte. The screenshots are original 854×480 Minecraft captures. Owner review should focus on third-person material recognition and the cool wool colors in low light. Competitive match performance and player preference remain open.

## Reproduction and checks

The original editable matrices live in `Source/design-specs/8x8/combat-assets.json` and `block-assets.json` in the same directory. The block generator checks the committed verified 1.8.9 paths and manifest coverage offline. Supply `--jar PATH` or `MINECRAFT_1_8_9_JAR` for an additional read-only archive lookup. Seven missing block-face reference entries were added using dimensions read directly from the local JAR. Generator tests exercise temporary pack copies.

Baseline parity passed for 25 combat outputs and 11 defense faces, and the baseline suite passed 36 tests. Final parity passed for both groups, including block checks with and without the JAR. Final suite passed 37 tests. All three editions passed validation, texture audit and deterministic archive checks. The 8x8 ZIP contains 38 entries under the expected roots, comprising metadata, badge and the 36 gameplay textures. The other editions have no source or artwork changes.
