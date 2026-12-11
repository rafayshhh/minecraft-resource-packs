# Troubleshooting

- Pack absent: confirm ZIP root contains `pack.mcmeta`, `pack.png`, `assets/`.
- Compatibility warning: expected for newer clients; initial target is 1.8.9.
- Missing texture: verify exact 1.8.9 path, capitalization, and filename.
- Validation fails: read the first path-specific message from `python -m Tools.validate`.
