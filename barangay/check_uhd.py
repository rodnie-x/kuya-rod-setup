"""Verify the six-second vertical UHD opening before delivery."""
import json
import subprocess as sp
from pathlib import Path

video = 'candidate.mp4'
meta = sp.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', video])
Path('streams.json').write_bytes(meta)
v, a = json.loads(meta)['streams']
if ((v['width'], v['height'], v['codec_name'], v['pix_fmt'], v['avg_frame_rate'],
     v['r_frame_rate'], int(v['nb_frames']), a['codec_name']) !=
    (2160, 3840, 'h264', 'yuv420p', '60/1', '60/1', 360, 'aac')
    or any(abs(float(s['duration']) - 6) > .001 for s in (v, a))):
    raise SystemExit('Unexpected UHD streams. Inspect streams.json.')

# Decode both streams, hash displayed frames and sample composition in a single pass.
sp.run(['ffmpeg', '-v', 'error', '-xerror', '-threads', '4', '-i', video,
        '-map', '0:v', '-fps_mode', 'passthrough', '-f', 'framemd5', 'frames.md5',
        '-map', '0:a', '-f', 'null', '-',
        '-map', '0:v', '-vf', "select='not(mod(n,30))+eq(n,359)',drawbox=240:840:1680:1656:cyan:6,scale=240:426,tile=5x3",
        '-frames:v', '1', '../framing.jpg'], check=True)
frames = [s.split(',') for s in Path('frames.md5').read_text().splitlines() if not s.startswith('#')]
if [int(f[2]) for f in frames] != list(range(360)):
    raise SystemExit('Unexpected presentation timestamps')
print('Verified 2160x3840 at 60 fps, 6 seconds, AAC, 360 frames.',
      len({f[-1] for f in frames}), 'distinct decoded images.')
