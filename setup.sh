#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
for tool in python3 ffmpeg ffprobe patch; do command -v "$tool"; done
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
.venv/bin/python -m pip install -r requirements.txt
case "${1:-lush}" in
  lush|lush-v1) bash lush/run.sh ;;
  cinematic) bash barangay/cinematic.sh ;;
  4k60|4k90|4k120) bash barangay/uhd.sh "${1#4k}" ;;
  enhanced) bash barangay/enhanced.sh ;;
  barangay) .venv/bin/python barangay/build.py ;;
  ice) .venv/bin/python presets/sunlight/render.py ;;
  *) echo "Usage: bash setup.sh [lush|lush-v1|barangay|enhanced|cinematic|4k60|4k90|4k120|ice]" >&2; exit 2 ;;
esac
