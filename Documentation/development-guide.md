# Working on the collection

Start with [setup](getting-started.md) and the [current release](CURRENT_STATE.md). Keep a change limited to the affected edition or shared component. Check the [artwork permissions](contributing-artwork.md) before editing visuals.

1. Locate the texture in its [pack manifest](../Resourcepacks/). Follow `source_definition` to the editable matrix, palette or renderer.
2. Run the relevant [source checks](testing-guide.md#source-checks) before regenerating anything. Investigate differences against the committed PNGs first.
3. For authorized changes, preserve native dimensions, transparency, atlas coordinates and animation timing. Update source references and provenance alongside the output.
4. [Review the result](texture-guidelines.md), inspect the diff and [build into dist](build-and-release.md#local-builds). Record any manual testing separately.

Documentation and gallery changes can ship without rebuilding artwork. Keep released payloads, publication hashes and the release tag fixed.
