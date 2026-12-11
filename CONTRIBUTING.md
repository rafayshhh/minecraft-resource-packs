# Contributing

Use a focused branch and describe the affected Minecraft version and pack. Preserve native pixel dimensions and palettes. Include source/provenance notes in the manifest for artwork. Do not submit ripped assets or claim untested Minecraft compatibility.

Run `python -m pytest`, `python -m Tools.validate --all`, and `python -m Tools.build --all`. For visual changes, generate and inspect previews at native pixels and nearest-neighbor enlargement. Manual Java 1.8.9 testing should be recorded separately.

Artwork licensing remains pending owner decision; contributions must include an explicit rights statement before public redistribution.
