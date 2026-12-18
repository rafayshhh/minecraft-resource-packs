# Build and release

Run `python -m Tools.build --all`; archives and SHA-256 files appear in ignored `Builds/`. Review ZIP listing and validation. The owner approved the [stable GitHub release](../README.md#downloads) and [artwork terms](../ARTWORK-LICENSE.md). For distribution, match the published hashes in [release records](release-candidates.json). Compression can vary by environment. Use the official downloads if a local build differs. Keep the published tag and assets fixed.
