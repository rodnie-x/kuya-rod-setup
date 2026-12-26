#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export LIBGL_ALWAYS_SOFTWARE=1 EGL_PLATFORM=surfaceless LP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
mkdir -p work
out=$(mktemp -d "$PWD/work/cinematic-XXXXXXXX")
# Only use the new baseline, even when older previews exist.
.venv/bin/python barangay/build.py | tee "$out/build.log"
base=$(head -n 1 "$out/build.log")
[[ "$base" == "$PWD"/work/san-isidro-* && -f "$base/preview.mp4" ]]
cp -r "$base" "$out/final"
cd "$out/final"
mv preview.mp4 baseline.mp4
patch --batch --forward --fuzz=0 -p1 < ../../../barangay/kuya-rod-enhanced.patch
patch --batch --forward --fuzz=0 -p1 < ../../../barangay/cinematic/size.patch
cp ../../../barangay/cinematic/*.py .
export FULL=1 LP_NUM_THREADS=3 PATH="$PWD/../../../.venv/bin:$PATH"
mkdir takes
python take.py runlot 0 720
python take.py runlot 720 1393
python take.py rungaragebuild 1393 1815
python take.py rungaragebuild 1815 2205
python take.py indoor 2205 2375
python take.py gindoor 2375 2546
python take.py indoor 2546 3000
python take.py indoor 3000 3479
python take.py exiting 3479 3526
python take.py rungexiting 3526 3600
python join.py
echo "$PWD/Kuya-Rod-Camera-Preview.mp4"
