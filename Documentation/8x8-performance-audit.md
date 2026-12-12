# 8x8 development build footprint

| Asset measure | Phase 3.1 | Phase 4 |
| --- | ---: | ---: |
| Gameplay PNGs | 36 | 173 |
| Decoded gameplay texels | 4,032 | 42,688 |
| Estimated RGBA bytes (4 per texel) | 16,128 | 170,752 |
| Gameplay PNG bytes | 5,603 | 27,860 |
| Pack icon bytes | 453 | 8,384 |
| Installable ZIP bytes | 12,869 | 67,624 |

The estimate excludes the icon, fallback assets, atlas padding, mipmaps, driver allocations and Java objects. Phase 4 has 115 native 8×8 textures and 54 conventional 16×16 item canvases. Four larger gameplay images preserve the projectile (32×32), single chest (64×64), double chest (128×64) and compass (16×512) layouts. The vanilla compass uses 32 directional frames. Bow draw uses static item models. Of the gameplay PNGs, 92 are opaque, 65 use binary alpha and 16 stained-glass faces use partial alpha.

All distributed PNGs use lossless compression. The build retains vanilla models and lighting. Leaves, liquids, armor, mobs, sky, most GUI sheets and uncovered map blocks still use fallback textures. The isolated vanilla client reported a 512×512 texture atlas. That single observation does not establish a change in atlas size or runtime memory.

Build first, then run `python -m Tools.texture_audit Resourcepacks/RafayShhh-8x8-Bedwars-1.8.9 --baseline-zip PATH`. Supply a deterministic ZIP built at `6127007` for this comparison. The audit reports actual alpha occupancy, dimensions, storage and decoded estimates.

## Reproducible runtime comparison

The gameplay captures used Intel HD Graphics 520 at 854×480, render distance 3, vanilla Java 1.8.9 and the launcher's legacy Java runtime. VSync was active. No controlled frame-time trace was collected, so FPS, 1% lows and runtime memory differences are unmeasured.

1. Use a fresh copy of the same single-player save for each trial. Fix time and weather, disable spawning and clear loose entities. Record world, coordinates, yaw, pitch, resolution, graphics and particle settings, render distance, mipmap level and driver version.
2. Compare default, the previous ZIP alone and the updated ZIP alone. Restart with the same Java executable, JVM flags and heap. Disable VSync, set the same high FPS cap and disable overlays. Use the same display, power mode and background workload.
3. Warm the same loaded chunks for two minutes. Record a 90-second fixed-camera run with a compatible frame-presentation tracer. Repeat at least five times per pack, rotating order. Run identical movement trials separately.
4. Report per-run median frame time, 99th percentile frame time, average FPS and 1% lows with the calculation method. Compare trial-to-trial spread. Time reloads separately, recording cache state and atlas dimensions. Sample process memory at the same post-warm-up point.

The subsequent armor build contains 209 gameplay PNGs and 73,408 decoded gameplay texels (293,632 RGBA bytes). Its ZIP is 81,534 bytes. See the [armor follow-up](8x8-armor-design.md).


## Phase 5 GUI and effects

| Metric | Armor checkpoint | Phase 5 | Change |
|---|---:|---:|---:|
| Gameplay PNGs | 209 | 233 | +24 |
| ZIP bytes | 81,534 | 103,330 | +21,796 |
| Decoded gameplay texels | 73,408 | 988,096 | +914,688 |
| Estimated RGBA bytes | 293,632 | 3,952,384 | +3,658,752 |

Twelve GUI atlases retain the 256×256 legacy coordinate space. Those atlases and the native cloud grid account for 851,968 added texels. The audit counts distributed PNGs. The client also loads vanilla fallback textures, so the table cannot predict the change in total GPU memory. The new fire and still liquids use 8-pixel frames. Flowing liquids use 16-pixel frames to support the rotated UV window.

The build contains seven indexed block/item animations including the existing compass. Glint filtering is recorded separately from animation timing. Compression reduces storage. The client controls particle counts. Average FPS, frame times and 1% lows remain unmeasured.
