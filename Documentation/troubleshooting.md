# Troubleshooting

**The pack is missing from the list.** Download an [edition ZIP](../README.md#downloads). GitHub’s source archives contain the entire repository. Copy the edition ZIP, still compressed, into the folder opened by Minecraft’s Resource Packs menu. Check the [ZIP layout](resource-pack-structure.md).

**Minecraft shows a warning or cuts off the name.** Launch Java 1.8.9. Long labels can end in an ellipsis in the [vanilla menu](../Gallery/in-game/final-resource-pack-menu.png). Check the portrait and description for the edition.

**Textures look different on a server.** Try one edition on its own in a local world. Check for a server pack or another active pack above it. Each edition replaces 233 gameplay textures. Other assets fall back to Minecraft or another enabled pack.

**The checksum differs.** [Compare the complete digest](../README.md#verify-a-download) with the matching edition’s checksum. Download both files again from the official release. Leave a mismatched ZIP disabled.

[Report a reproducible issue](https://github.com/rafayshhh/minecraft-resource-packs/issues/new?template=bug_report.md) with the client version, edition and steps. Remove private information from attachments.
