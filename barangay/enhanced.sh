#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export LIBGL_ALWAYS_SOFTWARE=1 EGL_PLATFORM=surfaceless LP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
mkdir -p work
out=$(mktemp -d "$PWD/work/enhanced-XXXXXXXX")
# Only use the new baseline, even when older previews exist.
.venv/bin/python barangay/build.py | tee "$out/build.log"
base=$(head -n 1 "$out/build.log")
[[ "$base" == "$PWD"/work/san-isidro-* && -f "$base/preview.mp4" ]]
cp -r "$base" "$out/final"
cd "$out/final"
mv preview.mp4 baseline.mp4
patch --batch --forward --fuzz=0 -p1 < ../../../barangay/kuya-rod-enhanced.patch
for first in 0 60; do
  ../../../.venv/bin/python replay.py "$first" "$((first+60))" |
    ffmpeg -v error -xerror -f rawvideo -pixel_format bgr24 -video_size 720x1280 -framerate 20 -i - \
      -c:v libx264 -pix_fmt yuv420p -crf 18 -threads 3 "part$first.mp4"
done
printf 'file part0.mp4\nfile part60.mp4\n' > parts.txt
ffmpeg -v error -xerror -f concat -safe 1 -i parts.txt -i effects.wav -map 0:v -map 1:a \
  -t 6 -c:v copy -c:a aac -b:a 160k -movflags +faststart candidate.mp4
ffprobe -v error -show_streams -of json candidate.mp4 > streams.json
../../../.venv/bin/python - <<'PY'
import json
from pathlib import Path
v, a = json.loads(Path('streams.json').read_text())['streams']
if ((v['codec_name'], v['pix_fmt'], v['width'], v['height'], v['r_frame_rate'],
     v['avg_frame_rate'], int(v['nb_frames']), a['codec_name']) !=
    ('h264', 'yuv420p', 720, 1280, '20/1', '20/1', 120, 'aac')
    or any(abs(float(s['duration']) - 6) > .001 for s in (v, a))):
    raise SystemExit('Unexpected preview format. Inspect streams.json')
PY
ffmpeg -v error -xerror -i candidate.mp4 -f null -
ffmpeg -v error -i candidate.mp4 -vf "select='not(mod(n,10))+eq(n,119)',drawbox=80:280:560:552:cyan:3,scale=270:480,tile=5x3" -frames:v 1 ../framing.jpg
mv candidate.mp4 ../Kuya-Rod-Enhanced.mp4
echo "Verified 720x1280 20 fps 120 frames 6 seconds H.264 AAC"
echo "$out/Kuya-Rod-Enhanced.mp4"
