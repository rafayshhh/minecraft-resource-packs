# Joint release notes — DRAFT, NOT PUBLISHED

**RafayShhh Bedwars for Minecraft Java 1.8.9**

Choose one independent resource pack: **RafayShhh 8x8 Bedwars**, **RafayShhh 16x16 Bedwars** or **RafayShhh 32x32 Bedwars**. Each covers the same 233 gameplay texture paths with original native block/item artwork and the official crimson portrait. The three resolutions offer different levels of pixel detail; they are not performance rankings.

![Collection preview](../Gallery/previews/collection/presentation.png)

## Included

Five short swords, bow stages and tools; sixteen team wool colors; resources and utility items; defense/building blocks, ores, beds and chests; five armor sets including dyeable leather; charcoal/crimson HUD, inventory and common containers; low fire, PvP particles, glint, animated liquids and lightweight sky artwork. Fixed-layout GUI, armor and entity atlases preserve Minecraft's legacy mappings. Uncovered vanilla assets remain fallback.

Compare [combat](../Gallery/previews/collection/combat.png), [materials](../Gallery/previews/collection/materials.png), [resources](../Gallery/previews/collection/resources.png) and [armor](../Gallery/previews/collection/armor.png). Genuine screenshots in the cover come from isolated clients and different scenes; they are not benchmark comparisons.

## Planned attachments

| Standalone ZIP | Size |
|---|---:|
| `RafayShhh-8x8-Bedwars-1.8.9.zip` | 103,330 bytes |
| `RafayShhh-16x16-Bedwars-1.8.9.zip` | 109,190 bytes |
| `RafayShhh-32x32-Bedwars-1.8.9.zip` | 131,805 bytes |

Attach each ZIP and its `.sha256` sidecar only after approval. Do not bundle one edition inside another. No downloadable official release exists yet.

## Installation and compatibility

1. Use **Minecraft Java 1.8.9**, resource-pack format **1**. Bedrock and other Java versions are not verified.
2. Copy your chosen ZIP, without extracting it, into `.minecraft/resourcepacks`.
3. Open **Options → Resource Packs**, select it and click **Done**. Activate one edition at a time so priority ordering cannot mix the collection.
4. Check the crimson portrait, hotbar and inventory. If a server forces its own resource pack, its overrides can change the result.

No OptiFine, shaders, PBR assets, extra models or another RafayShhh pack are required. Reverting to Default or switching editions is supported through the resource-pack menu.

## Performance and limitations

Artwork storage is lightweight and PNG compression is lossless. **No controlled FPS, frame-time or 1% low comparison is available.** The ETW capture attempt was denied by Windows permissions; see the [performance report](collection-performance.md). ZIP size is not a measurement of FPS or total runtime memory.

All three ZIPs have isolated Minecraft 1.8.9 rendering evidence. Offline fixtures do not prove complete multiplayer compatibility. Owner-operated Bedwars QA, remaining status/container checks, final artwork approval and artwork licensing remain pending. Follow the [compact owner checklist](phase9-report.md#owner-operated-bedwars-checklist).

**Release gate:** do not publish this draft or distribute the artwork as an official release until the owner approves all three editions and explicitly settles artwork licensing. Tooling licensing remains unchanged.
