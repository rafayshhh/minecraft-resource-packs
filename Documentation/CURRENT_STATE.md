# Current state — RafayShhh Bedwars

**Milestone:** Phase 9 collection review and release preparation. All editions target Java 1.8.9, pack format 1; no official release. Artwork approval and licensing are pending.

**Starting checkpoint:** `f8621717dca56ebd083aa92f4a9b5b6292e7fdc3`. Phase 9 preserves all pack payloads and ZIP hashes; consult Git for the completion commit.

| Verified result | 8x8 | 16x16 | 32x32 |
|---|---:|---:|---:|
| Gameplay textures | 233 | 233 | 233 |
| ZIP bytes | 103,330 | 109,190 | 131,805 |
| Decoded gameplay texels | 988,096 | 1,069,312 | 1,478,656 |
| Estimated RGBA bytes | 3,952,384 | 4,277,248 | 5,914,624 |

**Complete target coverage:** combat/tools, resources, team wool, defense/building materials, ores, beds/chests, five armor sets, HUD/common containers, low fire, particles/glint, liquids and sky. Other vanilla assets remain fallback. Ordinary artwork is native; specialized original legacy atlases are shared.

**Phase 9 findings:** exact 233-path parity, identical branding pixels, matching animation/filter metadata and 33 identical specialized atlases. No demonstrated artwork defect; no texture regeneration. Targeted comparison boards: `Gallery/previews/collection/`. Draft release: `Documentation/joint-release-draft.md`.

**Validation:** 61 tests passed, including the collection contract check. Independent rebuilds retain all checkpoint hashes. Final generator checks and all three pack builds passed. [Validate CI](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/validate.yml) · [Build CI](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/build.yml).

**Runtime:** all three ZIPs retain genuine isolated 1.8.9 evidence. Phase 8 covered scale-1 menus with all six row counts, equipment/tint, items, blocks/beds, effects, liquids and reload. Phase 9 reused this evidence; no blanket multiplayer approval.

**Performance:** all 40 short calibration samples passed screen/size/focus/position guards. Historical long-run failure not reproduced conclusively. PresentMon 2.6.1 ETW trace creation denied by Windows permissions. No comparative FPS, median/P99, 1% lows, controlled reload latency or memory deltas. See `Documentation/collection-performance.md` and `Documentation/evidence/phase9/`; do not infer FPS from footprint.

**Sources:** `Tools/collection_review.py` (read-only comparison/audit), `Tools/qa/Calibration.java` and `calibrate.py` (isolated diagnostic); bedwars16/32 generators and their design-spec directories remain unchanged. Preserve shared artwork unless a defect warrants a scoped fix.

**Exact next priority:** Phase 10 — owner-operated final QA, approval and licensing, then an explicitly authorized joint release. The [Phase 9 checklist](phase9-report.md#owner-operated-bedwars-checklist) remains pending for every edition. Obtain a valid foreground benchmark session, or explicit owner acceptance of release without performance claims. Do not publish yet.

**Checks:** `python -m Tools.collection_review`, `python -m pytest`, `python -m Tools.validate --all`, `python -m Tools.build --all`, `python -m Tools.texture_audit --all`, `python -m Tools.gameplay_essentials --check`, `python -m Tools.phase5_art --check`, `python -m Tools.bedwars16 --check`, `python -m Tools.bedwars32 --check`.
