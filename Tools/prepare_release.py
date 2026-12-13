"""Stage checksum-pinned release files locally; never tag, upload or publish."""
import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path
from Tools.build import build_pack
from Tools.validate import ROOT,validate_pack

SPEC=ROOT/'Documentation/release-candidates.json'


def stage(output=None,reviewed_builds=None):
    output=Path(output) if output else ROOT/'Builds'
    spec=json.loads(SPEC.read_text(encoding='utf-8'))
    # Different zlib implementations need not emit identical compressed bytes.
    # A supplied archive is accepted only at the pinned digest AND current source content.
    verified=[]
    # Never overwrite a pinned output before all newly built archives are verified.
    with tempfile.TemporaryDirectory(prefix='rafay-release-') as scratch:
        for entry in spec['packs']:
            pack=ROOT/'Resourcepacks'/entry['pack_id']
            if reviewed_builds:
                errors=validate_pack(pack)
                if errors:raise ValueError('; '.join(errors))
                source=Path(reviewed_builds)/entry['filename']
            else:source,_=build_pack(pack,Path(scratch))
            data=source.read_bytes()
            if len(data)!=entry['bytes'] or hashlib.sha256(data).hexdigest()!=entry['sha256']:
                raise ValueError('Release archive differs from reviewed payload: '+entry['edition']+
                                 '. Use the recorded release build environment or --reviewed-builds with checksum-pinned canonical ZIPs.')
            with zipfile.ZipFile(source) as archive:
                expected={'pack.mcmeta','pack.png'}|{p.relative_to(pack).as_posix() for p in (pack/'assets').rglob('*') if p.is_file()}
                if set(archive.namelist())!=expected or len(archive.namelist())!=len(expected):
                    raise ValueError('Release resource set differs from current source')
                for name in archive.namelist():
                    actual,wanted=archive.read(name),(pack/name).read_bytes()
                    if name=='pack.mcmeta':actual,wanted=actual.replace(b'\r\n',b'\n'),wanted.replace(b'\r\n',b'\n')
                    if actual!=wanted:raise ValueError('Release archive differs from current source: '+name)
            filename=entry['filename']
            if Path(filename).name!=filename or not filename.endswith('.zip'):raise ValueError('Invalid release filename')
            verified.append((entry,data))
    output.mkdir(parents=True,exist_ok=True)
    results=[]
    for entry,data in verified:
        target=output/entry['filename'];target.write_bytes(data)
        target.with_suffix('.sha256').write_bytes((entry['sha256']+'  '+target.name+'\n').encode('ascii'))
        results.append(target)
    return results


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reviewed-builds',type=Path,help='Folder of canonical official-named ZIPs; every hash and source entry is verified')
    args=parser.parse_args()
    for path in stage(reviewed_builds=args.reviewed_builds):print('PREPARED (not published)',path)
