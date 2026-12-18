# Publication privacy and integrity review

Reviewed 18 December 2026 for the CurseForge handoff. No sensitive metadata was found in the release payloads. **No replacement ZIP or corrected release is needed.**

## Results

| Scope | Result |
|---|---|
| Existing repository images | 902 tracked PNGs outside Publication decoded. Only IHDR, PLTE, tRNS, IDAT and IEND occurred. There were no tracked JPEG or WebP assets. No existing pixels or chunks needed removal. |
| Publication images | Seven optimized RGB gallery masters and one unchanged project portrait. Only IHDR, IDAT and IEND allowed. All eight passed. Rendering the seven masters twice produced identical bytes. |
| ZIPs and checksums | Downloaded all six GitHub attachments and compared them with the official local files and recorded digests. All matched. The three archives have a fixed packaging date of 2020-01-01, no archive or member comments and no extra fields. |
| Pack contents | Each ZIP passes CRC and source-byte comparison for 243 files. All three have identical path sets, 233 gameplay PNGs plus the portrait, seven animation sidecars, glint settings and pack.mcmeta. Each contains 139 PNGs with some transparency. |
| Documents | Plain UTF-8 Markdown and text. No office containers, embedded previews, hidden comments or author fields in the upload copy. Publication text checked for local paths, email and network addresses. Public project links, the artist credit, disclosures, license text and SHA-256 data are intentional. |

## Method

1. Read the PNG chunk stream through IEND, reject unexpected chunks and trailing bytes, check integrity with Pillow and fully decode each image. This excludes EXIF, GPS, XMP, IPTC, text, device, software, thumbnail and time metadata. No source profile or embedded provenance records were present. Stop for review if a new color profile, provenance record, animation chunk or unknown field appears. Never blindly strip functional data.
2. Render new opaque compositions on fresh RGB canvases, clear inherited image information and export losslessly. Keep original pack alpha, palette data, portrait, manifests, license and Minecraft metadata intact. Validate the new files independently. No synthetic gameplay, shader pass or sharpening was used.
3. Inspect each export visually for edition, layout, texture selection and identifying information. Only intentional RafayShhh branding appears. No chat, server addresses, account labels or extraneous watermarks were found in the exports. Historical development evidence is outside the upload set. Some old test frames contain command feedback or a test profile name. Never substitute raw captures for the curated gallery. Historical calibration settings are technical evidence and are excluded from the upload.
4. Check every ZIP entry against the source pack and pinned digest. Inspect the root, entry names, ZIP fields, PNG payloads, transparency and animation frame ranges. The fixed ZIP header date carries no build-machine time. Leave published archives untouched.
5. Check the public text separately from repository history. The only IP-like number found by the broader documentation search was a graphics driver version in historical calibration records. Existing captions and license credit are deliberate. No private screenshots or local diagnostic files were added.

## Capture sources

The [matched captures](../../Gallery/in-game/collection/) come from the Java 1.8.9 client's screenshot routine in isolated copies of an offline QA world. The local ZIP for each session was checked against its published SHA-256. The same block placement commands built the red and blue bridge in each copy.

- Each session used an 800 × 880 viewport, GUI scale 2, default field of view, three-chunk render distance, no mipmaps, clear weather and fixed daylight at 5500 ticks.
- The bridge camera was at (8.5, 121, 3.5), yaw 0°, pitch 1°. The gameplay comparison crops 16 pixels from either side without resampling.
- Inventory views were taken at (8.5, 121, 7.5), yaw 0°, pitch 6°. The interface comparison uses separate inventory and bridge HUD crops at twice their captured size. Items and armor slots are matched. The interface sheets are intentionally shared by the packs.
- The cover uses 8x8 end stone, 16x16 red wool and a 32x32 diamond sword. The artwork comparisons normalize visible extents with nearest-neighbor sampling. Block projections use side shading. Only shadows and the background receive soft lighting. No gameplay filters, shaders or generated world imagery were used.
- The scenes are controlled offline examples. They do not document a live match or measure performance. Keep the promotional layout disclosure in the listing.

## Repeat locally

Run from the repository root with the official ZIP names in Builds. The audit requires Git, Python and Pillow. Rendering additionally requires the Windows Segoe UI Variable font (SegUIVar.ttf). Reviewed exports used Python 3.15.2 and Pillow 13.0.0. Different font or compression versions can change output bytes.

```sh
python -m pytest
python -m Tools.validate --all
python -m Tools.build --all --check-only
python -m Tools.publication_audit
```

The check-only command leaves the reviewed ZIPs and checksum sidecars untouched. Use [official downloads](../../README.md#downloads) with the recorded local names and LF sidecars for the publication audit. Never update pins to accept different bytes.

For intentional media changes run `python -m Tools.publication_art`, review every changed image and only then regenerate both indexes with `python -m Tools.publication_audit --write`. Repeat the read-only audit. The indexes cover the kit and six distribution files, excluding the two indexes themselves. They do not inventory unrelated ignored files.

Local results were 64 tests passed, all three validations and all three builds successful. Temporary builds matched all three published ZIPs byte for byte. Both GitHub workflows passed on the matched capture commit [9e36d82](https://github.com/rafayshhh/minecraft-resource-packs/commit/9e36d826932201d7591d165c6e5dff589eb86cf6). See [Actions](https://github.com/rafayshhh/minecraft-resource-packs/actions) for subsequent runs.
