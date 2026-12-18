# RafayShhh 8x8 Bedwars art direction

The released pack pairs a charcoal interface with bright cyan diamonds, warm metals and sparse pixel clusters. It shares the [official crimson portrait](../../../Gallery/branding/) with both higher resolutions.

## Visual language

- Neutral ink `#171B22`, raised surfaces `#303844`, muted borders `#46505E`. Keep large HUD regions dark and calm; use bright accents for state and item identity.
- Primary item light comes from upper-left. Use one dark plane, a base plane, and at most one small highlight in ordinary 8x8 sprites.
- Keep swords diagonal and compact. A blade should read as a blade by its long tapered silhouette, with the guard and handle separated by value or hue. Avoid a continuous heavy outline that consumes the grid.
- Gemstones use cool saturated shadow and one pale glint; metal uses controlled specular bands; wood uses warm longitudinal bands; stone uses quiet mineral clusters; wool relies on team hue and optional very sparse edge weave.
- Conventional block tiles are authored directly at 8x8 and checked as 4x4 repeats. Do not add a border that creates a visible grid in large surfaces.
- Small color flecks need a purpose. Reject repeated single-pixel noise unless it communicates material or improves recognition.
- Transparency is for item/particle silhouettes and intentional cutouts. Opaque block textures remain opaque. No X-ray or unfair visibility edits.

## Material roles

Diamond and emerald share a compact shard silhouette but must differ in hue family (cyan vs green). Gold is warmer and brighter than iron; iron is neutral and cool. Obsidian must remain visibly purple rather than collapsing to black. End stone uses pale mineral planes with sparse, non-random facets. Fabric should remain calm at tile scale; broad team surfaces take precedence over micro-weave detail.

## Earlier concepts

The [icon studies](../../../Gallery/previews/8x8-concepts/pack-icon-concepts.png) and [Phase 1 recommendations](../../../Documentation/8x8-artwork-review.md) document the original alternatives. See the [release gallery](../../../README.md#compare-editions) for the selected artwork.
