# Phase 9 — collection polish and release-readiness review

Starting commit: `f8621717dca56ebd083aa92f4a9b5b6292e7fdc3`. Java 1.8.9, pack format 1. No official release or licensing change.

## Findings and changes

No confirmed artwork/rendering defect was found in the targeted comparison. All 699 gameplay files and three ZIP hashes are preserved. No textures were regenerated. The 8px edition deliberately uses coarser clusters; 16px has broader blade facets, and 32px uses a slimmer inset sword silhouette. The five materials remain distinguishable across editions. These are owner-review choices, not automatically defects.

A read-only collection audit verifies exact 233-path parity, identical portrait pixels, matching animation/filter metadata and 33 pixel-identical specialized GUI/entity/armor/particle/environment/glint atlases. Native generators remain independently editable. The new regression test protects these contracts. Side-by-side boards show enlarged sprites and 16px inventory views: [combat/bow stages](../Gallery/previews/collection/combat.png), [team materials/defense](../Gallery/previews/collection/materials.png), [resources/utilities](../Gallery/previews/collection/resources.png), [armor](../Gallery/previews/collection/armor.png).

The selected boards retain red/blue/lime/cyan/pink identity, warm wood/gold versus cool iron/diamond, dark obsidian versus pale end stone, and readable resource silhouettes. Equipped armor and GUI pixels are shared; existing isolated captures establish rendering, not every combat situation. No basis was found for resizing legacy atlases or removing animation frames. Transparency and compression changes would risk reviewed visuals without demonstrating a runtime benefit.

Prepared a [collection presentation](../Gallery/previews/collection/presentation.png), accurate installation/compatibility wording and [joint-release draft](joint-release-draft.md). Existing genuine screenshots are reused; no synthetic gameplay evidence was created.

## Performance and validation

| Edition | Textures | ZIP bytes | Texels | Estimated decoded RGBA bytes |
|---|---:|---:|---:|---:|
| 8x8 | 233 | 103,330 | 988,096 | 3,952,384 |
| 16x16 | 233 | 109,190 | 1,069,312 | 4,277,248 |
| 32x32 | 233 | 131,805 | 1,478,656 | 5,914,624 |

The old combined calibration guard is now instrumented by screen class, framebuffer/display size, focus/visibility and camera position. Forty short-calibration samples passed. The historical long-run failure was not reproduced or explained conclusively. PresentMon trace startup was denied by ETW permissions, so no comparative FPS, median/P99, 1% low, controlled reload-time or memory result is claimed. Exact retry procedure and raw evidence: [shared performance report](collection-performance.md).

61 automated tests passed. All packs validate/build and gameplay, Phase 5, 16x16 and 32x32 source-parity checks passed. Final repository checks cover source parity, metadata, all packs, ZIP contents/determinism and texture audits. No development files enter the ZIPs. PNG chunks remain limited to required image/palette/transparency chunks. Existing payload hashes are recorded in `evidence/phase9/integrity.json`.

## Owner-operated Bedwars checklist

Run the same checklist once per edition; record **8x8 / 16x16 / 32x32**, server/map, date, GUI scale and pass/fail with screenshots for defects. Every live-match item below remains **pending**. Use GUI scale 1 first, then the owner's normal scale. Do not automate public-server gameplay or share credentials.

| Check | What to confirm |
|---|---|
| Bridging | Block edge/placement recognition while moving; wool distinguished from void, sky and neighboring teams |
| Sword and bow | Held blade does not obstruct aiming; charge stages distinguishable; arrows, critical and enchanted hits remain visible |
| Shops and inventory | Counts/prices/tooltips and long titles readable; selection clear; small and large chest menus align |
| Bed defense | Wool, wood, glass, end stone and obsidian recognizable quickly; bed faces/legs and chest lids render correctly |
| Armor | Leather dyes and chain/iron/gold/diamond distinguishable at realistic combat distance; no missing layers |
| Team colors | All team colors recognizable in daylight and darkness; specifically compare blue/cyan, lime/green and pink/red |
| Fire and particles | Burning remains visible without hiding aim; smoke/explosion/potion feedback remains useful during combat |
| HUD | Damage, healing, absorption, hunger, armor, XP, hotbar and relevant status states recognizable at scale 1 |
| Crosshair and lighting | Crosshair usable against bright sky, dark defense and different wool; test daylight and nighttime |
| Stability | Reload and reconnect; watch for missing textures, broken animations and server resource-pack overrides |

Existing local evidence includes all six chest row counts at scale 1, equipped armor/dyes, first/third-person items, low fire, particles, liquids and reload. It does not close these multiplayer checks. Darkness/bridging/fast combat recognition and additional GUI scales require owner evaluation; no blanket competitive approval is asserted.

## Release readiness

Technically packaged development candidates, **not approved for publication**. Remaining gates: owner visual approval of each edition, the live-match checklist, a valid controlled benchmark session (or an explicit owner decision to release without performance claims), and explicit artwork licensing. No artwork license change is inferred from tooling licensing.

Next milestone: **Phase 10 — final owner approval and joint release**, after the gates above. Publish only when explicitly authorized; attach three independent ZIPs and checksums using the prepared draft.
