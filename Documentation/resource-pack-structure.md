# Inside a Bedwars ZIP

Every [released edition](../Resourcepacks/) has 243 files. Opening the ZIP shows these three entries at the top level.

```text
pack.mcmeta
pack.png
assets/
  minecraft/
    textures/
```

- `pack.mcmeta` supplies format 1 and the edition description.
- `pack.png` is the shared 64 × 64 [portrait](../Gallery/branding/).
- `assets/` holds 233 gameplay PNGs, seven animation sidecars and one glint texture settings file. Each sidecar sits beside its PNG and ends in `.png.mcmeta`.

The source folder also holds `pack.manifest.json` and a README. The [builder](../Tools/build.py) excludes both. A ZIP with a parent directory around the three entries will not have the expected Minecraft layout.
