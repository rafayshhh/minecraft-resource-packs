import hashlib
import json
import zipfile
import pytest
from Tools import prepare_release as release
from Tools.build import build_pack


def local_fixture(tmp_path,monkeypatch):
    """Reviewed fixture for this compressor, without changing production pinned hashes."""
    spec=json.loads(release.SPEC.read_text());folder=tmp_path/'reviewed'
    for entry in spec['packs']:
        archive,_=build_pack(release.ROOT/'Resourcepacks'/entry['pack_id'],folder)
        entry['bytes']=archive.stat().st_size;entry['sha256']=hashlib.sha256(archive.read_bytes()).hexdigest()
    path=tmp_path/'fixture.json';path.write_text(json.dumps(spec));monkeypatch.setattr(release,'SPEC',path)
    return spec,folder


def test_release_candidates_reproduce_verified_bytes(tmp_path,monkeypatch):
    spec,folder=local_fixture(tmp_path,monkeypatch)
    first=release.stage(tmp_path/'first');second=release.stage(tmp_path/'second',reviewed_builds=folder)
    assert len(first)==3
    for entry,a,b in zip(spec['packs'],first,second):
        assert a.name==entry['filename'] and a.read_bytes()==b.read_bytes()
        assert a.name==f"RafayShhh {entry['edition']} Pack (1.8.9) Bedwars.zip"
        with zipfile.ZipFile(a) as z:
            assert json.loads(z.read('pack.mcmeta'))['pack']=={'pack_format':1,'description':a.stem}
        assert hashlib.sha256(a.read_bytes()).hexdigest()==entry['sha256']
        assert a.with_suffix('.sha256').read_bytes()==(entry['sha256']+'  '+a.name+'\n').encode('ascii')


def test_release_staging_rejects_unreviewed_payload(tmp_path,monkeypatch):
    spec,folder=local_fixture(tmp_path,monkeypatch);spec['packs'][0]['sha256']='0'*64
    release.SPEC.write_text(json.dumps(spec))
    for reviewed in (folder,None):
        with pytest.raises(ValueError,match='differs from reviewed payload'):release.stage(tmp_path/'output',reviewed_builds=reviewed)
        assert not list((tmp_path/'output').glob('*.zip'))


def test_production_pins_never_accept_compressor_drift(tmp_path):
    spec=json.loads(release.SPEC.read_text())
    archive,_=build_pack(release.ROOT/'Resourcepacks'/spec['packs'][0]['pack_id'],tmp_path/'probe')
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=spec['packs'][0]['sha256']:
        with pytest.raises(ValueError,match='checksum-pinned'):release.stage(tmp_path/'output')
        assert not list((tmp_path/'output').glob('*.zip'))
    else:
        paths=release.stage(tmp_path/'output')
        for entry,p in zip(spec['packs'],paths):assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256']
