"""San Isidro public animation demo."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent

def build():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--full',action='store_true',help='render all 2105 frames instead of the opening six seconds')
    ap.add_argument('--plan',type=Path)
    args=ap.parse_args()
    if args.plan:
        from src.plan import validate
        plan=validate(json.loads(args.plan.read_text()))
    frames=plan["seconds"]*20 if args.plan else 2105 if args.full else 120
    (ROOT/'work').mkdir(exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix='san-isidro-',dir=ROOT/'work'))
    print(out,flush=True)
    os.chdir(out)
    os.environ.update(OPENBLAS_NUM_THREADS='1',LP_NUM_THREADS='4',PYTHONUNBUFFERED='1')
    shutil.copytree(ROOT/'engine','engine',ignore=shutil.ignore_patterns('__pycache__'))
    sp.run(['patch','--batch','--fuzz=0','-p1','-i',HERE/'engine.patch'],check=True)
    if args.plan and plan.get('style') == 'classic_3d':
        # Keep the bridge renderer and lighting but use the stock public rig.
        shutil.copyfile(ROOT/'engine/characters/__init__.py', 'engine/characters/__init__.py')
    shutil.copy(ROOT/'presets/farm/valley.png','.')
    shutil.copy(ROOT/'reference/kr.png','.')
    for source in (HERE/'src').iterdir():
        if source.is_file():shutil.copy(source,'.')
    if args.plan:
        Path('plan.json').write_text(json.dumps(plan))
        sp.run([sys.executable,'stream_fx.py'],check=True)
    else:
        sp.run([sys.executable,'ambience.py'],check=True)
    mix='effects.wav'
    with sp.Popen([sys.executable,'bridge.py' if args.plan else 'replay.py','0',str(frames)],stdout=sp.PIPE) as proc:
        sp.run(['ffmpeg','-v','error','-xerror','-f','rawvideo','-pix_fmt','bgr24','-s','320x568','-r','20','-i','-',
                '-i',mix,'-map','0:v','-map','1:a:0','-t',str(frames/20),'-c:v','libx264','-threads','3',
                '-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',
                '-movflags','+faststart','preview.mp4'],stdin=proc.stdout,check=True)
        if proc.wait():raise RuntimeError('renderer failed')
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json','preview.mp4']))
    v,a=meta['streams']
    if ((v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))!=(320,568,'20/1',frames)
        or a['codec_type']!='audio' or any(abs(float(s['duration'])-frames/20)>.06 for s in (v,a))):
        raise RuntimeError('unexpected output format')
    sp.run(['ffmpeg','-v','error','-xerror','-i','preview.mp4','-f','null','-'],check=True)
    print('Verified',out/'preview.mp4',frames,'frames',frames/20,'seconds')

if __name__=='__main__':build()
