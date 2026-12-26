#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export LIBGL_ALWAYS_SOFTWARE=1 EGL_PLATFORM=surfaceless OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=4
output_fps="${1:-60}"
case "$output_fps" in
  60|90) export KR_FPS="$output_fps" ;;
  120) export KR_FPS=60 ;;
  *) exit 2 ;;
esac
mkdir -p work
out=$(mktemp -d "$PWD/work/uhd-XXXXXXXX")
.venv/bin/python barangay/build.py | tee "$out/build.log"
base=$(head -n1 "$out/build.log")
[[ "$base" == "$PWD"/work/san-isidro-* && -f "$base/preview.mp4" ]]
cp -r "$base" "$out/final"
cd "$out/final"
patch --batch --forward --fuzz=0 -p1 < ../../../barangay/kuya-rod-enhanced.patch
patch --batch --forward --fuzz=0 -p1 < ../../../barangay/uhd.patch
for ((i=0; i<6*KR_FPS; i+=KR_FPS)); do
  ../../../.venv/bin/python replay.py "$i" "$((i+KR_FPS))" |
    ffmpeg -v error -xerror -f rawvideo -pixel_format bgr24 -video_size 2160x3840 -framerate "$KR_FPS" -i - \
      -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
      -c:v libx264 -preset veryfast -pix_fmt yuv420p -crf 15 -threads 3 "part$i.mp4"
  printf 'file part%s.mp4\n' "$i" >> parts.txt
done
ffmpeg -v error -xerror -f concat -safe 1 -i parts.txt -i effects.wav -map 0:v -map 1:a -t 6 -c:v copy -c:a aac -b:a 256k -movflags +faststart candidate.mp4
if [[ "$KR_FPS" == 60 ]]; then
  mv candidate.mp4 original60.mp4
  cp ../../../barangay/interpolate.py .
  if [[ "$output_fps" == 60 ]]; then
    echo "Applying motion blur at 60 fps without adding frames"
    ../../../.venv/bin/python interpolate.py --smooth60
  else
    ../../../.venv/bin/python interpolate.py
  fi
fi
KR_FPS="$output_fps" ../../../.venv/bin/python ../../../barangay/check_uhd.py
mv candidate.mp4 ../Kuya-Rod-4K${output_fps}.mp4
echo "$out/Kuya-Rod-4K${output_fps}.mp4"
