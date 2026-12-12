# Phase 6 · Competitive and release review

Candidate payload: Phase 5 at `ff7bbf1`, vanilla Java 1.8.9, pack format 1. The source retains the original portrait and provenance records. The ZIP contains 243 entries and only the expected installation roots. Across all 234 PNGs including the icon, the only chunks are IHDR, PLTE, tRNS, IDAT and IEND. Installation instructions in the root README apply directly.

### Competitive checks

The available public Bedwars capture shows the selected sword slot, stack counts and scoreboard at GUI scale 2. A world-wide dither pattern consistent with the vanilla Notch post-processing effect affects that capture. It cannot establish baseline team-color visibility. Owner feedback on combat remains pending.

The chest regression now covers one through six rows and a 163-pixel title backing from the vanilla text origin. Longer or specially formatted server titles can exceed this width. GUI scale multiplies both the slots and text. At 854×480, vanilla can use scale factors 1 and 2. Use at least 960×720 for actual scale 3. Three offline 1024×768 vanilla client runs displayed “BedWars Shop - Quick Buy Items” on the light backing at scales 1, 2 and 3. The crimson selection frame, absorption hearts, health and hunger remained distinguishable in the inspected HUD crops. Player judgment is still needed at the smallest scale.

| Owner match checklist | What to verify |
|---|---|
| Bridging and bed defense | Track the crosshair on bright sky, dark blocks and each team's wool while placing a block on the edge. Identify the bed opening. |
| Sword and bow combat | Count half and full hearts after damage, distinguish hunger, see the selected slot, follow bow draw and distinguish ordinary and enchanted critical hits. |
| Burning and glint | Retain a visible warning and keep the opponent in view. Identify the enchanted weapon while moving. |
| Shopping and inventory | Open a named shop at scales 1, 2 and 3. Read the longest title, price, lore and stack count. Buy and move an item and check the highlighted slot. |
| Armor and team colors | Identify armor material and dyed leather at 8 and 16 blocks. Repeat a wool identification pass in daylight and shade or night. |

Vanilla foliage, specialized containers and uncovered map blocks remain fallback candidates. Collect a specific map or shop example before replacing one. No artwork change or release publication was warranted. Owner sign-off and artwork licensing remain open.

All 46 tests and both generator parity checks passed. All editions validated and built. The candidate reproduces the 103,330-byte Phase 5 ZIP and its SHA-256. See the [footprint and benchmark findings](8x8-performance-audit.md).
