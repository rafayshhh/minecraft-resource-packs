# RafayShhh Minecraft Resource Pack Studio

A maintainable workspace for original Minecraft Java resource packs by RafayShhh. The initial 1.8.9 Bedwars editions demonstrate a reproducible pixel-art workflow; all are **development samples**, not finished releases.

## Packs

| Pack | Minecraft | Resolution | Status |
|---|---|---:|---|
| RafayShhh Bedwars | 1.8.9 | 8x8 | Development |
| RafayShhh Bedwars | 1.8.9 | 16x16 | Development |
| RafayShhh Bedwars | 1.8.9 | 32x32 | Development |

The 8x8 development pack contains 209 gameplay textures and the official crimson portrait icon. See the [Phase 4 gallery](Gallery/previews/8x8-phase-4/), [Minecraft screenshots](Gallery/screenshots/8x8-phase-4/) and [coverage report](Documentation/8x8-phase-4-report.md). See the [armor and interaction checks](Documentation/8x8-armor-design.md) for the latest extension. The [16x16](Gallery/previews/RafayShhh-16x16-Bedwars-1.8.9.png) and [32x32](Gallery/previews/RafayShhh-32x32-Bedwars-1.8.9.png) editions remain sample packs.

## Compatibility and installation

Target: Minecraft Java 1.8.9, resource pack format 1. Copy a built ZIP from `Builds/` into `.minecraft/resourcepacks`, open **Options → Resource Packs**, and activate it. The ZIP root contains `pack.mcmeta`, `pack.png`, and `assets/`. The 8x8 ZIP has been tested in vanilla Java 1.8.9.

## Development

Requires Python 3.10+ and Pillow; pytest is needed for tests. Install with `python -m pip install -e .[dev]`. Commands:

```sh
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

See the [development roadmap](Documentation/roadmap.md) for armor, GUI and effects work.

## Credits

Original pixel art and tooling: RafayShhh project workspace. Minecraft is a trademark of Mojang Studios; this project is unofficial.

