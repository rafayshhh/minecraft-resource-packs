# v1.0.0 candidate — owner sign-off

**Status: all owner gameplay checks, artwork licensing and publication authorization are pending.** This is one checklist for all three editions. Offline captures do not close these items.

## Install and test

Use the local files in `Builds/`, in this order:

1. `RafayShhh-Bedwars-8x8-1.8.9-v1.0.0.zip`
2. `RafayShhh-Bedwars-16x16-1.8.9-v1.0.0.zip`
3. `RafayShhh-Bedwars-32x32-1.8.9-v1.0.0.zip`

Copy the ZIPs into `.minecraft/resourcepacks`, keeping them zipped. Activate **one edition at a time** in Java 1.8.9. Start at **GUI scale 1**, then repeat the HUD/shop check at your normal scale. Keep the server/map/settings as consistent as practical. You operate the server session; no credentials are needed by the development tools.

| Test | What to do | 8x8 | 16x16 | 32x32 |
|---|---|---|---|---|
| Combat | Use sword and all bow draw stages; check aim visibility and item recognition | Pending | Pending | Pending |
| Bridging/defense | Bridge with wool, identify nearby teams, place/break common defense blocks and check the bed | Pending | Pending | Pending |
| Teams/lighting | Compare team wool in daylight and darkness, particularly blue/cyan, lime/green, red/pink | Pending | Pending | Pending |
| Shops/inventory | Buy items, manage stacks, read counts/prices/tooltips and long titles in small/large menus | Pending | Pending | Pending |
| Armor | Identify leather dyes, chain, iron, gold and diamond at ordinary combat distance | Pending | Pending | Pending |
| Crosshair | Aim against bright sky, dark defense and differently colored wool | Pending | Pending | Pending |
| Fire/hit feedback | Observe burning, critical hits and enchanted items; keep feedback visible without blocking aim | Pending | Pending | Pending |
| HUD | Take damage, heal and lose hunger; check health, absorption if available, hunger, armor and selected slot | Pending | Pending | Pending |

## Send back this evidence

For **each edition**, send:

- One GUI-scale-1 shop/inventory screenshot with item counts and a readable title/tooltip.
- One first-person combat/HUD screenshot showing the held weapon and armor or another player at combat distance.
- One daylight and one dark-scene wool/bridging screenshot (a similar view helps comparison).
- Brief pass/fail notes for low fire, critical particles, glint and health/hunger; include a screenshot or short clip for any failure.

Feedback format: `Edition | server/map | GUI scale | test | pass/fail | observed issue | screenshot/clip`. Capture defects before changing settings. Avoid sharing private chat or account information. You can report `not encountered` for unavailable states; those checks remain pending rather than assumed passed.

## Benchmark decision

The current process is not elevated and has no enabled Performance Log Users membership. A standard elevated session should satisfy PresentMon's ETW permission requirement, but it does not guarantee valid OpenGL measurements. Choose either an owner-approved elevated foreground calibration followed by the full protocol, or proceed without any performance claim after explicitly accepting that limitation. [Exact permission check and capture instructions](collection-performance.md#phase-10-permission-check).

## Artwork license decision

No option is selected or applied. The MIT tooling license remains separate.

| Option | Intended permission |
|---|---|
| **Custom personal-use terms / reserved rights** | Allow playing with the packs while reserving redistribution, modifications and commercial artwork reuse unless separately permitted. Exact text must be drafted and approved before release. |
| **CC BY 4.0** | Permit redistribution and adaptations, including commercial use, with credit, a license link and change notices. [Official terms](https://creativecommons.org/licenses/by/4.0/) |
| **CC BY-NC-SA 4.0** | Permit attributed noncommercial redistribution/remixes; distributed adaptations use the same license. [Official terms](https://creativecommons.org/licenses/by-nc-sa/4.0/) |

Creative Commons grants cannot be revoked for recipients who comply. Confirm that you control the rights being licensed. Also specify whether the portrait/logo is included or remains reserved separately; do not imply a trademark endorsement grant. This document lists choices and does not enact a license.

## Publication gate

Required owner decisions:

- Approve each edition after gameplay QA, or identify specific defects to fix.
- Select artwork terms and explicitly define portrait/logo scope.
- Resolve the benchmark session or explicitly accept release without performance claims.
- After any resulting edits and final checks, explicitly authorize **publishing joint v1.0.0 and its release tag**.

Choosing a license or approving gameplay alone is not publication authorization. No public release or tag has been created.
