# Testing the collection

After [setup](getting-started.md), run these checks from the repository root.

```sh
python -m pytest
python -m Tools.validate --all
python -m Tools.texture_audit --all
python -m Tools.build --all --check-only
python -m Tools.build --all --output dist
```

The first build checks the plan. The second writes three local ZIPs, checks their integrity and creates SHA-256 files. Compare the [archive contents](resource-pack-structure.md) before investigating compression differences.

## Source checks

```sh
python -m Tools.generate_combat_assets --check
python -m Tools.generate_block_assets --check
python -m Tools.gameplay_essentials --check
python -m Tools.bedwars16 --check
python -m Tools.bedwars32 --check
```

These commands check artwork without replacing the pack PNGs. The [collection tests](../Tests/test_collection_review.py) also compare coverage, shared sheets, icons, metadata and gallery copies.

For the [publication audit](../Publication/Verification/METADATA_AUDIT.md#repeat-locally), use the six official files in `Builds/`. Run `python -m Tools.publication_audit` from a Git checkout.

## In Minecraft

Load one ZIP in Java 1.8.9, check the portrait and description, then inspect the affected items, blocks or interface at the intended GUI scale. Record the pack, client, settings, steps and observations. Keep [controlled offline scenes](../Gallery/in-game/collection/) separate from [multiplayer feedback](owner-signoff.md). Texture memory estimates cannot establish frame rates.
