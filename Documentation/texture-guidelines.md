# Reviewing textures

Use the [shared art direction](../Source/design-specs/art-direction.md) and each asset’s recorded dimensions. Keep lossless PNGs, integer pixel boundaries and intentional transparency.

- Check the native sprite against light and dark backgrounds, then enlarge with nearest-neighbor sampling to inspect edges and stray pixels.
- Repeat blocks in a 4×4 grid. Look for visible seams, unintended frames and team colors that are hard to distinguish.
- Check blade length in hand, ore contrast in the world and item silhouettes in the hotbar. Keep the legacy sheet layout and verify animated frames in order.

See the [8×8 pixel-art guide](8x8-pixel-art-guidelines.md) for matrices, material shading and canvas exceptions. Follow the [artwork contribution rules](contributing-artwork.md) before preparing changes.
