# Kuya Rod · Barangay San Isidro
[Phone setup for Claude Free](PHONE.md)

[Claude Desktop gateway and script prompts](GATEWAY.md) · Use only public material on GitHub Actions.


## Render with GitHub Actions

[Open the preview workflow](https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/preview.yml).
With write access choose **Run workflow**, keep **main**, then confirm.
Open the completed run and download **Kuya-Rod-6s** under Artifacts.
Extract Kuya-Rod.mp4. The public demo has local effects, no voice or music.
Anyone signed into GitHub with read access can download it for one day.
Only the public demo belongs here. Keep private material out of this repository.

The workflow runs manually on standard public Ubuntu runners. It uses no
paid APIs. Anonymous readers cannot start it. An agent with an authorized
GitHub integration supporting workflow dispatch can use this prompt.

```text
Use GitHub Actions in rodnie-x/kuya-rod-setup. Dispatch preview.yml on
main once. Do not run a local install. Monitor that run, report its URL
and provide the Kuya-Rod-6s artifact link when successful. If possible,
decode the MP4 and verify 6 seconds, 320x568, 20 fps and audio. Distinguish
workflow checks from your own. If you cannot dispatch, give me the direct
workflow link and the manual steps. Never ask for a token or password.
```

## Paste into an agent

```text
Clone https://github.com/rodnie-x/kuya-rod-setup.git anonymously on Linux
or fetch https://codeload.github.com/rodnie-x/kuya-rod-setup/zip/refs/heads/main
and extract it. Read AGENTS.md and README.md. Run bash setup.sh barangay
from the root. Verify and show the six-second MP4 privately. Use existing
assets and local effects only. No login, paid services, pushes or uploads.
Stop for review. If blocked, report the exact missing capability.
```

The command sets up the Python environment and renders the opening at
320 × 568, 20 fps with local effects. No voice or music is included.
See Linux requirements below. For an explicitly requested full visual
demo run `.venv/bin/python barangay/build.py --full` (105.25 seconds).
Each build prints the verified output path in work/. A text-only chat
cannot run the renderer. Internet access is needed for the initial download.

## Continuing the series

Kuya Rod leads. He makes the choice, tests it, corrects a mistake and lands
the last line. Mang Bert is his neighbor. Target 90–120 seconds of Filipino
storytelling, explanation and dry comedy. Show the problem first, then a
failed attempt, a visible fix, a familiar science comparison and a callback.
Show the walk between locations. Keep both characters in shared action,
overlap camera moves and hold still for reactions and physical tests.

The public example contains animation source and substitute captions.
The private scripts, approved history, voice and final mix are excluded.
Use barangay/start.json for the starting map and cast. To continue the demo,
keep Bert’s house, garage, sofa, fan and fenced mango sprout. Rod lives next
door. The wheel beside the bridge turns without a generator. No car or AC.
Keep new episodes and numbered history files locally under work/. See
barangay/story.py for the state planner. Pass the last approved state and
a draft to plan(). Save a proposed change only after review. The legacy
approval verifier in the private project is separate from this demo.

Edit scene code in barangay/src/ for new actions. replay.py maps the
scene clocks, irrigation.py defines the creek and wheel, and timing.py
reads the demo captions. Changing text alone does not stage a new story.

## Separate ice demo

Render a silent 15-second animation on Linux with the sunlight look, stitched
jacket, original hands, animated ice and bowl, rice valley, tracking camera,
captions and KR mark. No GitHub login, voice service or subscription is needed.

## Copy this prompt

```text
Set up https://github.com/rodnie-x/kuya-rod-setup on Linux using
anonymous HTTPS or an extracted ZIP. Read AGENTS.md and README.md.
Check prerequisites, run bash setup.sh from the root, and verify the
15-second silent MP4. Show it to me privately with its duration and
resolution. Keep the sunlight look, original hands and soft captions.
Use work/ for drafts. Never request GitHub credentials, use paid services,
push, publish or upload. Wait for feedback before making a new episode.
```

## Run locally

Use Python 3.12 with venv, GNU patch, FFmpeg with libx264 and ffprobe,
Mesa EGL and OpenGL 3.3. On Ubuntu these packages include python3-venv,
patch, ffmpeg, libegl1, libegl-mesa0, libgl1-mesa-dri, libgl1 and libglib2.0-0.
Allow access to PyPI for the first install.

```sh
git clone https://github.com/rodnie-x/kuya-rod-setup.git
cd kuya-rod-setup
bash setup.sh
```

Or [download the ZIP](https://github.com/rodnie-x/kuya-rod-setup/archive/refs/heads/main.zip),
extract it, and run `bash setup.sh` inside the extracted directory. Each run
prints a new verified `work/farm-…/preview.mp4` path. The sample has 300 frames
at 540×960 and 20 fps. Silence is intentional. Mouth shapes follow written cues.
To use your own matching 15-second recording, place it locally at `work/voice.mp3` before rendering. For subsequent renders run `.venv/bin/python presets/sunlight/render.py`.

## Adapt the scene

Edit a local copy. The visual source lives in `presets/sunlight/overlay/`.
Use acting.py for body poses, tracking.py for the camera, objects.py for props,
and safe_captions.py for text. The shader changes are in engine.patch and
apply only to a fresh work folder. The generated backdrop, scene plan, captions
and written timing cues live in `presets/farm/`. The example is timed to the
ice script. For another subject, adapt the props, targets, text, timing and
acting together. This is a renderer starter. Production recordings, account
tools, full episode workflow and private project history are excluded.

## Credits

The NoCodeHack engine is distributed under Apache 2.0. See LICENSE and NOTICE.
Fredoka is under the SIL Open Font License in engine/fonts/OFL.txt.
The engine license does not grant rights to the Kuya Rod character or branding.
