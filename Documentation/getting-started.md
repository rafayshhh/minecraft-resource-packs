# Getting started

To play, [download one edition](../README.md#downloads) and follow the [installation steps](../README.md#installation). The ZIP works directly in Minecraft Java 1.8.9.

## Build from source

Clone the repository and use Python 3.10 or newer. The [source map](architecture.md) explains which folders are included in a build. Run these commands in a virtual environment from the repository root.

```sh
python -m pip install -e ".[dev]"
python -m pytest
python -m Tools.validate --all
python -m Tools.build --all --output dist
```

The three test ZIPs and their checksums appear in `dist/`. The [build and release guide](build-and-release.md) explains how to check the official downloads against the source files.
