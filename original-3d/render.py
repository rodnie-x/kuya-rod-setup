"""Render the local Original 3D sample with Chromium and FFmpeg."""
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import tempfile
from playwright.sync_api import sync_playwright

src = Path(__file__).resolve().parent
root = Path(os.environ.get('KUYA_ROD_ROOT', src.parent)).resolve()
work = root / 'work'
work.mkdir(exist_ok=True)
out = Path(tempfile.mkdtemp(prefix='original-3d-',dir=work))
movie = out / 'preview.mp4'
browser_path = os.getenv('CHROME_BIN') or next((shutil.which(x) for x in
    ('chromium','chromium-browser','google-chrome','chrome') if shutil.which(x)),None)
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=browser_path,args=[
        '--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage'])
    page = browser.new_page()
    errors = []
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.evaluate('x=>window.DIM=x',json.loads((root/'scale.json').read_text()))
    for name in 'three.min runtime dog gait common pose human portraits cast scene'.split():
        page.add_script_tag(path=str(src/(name+'.js')))
        if errors:
            raise RuntimeError(errors)
    if not page.evaluate('window.ready'):
        raise RuntimeError('Scene failed to load')
    for i in range(120):
        data = page.evaluate('i=>window.frameAt(i)',i)
        (out/f'{i:03}.png').write_bytes(base64.b64decode(data))
    browser.close()
sp.run(['ffmpeg','-v','error','-framerate','20','-i',str(out/'%03d.png'),
        '-i',str(root/'reference/kr.png'),'-filter_complex',
        '[1:v]scale=28:25,format=rgba,colorchannelmixer=aa=0.76[logo];[0:v][logo]overlay=264:82',
        '-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(movie)],check=True)
v=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(movie)]))['streams'][0]
if (v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'],float(v['duration'])) != (320,568,'20/1','120',6):
    raise RuntimeError('Unexpected video format')
sp.run(['ffmpeg','-v','error','-xerror','-i',str(movie),'-f','null','-'],check=True)
for i in range(120):
    if i not in (0,50,70,90,119):
        (out/f'{i:03}.png').unlink()
print(movie)
