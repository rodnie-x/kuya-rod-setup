# Original 3D · garden walk

From the repository root run **bash setup.sh** or **bash setup.sh original-3d**.
Use Linux with Python 3.12, venv, FFmpeg, ffprobe and Chromium with WebGL.
The script uses .venv and installs Playwright if missing. It downloads Chromium
if no supported browser is on PATH. Set CHROME_BIN to a local executable to
override detection. On minimal hosts install Chromium's system dependencies
first. A chat without code execution or browser support can only prepare scenes.

The sample is silent, 320 × 568, 20 fps, 120 native frames. The command verifies
the MP4 and prints its path under work/. No recording or remote service is needed.
See the [copyable prompt](../prompts/original-3d.md).

## Make a new scene

Copy original-3d to work/my-scene and change scene.js there. Use the root
.venv/bin/python work/my-scene/render.py with the project root set via
KUYA_ROD_ROOT if outside the original folder. Keep recordings, text, timing and
exports in work/. The example has no voice, subtitle or audio automation.

Use actor('R','Kuya Rod',65,420), actor('D','Dante',63,424) and
actor('L','Lia',54,424) once per actor. Their faces and clothes use textured
planes with the original designs and articulated 3D arms, mitten hands and legs.
Use front or three-quarter framing. The atlas includes blink, smile, sad and
determined poses. The sample uses smile and blink. Set mouth frames in the
texture callback using local speaker cues for dialogue. Bantay has 3D geometry,
procedural fur and a corrected neck and leg rig. Keep the same model in all poses.

See [walking](WALKING.md) and [scale](../SCALE.md). Camera B keys contain
seconds, target x/y/z, view height, azimuth and elevation. Keep the logo clear.
For a different duration update the planner, capture count and verification
together. The legacy story bridge and named demos use separate render paths.

Three.js is bundled under the [MIT license](THREE-LICENSE.txt).
