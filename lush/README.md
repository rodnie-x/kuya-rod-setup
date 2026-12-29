# Lush V1 • local performance and framing preset

For story requests, follow [the writing guide](../SCRIPTWRITING.md) first. Check the draft and wait for approval before voice or video work.


## Paste into a coding assistant

Clone https://github.com/rodnie-x/kuya-rod-setup.git on main. Read lush/README.md first. For new stories follow SCRIPTWRITING.md, check the draft and wait for script approval before production. Use Lush V1 locally. Run the silent demo, check the frames and use its rig, grade, foliage and framing as the starting point for requested scenes. Keep my writing, audio, previews and timing files local under work/. Never send them to a public workflow or gateway. If local execution is unavailable, give me a shot plan and say what could not run.

## Run locally

Use the standard Linux dependencies in README.md. On a clean clone run
`bash setup.sh lush` to provision the environment and render Lush V1.
Reuse an existing compatible .venv when available. For subsequent renders run `bash lush/run.sh`.
The last path is a silent three-second 320 × 568, 20 fps greeting.
Inspect 000.png, 030.png and 059.png beside it. The script patches a fresh
copy under work/. The original presets, gateway and Actions remain unchanged.
For a new scene copy the generated directory within work/ and adapt demo.py
there. Replace the demonstration caption, duration, frame range, camera,
environment and acting curves. This is a coded example, not a script parser.

## Direct every shot

- Map each spoken phrase to a visible intention, action, result and reaction.
  Look toward the target before reaching. Show the approach and contact,
  keep the grip attached as the object moves, release, then settle.
- Plant the supporting foot in world space. Alternate heel lift and landing.
  Turn the hips into travel, counter-swing the arms and shift weight before lifting.
  Test each silhouette from the actual lens. Keep elbows clear of the torso.
- In action shots frame the union of head, both shoes, moving hands and prop
  over the entire motion. Leave headroom and lead room. Use a three-quarter
  view for contact. Pull back before a second actor enters. Hold on the result.
- Use two-shots for exchanges and deliberate chest-up singles for reactions.
  Preserve eyelines and screen direction. Avoid cuts at wrists, knees or ankles.
  Keep the KR mark clear of faces. Use the lower caption lane for full-body
  action, checking platform overlays on a phone. Move the camera or reblock
  actors if a caption would cover a hand or foot.
- Layer distant canopy, midground plants and low foreground beds. Keep paths
  walkable and exclude vegetation from interiors. Check shadows and scale.
- Inspect start, contact, peak movement, release and end of every shot.
  Check in motion for sliding feet, intersections and disappearing limbs.
  Decode the complete output and verify duration against local audio.
  Pose and camera curves are authored manually. There is no collision solver.

## Continuous film and local sound

Use the following defaults for every new episode. Keep the user's words and
timing intact. Render privately under work/ at 320 × 568 and 20 fps first.

- Use flow.track with overlapping action beats and a single camera curve per
  location. Start moving toward the next speaker as the listener reacts.
  Walk between nearby sets. For distant places match screen direction across
  a doorway, a motivated detail or a foreground object. Keep the cast in
  distinct positions, including listeners. Pass projected face rectangles
  (left, top, right, bottom) to flow.check_spacing and review flagged pairs.
  Stage intentional contact separately. This check needs supplied boxes.
- Use flow.stamp after camera moves. One transcript phrase at a time, warm
  white with dark outline. No extra labels, yellow warnings or upper captions.
  Stay within x 55–258 and y 373–400. Keep shoes above the caption lane.
  The KR mark begins at (232, 66). Check actual social app overlays on a phone.
- Build an original, quiet instrumental bed to the emotional beats. Try
  restrained plucks for curiosity, bowed lows for urgency and sparse felt
  piano for reflective moments. Leave space for pauses. Place local effects
  on visible contacts, use subtle movement sounds and maintain room tone.
  Pre-balance the effects and score before mixing. Keep music roughly
  18–21 dB below speech on average. Check whispers separately.
- Prepare aligned 48 kHz PCM16 WAV files, mono or stereo, with the exact
  same sample count. Use local files only. From the repository root run

```bash
.venv/bin/python lush/mix.py work/voice.wav work/music.wav work/effects.wav work/mixed.wav
ffmpeg -n -i work/picture.mp4 -i work/mixed.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart work/review.mp4
ffmpeg -v error -xerror -i work/review.mp4 -f null -
ffprobe -v error -show_entries stream=duration,width,height,avg_frame_rate,nb_frames work/review.mp4
```

The mixer lowers music and effects under speech. Verify levels by ear and
check for clipping and sync through the end. It supplies no recordings or
automatic scene planning. Never upload private stems, scripts or results.
