import pytest
from Tools.create_pack import create
def test_unknown_version_rejected():
 with pytest.raises(ValueError): create("Future", "9.99", 16)
def test_duplicate_pack_rejected(tmp_path,monkeypatch):
 import Tools.create_pack as cp
 monkeypatch.setattr(cp,"ROOT",tmp_path); (tmp_path/"Resourcepacks").mkdir(); first=create("Test", "1.8.9",16)
 with pytest.raises(FileExistsError): create("Test", "1.8.9",16)
