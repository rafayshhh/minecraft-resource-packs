# Contributing

Use a focused branch and describe the affected Minecraft version and pack. Preserve native pixel dimensions and palettes. Include source/provenance notes in the manifest for artwork. Do not submit ripped assets or claim untested Minecraft compatibility.

Run `python -m pytest`, `python -m Tools.validate --all`, and `python -m Tools.build --all --output dist`. For visual changes, generate and inspect previews at native pixels and nearest-neighbor enlargement. Manual Java 1.8.9 testing should be recorded separately.

Original artwork is [All Rights Reserved](ARTWORK-LICENSE.md), with limited personal gameplay and ordinary gameplay-media permissions. Public repository access does not authorize artwork remixing or reuse. Obtain prior written permission before preparing artwork modifications for contribution, and include an explicit provenance/rights statement; do not assume submission transfers ownership or licenses third-party work. Tooling and associated documentation remain under the existing [MIT scope](LICENSE), including valid prior grants.
