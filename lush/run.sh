#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
py=${PYTHON:-"$root/.venv/bin/python"}
export LIBGL_ALWAYS_SOFTWARE=1 EGL_PLATFORM=surfaceless LP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1
mkdir -p work
out=$(mktemp -d "$root/work/lush-XXXXXXXX")
cp -r engine "$out/"
cp barangay/src/{cleared.py,mango.py,safe_captions.py,creek.glsl} presets/farm/valley.png reference/kr.png lush/{demo,greenery,flow}.py "$out/"
cd "$out"
patch -s --batch --fuzz=0 -p1 < "$root/barangay/engine.patch"
patch -s --batch --fuzz=0 -p1 < "$root/lush/look.patch"
"$py" demo.py
ffmpeg -v error -framerate 20 -i %03d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart demo.mp4
ffmpeg -v error -xerror -i demo.mp4 -f null -
ffprobe -v error -show_entries stream=width,height,nb_frames,avg_frame_rate demo.mp4
echo "$out/demo.mp4"
