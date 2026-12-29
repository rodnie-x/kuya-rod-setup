# Walking in new Three.js episodes

Use this setup for the whole cast whenever they travel on foot. Use a steady
stance for a stationary character. Preserve each design, the original proportions,
the shot's camera path, prop contacts and the authorized recording.

> Read AGENTS.md and original-3d/WALKING.md. Use the shared
> walking planner on every continuous route. Include guests, doorway steps,
> turns and Bantay's crawl. Show actual weight transfers and alternating
> foot lifts. Check floor contact and held props before exporting. Keep episode
> inputs and results under work/. Report render resolution, timing and any
> interpolation or upscaling used.

## Scene integration

Use classic scripts in this order, once per scene. Use the studio's existing
world helpers in place of runtime.js for a furnished scene.

1. three.min.js, runtime.js, dog.js, gait.js, common.js, pose.js, human.js, portraits.js, cast.js
2. Use actor(id) from cast.js for V11. Supply a shot function and camera keys in a private work folder.
3. Call plan before drawing output. The first pass samples the routes, so the
   shot must be deterministic and free of recording or playback side effects.

For custom guests only, the following lower-level example assumes a studio portrait atlas with transparent 320 × 568
frames. The numeric top and hem are the portrait crown and garment hem in pixels.
The same rig works for a guest with a supplied height, portrait bounds and map.
Use unique IDs. B is reserved for Bantay, and L has Lia's kneeling offset.

```js
const rod = walkingActor('R', 1.70, 65, 420, (t, gesture, speaks) => {
  // Supply the scene's own timed expression and mouth maps.
  return {map: textures.Rsmile0, lip: 0}
})
function drawScene(t) {
  now = t
  rod.move(-.8 + 1.3 * e(.5, 2.3, t), 0, 'kind', 0)
  bantay(0, -.9 + e(.6, 2.4, t), 0, 0, 0, 0, 0, e(2.6, 3.4, t))
  // Set the scene's Camera B keys and any prop grips here.
}
const fps = 60
const end = 4 * fps
const routes = plan(0, end, drawScene, fps)
for (let i = 0; i < end; ++i) {
  drawScene(i / fps)
  renderer.render(scene, camera)
  // Capture this frame in the private renderer.
}
```

Use metres, seconds, a level floor at y = 0 and an exclusive end frame.
Supply the same fps in both passes. Plan each continuous shot separately to
avoid joining discontinuous locations. Move the root along the intended route.
Use the original pose and prop controls after move, including actor.reach for
hand targets. Choose facing and yaw to suit the route. The planner measures
distance, chooses stride count, plants the supporting foot in world coordinates
and coordinates the hips, swinging leg and free hand. Dog stride length adjusts
to speed. Knee and paw placement follow the approved crouch.

Run check-walk.js and call checkWalk() in a fresh test scene with the included
runtime and other scripts loaded. It uses synthetic paths for the cast and a
guest at 20 and 60 fps, checks both swing sides and measures horizontal drift
during support. Reload the scene after the test.

These controls target the studio's portrait-and-limb characters and the original
Bantay rig. Other rigs need matching joint adapters. They do not solve stairs,
terrain or obstacle avoidance. Check the actual render at foot plants, fast turns,
kneeling and hand contacts. Allow enough frames for each step.
