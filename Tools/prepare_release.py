"""Stage reviewed-byte v1.0.0 candidates locally; never tag, upload or publish."""
import hashlib
import json
from pathlib import Path
from Tools.build import build_pack
from Tools.validate import ROOT

SPEC=ROOT/'Documentation/release-candidates.json'


def stage(output=None):
    output=Path(output) if output else ROOT/'Builds'
    spec=json.loads(SPEC.read_text())
    # Build and verify every edition before creating any release-named copies.
    verified=[]
    for entry in spec['packs']:
        source,_=build_pack(ROOT/'Resourcepacks'/entry['pack_id'],output)
        data=source.read_bytes()
        if len(data)!=entry['bytes'] or hashlib.sha256(data).hexdigest()!=entry['sha256']:
            raise ValueError('Candidate differs from reviewed payload: '+entry['edition'])
        filename=entry['filename']
        if Path(filename).name!=filename or not filename.endswith('.zip'):
            raise ValueError('Invalid candidate filename')
        verified.append((entry,data))
    results=[]
    for entry,data in verified:
        target=output/entry['filename']
        target.write_bytes(data)
        target.with_suffix('.sha256').write_bytes((entry['sha256']+'  '+target.name+'\n').encode('ascii'))
        results.append(target)
    return results


if __name__=='__main__':
    for path in stage():print('CANDIDATE (not published)',path)
