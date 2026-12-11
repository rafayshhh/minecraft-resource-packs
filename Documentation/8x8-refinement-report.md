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

Owner review should focus on guard size in motion, the visibility of wool tufts over a long bridge, and the contrast between obsidian and black wool in low light. Held views for the other four swords, night lighting, competitive match play and performance measurements remain untested.

## Reproduction and checks

The original editable matrices live in `Source/design-specs/8x8/combat-assets.json` and `block-assets.json` in the same directory. The block generator checks the committed verified 1.8.9 paths and manifest coverage offline. Supply `--jar PATH` or `MINECRAFT_1_8_9_JAR` for an additional read-only archive lookup. Seven missing block-face reference entries were added using dimensions read directly from the local JAR. Generator tests exercise temporary pack copies.

Baseline parity passed for 25 combat outputs and 11 defense faces, and the baseline suite passed 36 tests. Final parity passed for both groups, including block checks with and without the JAR. Final suite passed 37 tests. All three editions passed validation, texture audit and deterministic archive checks. The 8x8 ZIP contains 38 entries under the expected roots, comprising metadata, badge and the 36 gameplay textures. The other editions have no source or artwork changes.
