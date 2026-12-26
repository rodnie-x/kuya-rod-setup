#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
for tool in python3 ffmpeg ffprobe patch; do command -v "$tool"; done
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
.venv/bin/python -m pip install -r requirements.txt
case "${1:-ice}" in
  enhanced) bash barangay/enhanced.sh ;;
  barangay) .venv/bin/python barangay/build.py ;;
  ice) .venv/bin/python presets/sunlight/render.py ;;
  *) echo "Usage: bash setup.sh [barangay|enhanced|ice]" >&2; exit 2 ;;
esac
