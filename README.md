# RafayShhh Minecraft Resource Pack Studio

A maintainable workspace for original Minecraft Java resource packs by RafayShhh. The initial 1.8.9 Bedwars editions demonstrate a reproducible pixel-art workflow; all are **development samples**, not finished releases.

## Packs

| Pack | Minecraft | Resolution | Status |
|---|---|---:|---|
| RafayShhh Bedwars | 1.8.9 | 8x8 | Development |
| RafayShhh Bedwars | 1.8.9 | 16x16 | Development |
| RafayShhh Bedwars | 1.8.9 | 32x32 | Development |

Each includes one wool sample, oak planks, a short diamond sword, and an original pack icon. Native previews: [8x8](previews/RafayShhh-8x8-Bedwars-1.8.9.png), [16x16](previews/RafayShhh-16x16-Bedwars-1.8.9.png), [32x32](previews/RafayShhh-32x32-Bedwars-1.8.9.png). These are generated art previews, not screenshots of Minecraft.

## Compatibility and installation

Target: Minecraft Java 1.8.9, resource pack format 1. Copy a built ZIP from `Builds/` into `.minecraft/resourcepacks`, open **Options → Resource Packs**, and activate it. The ZIP root contains `pack.mcmeta`, `pack.png`, and `assets/`. No Minecraft runtime test has been performed.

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
- `Gallery/`: generated previews and future in-game screenshots
- `Builds/`: reproducible ZIPs and checksums (ignored by Git)

## Contributing and licensing

See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensing applies to original tooling only. Pack artwork licensing is **pending owner decision**; do not redistribute artwork or infer third-party rights until that decision is recorded. No Minecraft default textures are included.

## Roadmap

1. Review the three visual directions in-game on Java 1.8.9.
2. Expand approved samples across Bedwars blocks, ores, core items, particles, and GUI.
3. Publish only after artwork licensing and full visual QA are resolved.

## Credits

Original pixel art and tooling: RafayShhh project workspace. Minecraft is a trademark of Mojang Studios; this project is unofficial.

