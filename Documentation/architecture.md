# How the collection fits together

| Location | Role |
|---|---|
| [Source](../Source/) | Editable designs, color references and legacy path records. |
| [Tools](../Tools/) | Renderers, validators, packaging and publication checks. |
| [Resourcepacks](../Resourcepacks/) | Three self-contained source trees. Each manifest maps assets to their definitions and specifies the ZIP filename. |
| [Gallery](../Gallery/) | Original portrait, captured gameplay and historical review boards. |
| [Publication](../Publication/) | Seven gallery masters, project portrait, listing copy and verification indexes. |

The build reads the existing pack files after validation. It does not render textures. The editions share 233 gameplay paths and carry their own copies of common sheets. The [archive layout](resource-pack-structure.md) defines exactly what ships.

The [release record](release-candidates.json) pins the official ZIPs. The gallery renderer uses those ZIPs and matched game captures. Legacy preview URLs mirror five of the finished images. The [publication audit](../Publication/Verification/METADATA_AUDIT.md) checks that the copies still match.
