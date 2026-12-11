import json
from shutil import copytree
from zipfile import ZipFile

import pytest
from Tools import generate_block_assets as blocks


def test_offline_generation_and_optional_jar(tmp_path, monkeypatch):
    pack = tmp_path / blocks.PACK.name
    copytree(blocks.PACK, pack)
    monkeypatch.setattr(blocks, "PACK", pack)
    monkeypatch.delenv("MINECRAFT_1_8_9_JAR", raising=False)
    paths = [pack / item["path"] for item in json.loads(blocks.SOURCE.read_text())["blocks"]]
    original = [path.read_bytes() for path in paths]
    assert blocks.generate(check=True) == len(paths)
    blocks.generate()
    assert original == [path.read_bytes() for path in paths]

    jar = tmp_path / "paths.jar"
    with ZipFile(jar, "w") as archive:
        for path in paths:
            archive.writestr(path.relative_to(pack).as_posix(), b"")
    monkeypatch.setenv("MINECRAFT_1_8_9_JAR", str(jar))
    assert blocks.generate(check=True) == len(paths)
    empty = tmp_path / "empty.jar"
    with ZipFile(empty, "w"):
        pass
    with pytest.raises(ValueError, match="unverified"):
        blocks.generate(check=True, jar=empty)
