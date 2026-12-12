# Phase 4 gameplay essentials

Baseline `61270079e73fd531da0f3020f0b1b13efb351d2d` contained 36 gameplay PNGs. The initial Phase 4 build contained 173. The [armor and interaction follow-up](8x8-armor-design.md) brings the current total to 209. The official owner-supplied portrait replaces the cyan badge. All gameplay artwork remains provisional pending owner review.

| New family | PNGs | Coverage |
| --- | ---: | --- |
| Building and timber | 35 | Stone, cobble, four stone-brick finishes, brick, bedrock, dirt, biome-tinted grass, gravel, sand, fired clay, quartz faces, five additional plank species and all six log types with cut ends |
| Dyed materials | 32 | Sixteen stained clays and sixteen stained-glass block faces |
| Ores and storage | 15 | Coal, iron, gold, diamond, emerald, redstone, lapis and nether quartz ores, plus seven storage blocks |
| Tools | 21 | Five tiers each of picks, axes, spades and hoes, plus shears |
| Ranged | 6 | Idle bow, three draw stages, arrow inventory icon and projectile sheet |
| Utilities | 19 | Apples, buckets, pearl, fire charge, four potion components, feather, string, stick, snowball, egg, flint and steel, bread, cooked beef and directional compass |
| Bed and chests | 9 | Six legacy bed faces, inventory bed, standard chest and double-chest UV sheets |

## Review

The Phase 3.1 native and enlarged contact sheet, inventory views and world captures informed the existing-art review. Thirty-two prior textures were preserved, including all five short swords. Four wool colors kept their tuft matrix and received revised ramps. At fixed midnight the blue strip now reads cooler than purple, and cyan is darker and greener than light blue. These remain dark surfaces. The table records mean display RGB over matching 12×38 pixel patches, rounded to whole values.

| Strip | Previous | Phase 4 |
| --- | --- | --- |
| Blue | 9, 15, 46 | 9, 13, 46 |
| Purple | 17, 12, 40 | 22, 12, 39 |
| Cyan | 8, 23, 39 | 5, 19, 33 |
| Light blue | 14, 24, 46 | 17, 26, 50 |

The artist review covered family sheets, native item icons and 4×4 repeats. It led to a silver storage block, distinct mineral faces, a broader axe head and closed log end rings. See the [generated gallery](../Gallery/previews/8x8-phase-4/) and [branding comparison](../Gallery/previews/8x8-phase-4/branding.png).

## Vanilla 1.8.9

The selected ZIP displayed the portrait, pack name and version. In the local daylight world, the pickaxe cleared the crosshair, the four oriented beds joined at the blanket seam, the chest latch faced forward, and translucent glass showed neighboring blocks. The world exposed all eight ores, the wool wall, adjacent timber and mineral surfaces, plus dropped utility items. The inventory showed all five existing swords, potions and tools. A copy of the original midnight world supplied the lighting comparison. The client loaded a 512×512 atlas and logged no missing texture errors.

A local integration harness triggered a resource reload, held the client's use-item binding and captured its framebuffer at 4, 15 and 25 draw ticks. All three native bow models rendered, with increasing draw apparent in both the hand and hotbar. The harness and test saves are development fixtures outside the ZIP. See the [original game captures](../Gallery/screenshots/8x8-phase-4/).

The former milestone records first- and third-person tests for every sword. Exhaustive held views of every new tool, projectile flight, compass heading accuracy, chest opening, potion effects and competitive server play were pending at the initial Phase 4 checkpoint. The third-person camera check in this pass did not yield a usable held-model capture. Server-specific shop mappings remain unverified. This build targets vanilla resources.

## Reproduction and next milestone

Edit the family matrices and variant palettes in `Source/design-specs/8x8/gameplay-essentials.json`. Special UV and compass sources are in `Tools/legacy_sprites.py`. Generate with `python -m Tools.gameplay_essentials` and run the same module with `--check` for non-mutating parity. The pre-existing combat and defense generators still own their original assets. Use `python -m Tools.phase4_previews` to regenerate the gallery from the pack and baseline Git revision.

The follow-up completes equipped armor, dye overlays and inventory icons. Stained-pane edge strips, trapped/ender/holiday chests and specialized map variants continue to use vanilla assets. Interface and effects follow the [roadmap](roadmap.md). The [performance audit](8x8-performance-audit.md) gives measured asset sizes and a runtime benchmark procedure.

Baseline validation passed 37 tests. Phase 4 passed 40 tests and all three source parity checks. All editions validated and built. A second build matched the tested ZIP byte for byte. Its 176 entries comprise two root pack files, 173 gameplay PNGs and the compass metadata. The full-resolution portrait, previews and editable sources stay outside the ZIP.
