# RafayShhh 32x32 Bedwars

Minecraft Java **1.8.9**, **pack_format 1**. Development artwork: 233 gameplay texture paths, matching the completed 8x8/16x16 coverage. Provisional pending owner approval; no official release.

Ordinary blocks and items use original native 32x32 drawings. Legacy GUI, armor and entity layouts retain their verified atlas dimensions. Dedicated compass, low-fire and liquid animations preserve legacy timing. Includes the official crimson portrait; no OptiFine, shaders or other pack dependency.

Copy the built ZIP into `.minecraft/resourcepacks` and activate it in Options → Resource Packs. Source manifests and this README are excluded from the ZIP.

Generation: `python -m Tools.bedwars32`; parity: `python -m Tools.bedwars32 --check --previews`. Sources are in `Tools/bedwars32*.py` and `Source/design-specs/32x32/`. See [Phase 8 evidence](../../Documentation/32x32-phase8-report.md) for runtime captures, metrics and limitations. Artwork licensing remains pending repository-owner decision.
