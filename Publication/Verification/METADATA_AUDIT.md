# Publication privacy and integrity review

Reviewed 18 December 2026 for the CurseForge handoff. No sensitive metadata was found in the release payloads. **No replacement ZIP or corrected release is needed.**

## Results

| Scope | Result |
|---|---|
| Existing repository images | 896 tracked PNGs outside Publication decoded. Only IHDR, PLTE, tRNS, IDAT and IEND occurred. There were no tracked JPEG or WebP assets. No existing pixels or chunks needed removal. |
| Publication images | 40 RGB PNGs. Only IHDR, IDAT and IEND allowed. All 40 passed after export and reproduced byte for byte on a second render. |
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

| Edition | Existing capture directory | Gallery 02, 07 and 08 respectively |
|---|---|---|
| 8x8 | [Phase 5](../../Gallery/screenshots/8x8-phase-5/) | hud, inventory, crit |
| 16x16 | [Phase 7](../../Gallery/in-game/16x16-phase7/) | wool-lineup, inventory, hit-particles |
| 32x32 | [Phase 8](../../Gallery/in-game/32x32-phase8/) | hud, inventory, hit-particles |

These nine panels use real controlled Java 1.8.9 scenes with integer nearest-neighbor enlargement and cropping. The 32x32 particle crop excludes a command error. Other panels use the verified ZIP artwork and [owner portrait](../../Gallery/branding/). Promotional layouts use AI-assisted scripting. The controlled captures predate the final packaging change, which left all gameplay textures unchanged. No new live server capture or independent performance measurement was made.

## Repeat locally

Run from the repository root with the official ZIP names in Builds. The audit requires Git, Python and Pillow. Rendering additionally requires the Windows Impact, Consolas Bold and Arial Bold fonts. Reviewed exports used Python 3.15.2 and Pillow 13.0.0. Different font or compression versions can change output bytes.

```sh
python -m pytest
python -m Tools.validate --all
python -m Tools.build --all
python -m Tools.prepare_release --reviewed-builds Builds
python -m Tools.publication_audit
```

The Windows build may write CRLF checksum files. Release staging verifies the ZIPs before restoring the published LF sidecars. If compression differs, use [official downloads](../../README.md#downloads) with the recorded local names before staging. Never update pins to accept different bytes.

For intentional media changes run `python -m Tools.publication_art`, review every changed image and only then regenerate both indexes with `python -m Tools.publication_audit --write`. Repeat the read-only audit. The indexes cover the kit and six distribution files, excluding the two indexes themselves. They do not inventory unrelated ignored files.

Local results were 64 tests passed, all three validations and all three builds successful. Both GitHub workflows passed on the listing commit [1f2087c](https://github.com/rafayshhh/minecraft-resource-packs/commit/1f2087cfdb9b9517ff0e97c39600bb62ed6d4225). See [Actions](https://github.com/rafayshhh/minecraft-resource-packs/actions) for subsequent runs.
