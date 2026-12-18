# Build and release

The [published release](joint-release-draft.md) is pinned to `bedwars-1.8.9`. The [release record](release-candidates.json) gives the exact names, sizes and SHA-256 values. Fields beginning with `previous_` describe the earlier metadata checkpoint.

## Local builds

From the repository root, follow the [setup instructions](getting-started.md). Build into the ignored `dist/` folder to keep local test ZIPs separate from the reviewed files in `Builds/`.

```sh
python -m Tools.build --all --output dist
```

Without `--output`, the build command writes to `Builds/` and can replace existing ZIPs and checksum files. Use `python -m Tools.build --all --check-only` to check the file list without writing archives.

Each ZIP contains `pack.mcmeta`, `pack.png` and `assets/` at the root. A local ZIP can have a different SHA-256 digest because compression libraries vary. Distribute the [official GitHub files](../README.md#downloads).

## Verify official files

If the reviewed files are already in `Builds/`, go directly to step 3. Staging writes all six files.

1. Download all three ZIPs into a separate folder. Rename them to the exact filenames in the [release records](release-candidates.json). GitHub normalizes spaces and parentheses in attachment names.
2. From the repository root, run the following command with that folder's location. It checks the recorded hashes and compares the archived files with the current pack sources before writing the verified ZIPs and checksum files to `Builds/`.

   ```sh
   python -m Tools.prepare_release --reviewed-builds "path/to/downloads"
   ```

3. Run `python -m Tools.publication_audit` from the Git checkout. See the [audit notes](../Publication/Verification/METADATA_AUDIT.md#repeat-locally) for the scope and instructions for refreshing the indexes.

Keep the `bedwars-1.8.9` tag, published files and [artwork terms](../ARTWORK-LICENSE.md) intact when updating the [CurseForge record](../Publication/Verification/RELEASE_CHECKLIST.md).
