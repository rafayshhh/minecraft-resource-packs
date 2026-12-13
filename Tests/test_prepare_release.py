import hashlib
import json
from pathlib import Path
import pytest
from Tools import prepare_release as release


def test_release_candidates_reproduce_reviewed_zips(tmp_path):
    spec=json.loads(release.SPEC.read_text())
    first=release.stage(tmp_path/'first');second=release.stage(tmp_path/'second')
    assert len(first)==3
    for entry,a,b in zip(spec['packs'],first,second):
        assert a.name==entry['filename']
        assert a.read_bytes()==b.read_bytes()
        assert hashlib.sha256(a.read_bytes()).hexdigest()==entry['sha256']
        assert a.with_suffix('.sha256').read_bytes()==(entry['sha256']+'  '+a.name+'\n').encode('ascii')


def test_release_staging_rejects_unreviewed_payload(tmp_path,monkeypatch):
    spec=json.loads(release.SPEC.read_text());spec['packs'][0]['sha256']='0'*64
    path=tmp_path/'bad-spec.json';path.write_text(json.dumps(spec));monkeypatch.setattr(release,'SPEC',path)
    with pytest.raises(ValueError,match='differs from reviewed payload'):release.stage(tmp_path/'output')
    assert not list((tmp_path/'output').glob('*v1.0.0.zip'))
