# RafayShhh Minecraft Resource Pack Studio

A maintainable workspace for original Minecraft Java resource packs by RafayShhh. The 1.8.9 Bedwars editions use a reproducible pixel-art workflow. Artwork remains **provisional pending owner approval**; no official release has been published.

## Packs

| Pack | Minecraft | Resolution | Status |
|---|---|---:|---|
| RafayShhh Bedwars | 1.8.9 | 8x8 | Development |
| RafayShhh Bedwars | 1.8.9 | 16x16 | Development |
| RafayShhh Bedwars | 1.8.9 | 32x32 | Development |

The 8x8 development pack contains 233 gameplay textures, including the competitive HUD, container interfaces and PvP effects. The [Phase 5 report](Documentation/8x8-phase-5-report.md) links the artwork boards and vanilla client captures. Start development from the [current handoff](Documentation/CURRENT_STATE.md). The 16x16 development pack now matches all 233 gameplay paths with native block/item artwork and verified legacy atlases. See its [implementation and runtime evidence](Documentation/16x16-phase7-report.md). The 32x32 edition now also covers all 233 paths with original native blocks/items and integer-driven animations. See its [Phase 8 report and runtime evidence](Documentation/32x32-phase8-report.md). All three editions are independently installable development packs awaiting joint review and approval.

## Compatibility and installation

Target: Minecraft Java 1.8.9, resource pack format 1. Copy a built ZIP from `Builds/` into `.minecraft/resourcepacks`, open **Options → Resource Packs**, and activate it. The ZIP root contains `pack.mcmeta`, `pack.png`, and `assets/`. All three ZIPs have been tested in isolated Java 1.8.9 clients.

## Development

Requires Python 3.10+ and Pillow; pytest is needed for tests. Install with `python -m pip install -e .[dev]`. Commands:

```sh
python -m Tools.bedwars16 --check --previews
python -m Tools.bedwars32 --check --previews
python -m Tools.validate --all
python -m Tools.build --all
python -m Tools.generate_previews --all
python -m Tools.texture_audit --all
python -m pytest
python -m Tools.create_pack --name "RafayShhh Skywars" --version 1.8.9 --resolution 16
```

See [getting started](Documentation/getting-started.md), [architecture](Documentation/architecture.md), and [development guide](Documentation/development-guide.md).

## Layout

- `Resourcepacks/`: self-contained distributable source packs and manifests
- `Source/`: shared art direction, palette notes, and source guidance
- `Tools/`: deterministic image, preview, validation, build, audit, and scaffolding tools
- `Tests/`: automated structural and reproducibility checks
- `Documentation/`: contributor and technical guidance
- `Gallery/`: generated previews and genuine in-game screenshots
- `Builds/`: reproducible ZIPs and checksums (ignored by Git)

## Contributing and licensing

See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensing applies to original tooling only. Pack artwork licensing is **pending owner decision**; do not redistribute artwork or infer third-party rights until that decision is recorded. No Minecraft default textures are included.

## Roadmap

See the [development roadmap](Documentation/roadmap.md) for three-edition consistency, controlled benchmarks and joint release requirements.

## Credits

Original pixel art and tooling: RafayShhh project workspace. Minecraft is a trademark of Mojang Studios; this project is unofficial.

