"""Launch the diagnostic in an isolated copy of an existing offline QA save (Windows)."""
import argparse,json,os,shutil,subprocess,tempfile,zipfile
from pathlib import Path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--world',type=Path,required=True,help='Existing offline Armor studio save directory')
    parser.add_argument('--minecraft',type=Path,default=Path(os.environ['APPDATA'])/'.minecraft')
    args=parser.parse_args()
    if not (args.world/'level.dat').is_file():parser.error('world must contain level.dat')
    root=Path(tempfile.mkdtemp(prefix='rafay-calibration-'));native=root/'natives';native.mkdir()
    classes=root/'classes';classes.mkdir()
    subprocess.run(['javac','--release','8','-d',str(classes),str(Path(__file__).with_name('Calibration.java'))],check=True)
    spec=json.loads((args.minecraft/'versions/1.8.9/1.8.9.json').read_text());cp=[str(classes)]
    for lib in spec['libraries']:
        allow=not lib.get('rules')
        for rule in lib.get('rules',[]):
            if rule.get('os',{}).get('name','windows')=='windows':allow=rule['action']=='allow'
        if not allow:continue
        downloads=lib['downloads']
        if 'artifact' in downloads:cp.append(str(args.minecraft/'libraries'/downloads['artifact']['path']))
        if 'natives' in lib:
            tag=lib['natives']['windows'].replace('${arch}','64')
            with zipfile.ZipFile(args.minecraft/'libraries'/downloads['classifiers'][tag]['path']) as archive:
                for name in archive.namelist():
                    if name.lower().endswith('.dll'):(native/Path(name).name).write_bytes(archive.read(name))
    cp.append(str(args.minecraft/'versions/1.8.9/1.8.9.jar'))
    shutil.copytree(args.world,root/'saves/Armor studio')
    (root/'options.txt').write_text('resourcePacks:[]\nmipmapLevels:0\nrenderDistance:3\nguiScale:1\npauseOnLostFocus:false\nenableVsync:false\nmaxFps:260\nfancyGraphics:true\nparticles:0\nuseVbo:true\nshowInventoryAchievementHint:false\n')
    java=next((args.minecraft/'runtime/jre-legacy').rglob('javaw.exe'))
    command=[str(java),'-Xmx768M','-Djava.library.path='+str(native),'-cp',os.pathsep.join(cp),'qa.Calibration','--username','StudioQA','--version','1.8.9','--gameDir',str(root),'--assetsDir',str(args.minecraft/'assets'),'--assetIndex','1.8','--uuid','694721ed2da437358fdc7d8aa9208e5b','--accessToken','0','--userProperties','{}','--userType','legacy']
    with (root/'console.log').open('w') as log:
        process=subprocess.Popen(command,stdout=log,stderr=subprocess.STDOUT,cwd=root)
    print('Diagnostic directory:',root);print('Process ID:',process.pid)
    print('Keep the client foreground for the short calibration; inspect calibration.csv afterwards.')


if __name__=='__main__':main()
