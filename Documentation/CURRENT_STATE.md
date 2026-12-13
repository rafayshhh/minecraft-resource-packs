# Current state — RafayShhh Bedwars

**Milestone:** Phase 10 v1.0.0 candidate preparation. Three standalone Java 1.8.9 packs, pack_format 1. No public release/tag; artwork licensing and owner gameplay sign-off remain pending.

**Starting checkpoint:** `3775518dfc851e0e4f40e9f3908ff266e110b892`. All payload bytes remain unchanged. Consult Git for the preparation commit.

| Candidate | Textures | ZIP bytes | Estimated RGBA bytes |
|---|---:|---:|---:|
| 8x8 v1.0.0 | 233 | 103,330 | 3,952,384 |
| 16x16 v1.0.0 | 233 | 109,190 | 4,277,248 |
| 32x32 v1.0.0 | 233 | 131,805 | 5,914,624 |

**Candidate locations:** `Builds/RafayShhh-Bedwars-{8x8,16x16,32x32}-1.8.9-v1.0.0.zip`, each with a `.sha256` sidecar. `python -m Tools.prepare_release` invokes existing builds and refuses mismatches against `Documentation/release-candidates.json`. Binaries are ignored by Git; staging does not publish/tag.

**SHA-256 (unchanged):**
- 8x8: `b9b4f9ce96079c1bf2022e2f7ada3c47e2e0222df923f8694d8969df0810cb3a`
- 16x16: `07b846cbdc42987eb23eb5397b7d24f29925fc75a7ebc729827935074117428c`
- 32x32: `16087266a39f76b70036782c05212ff298fff195f1f658dc2433b29fc297cc5e`

**Reproducibility limit:** canonical candidates use reviewed Windows Python 3.15.2/zlib-ng bytes and CRLF pack.mcmeta. Linux source builds differ in archive compression and pack.mcmeta line endings; artwork matches. Use `--reviewed-builds PATH` for portable exact-hash staging. It verifies pinned hashes, entry sets and current source bytes, allowing only pack.mcmeta CRLF/LF equivalence. No payload/digest changed; no claim of source-only identical hashes across environments.

**Presentation:** README finalized for candidates; genuine screenshots/comparison boards reused. `Documentation/joint-release-draft.md` is the local v1.0.0 draft with attachment names/checksums, not a public GitHub release. No fabricated download links or performance claims.

**Validation:** 64 tests passed after the portability fix. All earlier pack validation/build/audit and generator-parity checks passed; payloads remain unchanged. Follow-up checks cover strict rejection and verified-archive staging. Candidate staging tests cover deterministic reviewed hashes, correct sidecar filenames and rejection of unreviewed bytes. [Validate CI](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/validate.yml) · [Build CI](https://github.com/rafayshhh/minecraft-resource-packs/actions/workflows/build.yml).

**Runtime:** established isolated 1.8.9 evidence retained for all packs; no unnecessary historical reruns. Owner-operated live gameplay is still pending for every edition. Exact installation order, checks and requested screenshots: `Documentation/owner-signoff.md`.

**Benchmark:** read-only token check confirms no elevation or enabled Performance Log Users membership. Owner-approved elevated PresentMon session should resolve ETW access but capture quality remains unverified. No Windows security/group change or UAC launch. No comparative FPS/frame-time/1% low/reload/memory measurements. Exact manual probe: `Documentation/collection-performance.md#phase-10-permission-check`.

**Licensing:** MIT tooling only. Owner must select custom personal-use/reserved terms, CC BY 4.0, CC BY-NC-SA 4.0 or specify another policy; portrait/logo scope must be explicit. No choice assumed or applied.

**Exact next action:** stop for owner gameplay evidence, artwork/license scope choice and benchmark-session decision (or explicit acceptance of no performance claims). Fix only confirmed defects. After those decisions, obtain separate explicit authorization to publish joint v1.0.0 and its tag. Do not publish yet.

**Sources:** existing bedwars16/32 and shared atlas sources unchanged. New release helper: `Tools/prepare_release.py`. Handoff details: `Documentation/phase10-report.md`; avoid historical reports unless a specific defect requires them.

**Checks:** `python -m Tools.collection_review`, `python -m pytest`, `python -m Tools.validate --all`, `python -m Tools.build --all`, `python -m Tools.texture_audit --all`, `python -m Tools.gameplay_essentials --check`, `python -m Tools.phase5_art --check`, `python -m Tools.bedwars16 --check`, `python -m Tools.bedwars32 --check`, `python -m Tools.prepare_release`.
