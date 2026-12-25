# Kuya Rod Studio · Public starter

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
