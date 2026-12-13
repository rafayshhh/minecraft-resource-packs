# Phase 10 — v1.0.0 release preparation

Starting checkpoint: `3775518dfc851e0e4f40e9f3908ff266e110b892`. Scope: local candidate staging, final presentation and explicit owner gates. No artwork regeneration, payload change, license change, release tag or public release.

## Prepared candidates

`python -m Tools.prepare_release` uses the existing builder, verifies every result against `release-candidates.json`, then stages three release-named ZIPs and filename-correct SHA-256 sidecars in `Builds/`. A mismatch fails before any new candidate copies are written. Binaries remain ignored by Git. Release labels are filenames only; existing compatible pack descriptions/icons are preserved.

| Candidate | ZIP bytes | SHA-256 |
|---|---:|---|
| `RafayShhh-Bedwars-8x8-1.8.9-v1.0.0.zip` | 103,330 | `b9b4f9ce96079c1bf2022e2f7ada3c47e2e0222df923f8694d8969df0810cb3a` |
| `RafayShhh-Bedwars-16x16-1.8.9-v1.0.0.zip` | 109,190 | `07b846cbdc42987eb23eb5397b7d24f29925fc75a7ebc729827935074117428c` |
| `RafayShhh-Bedwars-32x32-1.8.9-v1.0.0.zip` | 131,805 | `16087266a39f76b70036782c05212ff298fff195f1f658dc2433b29fc297cc5e` |

Each ZIP contains 233 gameplay PNGs plus the icon, pack.mcmeta and legitimate sidecars. Exact baseline hashes preserve the previously verified payload, required PNG chunks and source parity. Pack format remains 1; ZIP roots contain only pack.mcmeta, pack.png and assets. Standalone installability and naming/checksum reproduction have focused tests; an unreviewed hash is rejected.

The first new pinned-hash CI check exposed a previously undocumented portability limit: Git checkout normalizes pack.mcmeta from CRLF to LF, and Linux zlib emits different ZIP compression bytes than this Windows Python 3.15.2 zlib-ng build. Downloaded CI artifacts confirmed that artwork bytes match and only pack.mcmeta line endings differ in uncompressed contents. Existing same-environment determinism tests had not tested fixed hashes across platforms.

No payload or baseline digest was changed to hide this difference. Staging remains strict: incompatible rebuilds fail; `--reviewed-builds` accepts canonical ZIPs only after checking their pinned hashes, exact entry set and current source contents (CRLF/LF equivalence allowed only for pack.mcmeta). This preserves the actual release bytes across platforms without claiming every source rebuild yields that hash. New regression coverage verifies both valid copies and rejection of compressor/hash drift. The final full suite passed **64 tests** after this fix. A future source-only, cross-platform byte-identical release pipeline would require pinned compression and explicit metadata line-ending policy; do not silently replace these candidates.

Initial local validation: **63 tests passed**. Collection review, all-pack validation/build/texture audit, and gameplay/Phase 5/16x16/32x32 source-parity checks passed. Candidate copies match independently rebuilt payloads; no pack files changed.

## Presentation and QA

README now presents the collection, visual differences, feature coverage, genuine screenshot links, comparison boards, installation, honest performance limits and a future-download section with no invented links. The [joint v1.0.0 draft](joint-release-draft.md) contains final candidate names/hashes and explicit pending licensing text. It is local Markdown, not a public GitHub release.

The [owner sign-off sheet](owner-signoff.md) specifies exactly which ZIPs to install, test order, GUI scales, compact combat/bridging/shop/armor/effects/lighting checks and required screenshots/feedback. Every live-play entry remains pending. No public-server automation or account credentials were used.

## Benchmark blocker

The current Windows token is neither elevated nor enabled for Performance Log Users. This is consistent with the prior ETW access-denied error. An owner-approved elevated terminal should resolve that permission requirement; actual trace quality remains unverified. No repeat denied trace or security change was attempted. [Exact owner probe and capture steps](collection-performance.md#phase-10-permission-check).

Average FPS, frame-time median/P99, 1% lows, controlled reload latency and process-memory comparisons remain unavailable. Existing footprints are unchanged and not runtime benchmarks. The owner must authorize a foreground measurement session or explicitly accept proceeding without performance claims.

## Final gate

1. Receive per-edition gameplay evidence/sign-off; fix confirmed defects only.
2. Receive the artwork license choice and portrait/logo scope; draft/apply only those approved terms.
3. Resolve the benchmark session or explicit no-performance-claims acceptance.
4. Obtain explicit authorization to publish **joint v1.0.0 and the tag** after reviewing the final candidates.

No selection is assumed. The MIT tooling license does not cover pack artwork. Suitable options and official license links are on the sign-off sheet. Packaging is ready for owner review; publication is blocked pending these decisions.
