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

## Cast V11

See the [silent turnaround](../reference/Kuya-Rod-Cast-v11.mp4) for design reference.
Create each actor once before planning routes. Use only the IDs needed for the scene.

| ID | Actor |
|---|---|
| R | Kuya Rod |
| M | Mang Bert |
| L | Lia |
| N | Nico |
| T | Aling Tess |
| Ben | Tito Ben |
| B | Bantay, already created by dog.js |

For example, declare `const tess = actor('T')` beside Kuya Rod. Inside shot(t)
call `tess.move(.55, -.35, 'kind', 0, false)` each frame. Pass a local speech
level from 0 to 1 as the fifth argument for mouth movement. Use the existing
bantay() call for the dog. Await castReady before the walking pass.

The human rigs use front portraits extracted from the approved video with
articulated 3D limbs, procedural blinks and mouth overlays. Keep the faces
toward the camera. The reference video shows other angles which require
additional assets for interactive rotation. Bantay uses the original 3D
geometry, fur, walking planner and pose correction. Nico and Tito Ben use the
adult reference height of 1.68 m and Aling Tess uses 1.60 m provisionally.
Edit scale.json to refine these heights.

See [walking](WALKING.md) and [scale](../SCALE.md). Camera B keys contain
seconds, target x/y/z, view height, azimuth and elevation. Keep the logo clear.
For a different duration update the planner, capture count and verification
together. The legacy story bridge and named demos use separate render paths.

Three.js is bundled under the [MIT license](THREE-LICENSE.txt).
