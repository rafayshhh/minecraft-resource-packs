# Pack tools

Run these modules from the repository root after [setup](../Documentation/getting-started.md). Python and Pillow handle the images, and pytest runs the test suite.

| Command | Purpose |
|---|---|
| `python -m Tools.validate --all` | Check manifests, metadata, paths and image dimensions. |
| `python -m Tools.texture_audit --all` | Review texture coverage and estimated image memory. |
| `python -m Tools.build --all --check-only` | Inspect the archive plan without writing files. |
| `python -m Tools.build --all --output dist` | Build local ZIPs and SHA-256 files in `dist/`. |
| `python -m Tools.publication_audit` | Check tracked images, official files in `Builds/` and the publication indexes. |

## Artwork and gallery

- [Source checks](../Documentation/testing-guide.md) compare generated artwork with the committed PNGs. Use `--check` for verification.
- `python -m Tools.artwork_concepts` renders the [8×8 matrices](../Source/design-specs/8x8/concepts/) into [concept boards](../Gallery/previews/8x8-concepts/).
- `python -m Tools.publication_art` rebuilds the seven gallery masters using the [documented inputs](../Publication/Verification/METADATA_AUDIT.md#repeat-locally).
- `python -m Tools.collection_review` checks edition parity and updates only the five legacy image copies. After visual review, [refresh the indexes](../Publication/Verification/METADATA_AUDIT.md#repeat-locally).

See [build and release](../Documentation/build-and-release.md) before using `Tools.prepare_release` or writing to `Builds/`.
