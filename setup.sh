#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
if [ "${1:-original-3d}" = original-3d ]; then
  for tool in python3 ffmpeg ffprobe; do command -v "$tool"; done
  if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
  if ! .venv/bin/python -c 'import playwright.sync_api' 2>/dev/null; then
    .venv/bin/python -m pip install playwright==1.52.0
  fi
  if [ -z "${CHROME_BIN:-}" ] && ! command -v chromium chromium-browser google-chrome chrome >/dev/null; then
    .venv/bin/python -m playwright install chromium
  fi
  exec .venv/bin/python original-3d/render.py
fi
for tool in python3 ffmpeg ffprobe patch; do command -v "$tool"; done
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
.venv/bin/python -m pip install -r requirements.txt
case "$1" in
  lush|lush-v1) bash lush/run.sh ;;
  cinematic) bash barangay/cinematic.sh ;;
  4k60|4k90|4k120) bash barangay/uhd.sh "${1#4k}" ;;
  enhanced) bash barangay/enhanced.sh ;;
  barangay) .venv/bin/python barangay/build.py ;;
  ice) .venv/bin/python presets/sunlight/render.py ;;
  *) echo "Usage: bash setup.sh [original-3d|lush|lush-v1|barangay|enhanced|cinematic|4k60|4k90|4k120|ice]" >&2; exit 2 ;;
esac
