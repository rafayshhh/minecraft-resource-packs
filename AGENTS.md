# Repository instructions

- Read `Documentation/CURRENT_STATE.md` first. Use it to identify the milestone, verified baseline and next priority. Read only relevant sources and roadmap entries. Avoid full repository rescans and routine rereading of historical reports. Preserve completed artwork and update the handoff after every milestone.

- Keep distributable packs independently installable and scoped to their Minecraft version.
- For Minecraft Java 1.8.9, use `pack_format: 1` and legacy paths such as `textures/blocks` and `textures/items`; verify names before adding assets.
- Keep source manifests and development-only files out of ZIPs. ZIP root must contain `pack.mcmeta`, `pack.png`, and `assets/`.
- Do not copy vanilla or third-party textures without documented rights. Original artwork is All Rights Reserved under `ARTWORK-LICENSE.md`; preserve its limited gameplay permissions and the existing MIT tooling/documentation scope.
- Keep artwork original, deterministic, native-resolution, and visually reviewed; do not claim in-game or performance verification without evidence.
- Run `python -m pytest`, `python -m Tools.validate --all`, and `python -m Tools.build --all` after relevant changes.
- Treat generated files in `Builds/` and `Gallery/previews/` as reproducible outputs.

- For RafayShhh 8x8 art, follow `Documentation/8x8-pixel-art-guidelines.md`; keep matrices in `Source/design-specs/8x8/concepts/` and colors in `Source/palettes/rafayshhh_8x8_master.json`. Render review boards with `python -m Tools.artwork_concepts`. Concept status is not approval.

- Prioritize quality over asset count. Batch relevant reads, inspect native, enlarged and tiled artwork, and retain editable production matrices. Check parity before regenerating assets. Keep unrelated editions intact. Review the diff, validate, commit and push completed milestones when requested.
