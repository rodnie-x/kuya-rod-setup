# Kuya Rod · Barangay San Isidro

For story requests, follow [the writing guide](SCRIPTWRITING.md) first. Check the draft and wait for approval before voice or video work.

For new animation, follow [the scene scale guide](SCALE.md) and use [shared dimensions in metres](scale.json). Run `node scale-check.js` to check the reference values. Verify actual character and prop sizes, floor contact and camera framing separately. Preserve existing designs and published episodes.


## Cast V11 · default for new episodes

![Cast V11 in the renderer](original-3d/lineup.png)

Kuya Rod, Mang Bert, Lia, Nico, Aling Tess, Tito Ben and the original 3D Bantay.
[Approved silent turnaround](reference/Kuya-Rod-Cast-v11.mp4) · [Actor IDs and usage](original-3d/README.md)

## Copy a setup prompt

Choose a preset below. On mobile, expand its name and copy the code block into your AI chat. Each file also opens separately. **Original 3D is the default.** The last three options render specific public samples.

| Prompt file | Preview |
|---|---|
| [Original 3D](prompts/original-3d.md) | Default · 6s garden walk |
| [Lush V1](prompts/lush-v1.md) | Legacy · 3s silent greeting |
| [Classic 3D](prompts/classic-3d.md) | Original rig · 6s |
| [Sunlight 2.5D](prompts/sunlight-25d.md) | Illustrated finish · 6s |
| [Enhanced](prompts/enhanced.md) | 720p · 6s |
| [Cinematic](prompts/cinematic.md) | 1080p · 60 fps · 60s |
| [Ultra HD](prompts/ultra-hd.md) | Vertical 4K · 60 fps · 6s |

## Original 3D · Copy prompt

```text
Clone https://github.com/rodnie-x/kuya-rod-setup.git on main anonymously.
Read AGENTS.md, README.md and original-3d/README.md. Use Original 3D with Cast V11 from cast.js. Keep the original 3D Bantay.
Run bash setup.sh locally and show me the six-second silent MP4.
Check the walk, fur, paws, Camera B framing and fixed KR mark. Report any
missing capabilities. Never substitute a legacy preset. Keep all scripts,
recordings, timings and output private under work/. No publishing or paid APIs.
For a new story follow SCRIPTWRITING.md and wait for script approval first.
```

<details><summary>Lush V1 · Copy prompt</summary>

```text
Set up Kuya Rod with Lush V1.
Use https://github.com/rodnie-x/kuya-rod-setup.git on main.
Clone anonymously and read AGENTS.md and README.md.
For a new story, follow SCRIPTWRITING.md first. Self-check and show the
script for approval before generating audio or video.
Run locally using public demo assets only. Keep all scripts, voice-overs,
timings and outputs private in work/. Never publish, push, use paid tools
or send material to a gateway or GitHub Actions.
Read lush/README.md and run bash setup.sh lush for the Lush V1 demo.
Check the silent 320 × 568, 20 fps greeting and its first, middle and last frames.
For future scenes use layered foliage, grounded 3D acting, smooth camera
tracking and clear spacing. Keep transcript-only subtitles in the lower
safe area. When mixing local audio, keep music and effects under speech.
Verify the MP4 with ffprobe and decode it fully with FFmpeg.
Show me the private preview and wait for feedback. If you cannot run it,
explain what is missing and give the local command. Never claim an untested result.
```

</details>

<details><summary>Classic 3D · Copy prompt</summary>

```text
Set up Kuya Rod with Classic 3D.
Use https://github.com/rodnie-x/kuya-rod-setup.git on main.
Clone anonymously and read AGENTS.md and README.md.
For a new story, follow SCRIPTWRITING.md first. Self-check and show the
script for approval before generating audio or video.
Run locally using public demo assets only. Keep all scripts, voice-overs,
timings and outputs private in work/. Never publish, push, use paid tools
or send material to a gateway or GitHub Actions.
Read barangay/src/plan.py. Use the local bridge with style classic_3d.
If the environment needs setup, run bash setup.sh barangay once for dependencies.
Copy barangay/bridge.json into a fresh folder under work/. Set the copy's
top-level "style" to "classic_3d" and leave its public shots unchanged.
Run .venv/bin/python barangay/build.py --plan PATH_TO_COPY from the repo
root, replacing PATH_TO_COPY with that file's path. Use the resulting
six-second 320 × 568, 20 fps bridge preview.
Preserve the stock character rig and original hands. Review the poses,
expressions and contact shadows in both shots.
Verify the MP4 with ffprobe and decode it fully with FFmpeg.
Show me the private preview and wait for feedback. If you cannot run it,
explain what is missing and give the local command. Never claim an untested result.
```

</details>

<details><summary>Sunlight 2.5D · Copy prompt</summary>

```text
Set up Kuya Rod with Sunlight 2.5D.
Use https://github.com/rodnie-x/kuya-rod-setup.git on main.
Clone anonymously and read AGENTS.md and README.md.
For a new story, follow SCRIPTWRITING.md first. Self-check and show the
script for approval before generating audio or video.
Run locally using public demo assets only. Keep all scripts, voice-overs,
timings and outputs private in work/. Never publish, push, use paid tools
or send material to a gateway or GitHub Actions.
Read barangay/src/plan.py. Use the local bridge with style sunlight_25d.
If the environment needs setup, run bash setup.sh barangay once for dependencies.
Copy barangay/bridge.json into a fresh folder under work/. Set the copy's
top-level "style" to "sunlight_25d" and leave its public shots unchanged.
Run .venv/bin/python barangay/build.py --plan PATH_TO_COPY from the repo
root, replacing PATH_TO_COPY with that file's path. Use the resulting
six-second 320 × 568, 20 fps bridge preview.
Check the illustrated textures, soft shading, outlines and background layers.
Keep the established character designs and readable captions.
Verify the MP4 with ffprobe and decode it fully with FFmpeg.
Show me the private preview and wait for feedback. If you cannot run it,
explain what is missing and give the local command. Never claim an untested result.
```

</details>

<details><summary>Enhanced · Copy prompt</summary>

```text
Set up Kuya Rod with Enhanced.
Use https://github.com/rodnie-x/kuya-rod-setup.git on main.
Clone anonymously and read AGENTS.md and README.md.
For a new story, follow SCRIPTWRITING.md first. Self-check and show the
script for approval before generating audio or video.
Run locally using public demo assets only. Keep all scripts, voice-overs,
timings and outputs private in work/. Never publish, push, use paid tools
or send material to a gateway or GitHub Actions.
Read SETUP-PROMPT.md and run bash setup.sh enhanced locally.
Use the final 720 × 1280 opening. Inspect framing.jpg for faces, the KR
mark, caption margins, glossy lighting and object outlines.
Verify the MP4 with ffprobe and decode it fully with FFmpeg.
Show me the private preview and wait for feedback. If you cannot run it,
explain what is missing and give the local command. Never claim an untested result.
```

</details>

<details><summary>Cinematic · Copy prompt</summary>

```text
Set up Kuya Rod with Cinematic.
Use https://github.com/rodnie-x/kuya-rod-setup.git on main.
Clone anonymously and read AGENTS.md and README.md.
For a new story, follow SCRIPTWRITING.md first. Self-check and show the
script for approval before generating audio or video.
Run locally using public demo assets only. Keep all scripts, voice-overs,
timings and outputs private in work/. Never publish, push, use paid tools
or send material to a gateway or GitHub Actions.
Run bash setup.sh cinematic locally for the full public cinematic minute.
Check 1080 × 1920, 60 fps and 3,600 frames. Review camera speed changes,
motion blur, character silhouettes and subtitle legibility.
Verify the MP4 with ffprobe and decode it fully with FFmpeg.
Show me the private preview and wait for feedback. If you cannot run it,
explain what is missing and give the local command. Never claim an untested result.
```

</details>

<details><summary>Ultra HD · Copy prompt</summary>

```text
Set up Kuya Rod with Ultra HD.
Use https://github.com/rodnie-x/kuya-rod-setup.git on main.
Clone anonymously and read AGENTS.md and README.md.
For a new story, follow SCRIPTWRITING.md first. Self-check and show the
script for approval before generating audio or video.
Run locally using public demo assets only. Keep all scripts, voice-overs,
timings and outputs private in work/. Never publish, push, use paid tools
or send material to a gateway or GitHub Actions.
Run bash setup.sh 4k60 locally for the smooth six-second public opening.
Check 2160 × 3840, 60 fps and 360 frames. Review motion detail, the KR
mark and caption sharpness. Use the requested 60 fps version.
Verify the MP4 with ffprobe and decode it fully with FFmpeg.
Show me the private preview and wait for feedback. If you cannot run it,
explain what is missing and give the local command. Never claim an untested result.
```

</details>

## Start here • Original 3D

Clone this repository on its default branch and run `bash setup.sh`.
Expect a silent 6-second 320 × 568, 20 fps garden walk in `work/original-3d-*/preview.mp4`.
[Copy the AI setup prompt and read the production guide](original-3d/README.md).
Keep scripts, timing, audio and videos local under work/. Never send private work to Actions or the gateway.

| Local preset | Run from the repository root |
| --- | --- |
| Original 3D • default | `bash setup.sh` |
| Lush V1 | `bash setup.sh lush` |
| San Isidro baseline | `bash setup.sh barangay` |
| Enhanced opening | `bash setup.sh enhanced` |
| Cinematic minute | `bash setup.sh cinematic` |
| Vertical 4K | `bash setup.sh 4k60`, `4k90` or `4k120` |
| Sunlight ice demo | `bash setup.sh ice` |

The separate [bridge](GATEWAY.md) retains sunlight_25d and classic_3d for public plans.
Original 3D and Lush are local. The following public workflows are optional alternatives.

**[Render the cinematic minute](https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/cinematic.yml)** · Choose Run workflow on main. Download Kuya-Rod-Cinematic-60s within one day. Public demo only. For a private local render use `bash setup.sh cinematic`. The 1080 × 1920 preview uses 3,600 frames at 60 fps with camera speed ramps, directional motion blur, Filipino captions and local sound effects. The camera changes are isolated from the six-second presets.


**[Try vertical 4K at 60, 90 or 120 fps](https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/4k60.yml)** · Run workflow on main, select the frame rate, leave ticket blank, then download the matching artifact from Artifacts within one day. Public sample only. For a private local test run `bash setup.sh 4k120`, `bash setup.sh 4k90` or `bash setup.sh 4k60`. Six seconds, vertical 2160 × 3840, H.264 and AAC. 60 fps is the default smooth mode. It keeps 360 native frames and adds subtle directional motion blur with protected captions and logo. It cannot reproduce the temporal detail of true 120 fps. 90 fps is native. The 120 fps option renders at 60 fps, then uses bidirectional optical flow for 720 output frames. Captions and the KR logo are masked. Fast cuts and the last frame may be held. Check the tree impact for motion artifacts. This workflow is separate from the Original 3D default. The 4K file is larger and some phones may struggle with playback.


## Enhanced opening

**[Copy the setup prompt for any AI chat](SETUP-PROMPT.md)** · [Run the 720p preview on GitHub](https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/enhanced.yml)

### Phone or PC browser

1. Open the workflow link in a signed-in browser on Android, iPhone, Windows, macOS or Linux. On a small screen try desktop site mode. You need repository write access to start a run and Actions must be enabled.
2. Choose **Run workflow**, select **main**, then confirm once. Open the new run and wait for success.
3. Under **Artifacts**, download **Kuya-Rod-Enhanced-6s** within one day. Extract the ZIP in Files or your file manager. Play **Kuya-Rod-Enhanced.mp4** and review **framing.jpg** separately.
4. If you have read access only, ask a maintainer for a completed run or use the local instructions below.

The browser controls a standard public Ubuntu runner. No phone installation, AI subscription, API token or custom connector is needed. Only use the public sample here. Signed-in readers may download the artifact. Stop if asked to pay. For private work use local rendering.

### Linux, Ubuntu on Windows via WSL, or an AI with a Linux shell

On Ubuntu 24.04 with internet access, install missing prerequisites once. Skip the system install if your environment already provides these tools.

```bash
sudo apt-get update
sudo apt-get install -y git python3 python3-venv patch ffmpeg libegl1 libegl-mesa0 libgl1-mesa-dri libgl1 libglib2.0-0t64
git clone --depth 1 https://github.com/rodnie-x/kuya-rod-setup.git
cd kuya-rod-setup
git rev-parse HEAD
bash setup.sh enhanced
```

Already in a current checkout? Run only the last two commands. Keep the commit ID to repeat that revision. The script prints the verified output path under `work/enhanced-*/`. It creates a fresh baseline, applies [the patch](barangay/kuya-rod-enhanced.patch) in a copy, renders 900 × 1600 down to 720 × 1280 in two parts and verifies the joined H.264/AAC file by decoding it. The intermediate 320 × 568 preview is expected. On a patch error stop and check your revision. Never apply it twice.

The original patch targeted `0377847`. This command includes it for the current opening. Keep the 3D character highlights, 2.5D outlined scenery, tree impact, KR mark and single-line captions. The cyan guide appears only in the review sheet. Check the headband near 2 seconds and the tree landing. Only this opening is tuned. Other scenes need individual adaptation and approval.

Free chat capabilities vary. A model without terminal access, Mesa, network access or enough runtime can guide the browser steps. For Claude, follow the [one-time Worker setup](PHONE.md). The updated Worker offers enhanced_preview. No source upload is needed. The local desktop gateway is for legacy demos.

## Legacy demos and optional integrations

[Phone setup for Claude Free](PHONE.md)

[Claude Desktop gateway and script prompts](GATEWAY.md) · Use only public material on GitHub Actions.


### Legacy San Isidro 320 × 568 workflow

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

For local use only, run `bash setup.sh barangay` from an existing checkout.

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

## Ice demo prompt

```text
Set up https://github.com/rodnie-x/kuya-rod-setup on Linux using
anonymous HTTPS. Never ask for source uploads. Read AGENTS.md and README.md.
Check prerequisites, run bash setup.sh ice from the root, and verify the
15-second silent MP4. Show it to me privately with its duration and
resolution. Keep the sunlight look, original hands and soft captions.
Use work/ for drafts. Never request GitHub credentials, use paid services,
push, publish or upload. Wait for feedback before making a new episode.
```

## Local prerequisites and ice example

Use Python 3.12 with venv, GNU patch, FFmpeg with libx264 and ffprobe,
Mesa EGL and OpenGL 3.3. On Ubuntu these packages include python3-venv,
patch, ffmpeg, libegl1, libegl-mesa0, libgl1-mesa-dri, libgl1 and libglib2.0-0.
Allow access to PyPI for the first install.

```sh
git clone https://github.com/rodnie-x/kuya-rod-setup.git
cd kuya-rod-setup
bash setup.sh ice
```

Or [download the ZIP](https://github.com/rodnie-x/kuya-rod-setup/archive/refs/heads/main.zip),
extract it, and run `bash setup.sh ice` inside the extracted directory. Each run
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
