# Kuya Rod scene scale

Read scale.json before creating an episode or importing a character. Use metres in the scene and seconds for time. Dimensions are art direction estimates, not measurements of real people or construction standards.

## Before blocking a shot

1. Use Y up and place the finished floor at Y = 0. Measure each upright character in a neutral pose from sole to crown, excluding hats. Measure dogs at the withers. Preserve the original head, hands and body proportions. Multiply the whole rig and local attachment offsets by target height divided by measured height once. Do not apply that multiplier to world translations.
2. For every new prop, record its dimensions, units, pivot and intended contact points in the private episode manifest. Use the same asset ID and measurements in later shots and episodes. For a missing size, use a known dimension or estimate against a door, hand or paving tile and document the estimate. Keep components relative to their parent. A close-up changes the camera, never the object.
3. For Three.js, load scale.json as DIM. Use scale-check.js on the assembled neutral models. For a legacy engine use equivalent world bounds after converting from native units. Preserve old renders. Do not apply these settings to an already scaled rig again.
4. Compare a neutral lineup of actors, the dog, a door and gate at equal depth. Then examine the real camera at the beginning, end and every change in direction or contact. A distant gate can look too small. Establish the full gate beside the dog before pushing in. Change framing or staging if perspective obscures the relationship. Avoid forced resizing.
5. Check feet, paw shadows, grips, hinge sweeps, door clearance and leg room at the actual animation poses. Check the walking path through both gate leaves. A lying dog must fit under the raised bed with clearance. If needed, change the hiding place or furniture design. Never shrink the dog. Check captions against faces and action.
6. Record exceptions, test results and the scale version with the private render. Stop for failed checks and repair the asset or shot. Keep all scripts, recordings and personal references private.

## Portable check

Run node scale-check.js from this directory for preset consistency. To check a model, call checkSize(label, measuredMetres, targetMetres) from the module after obtaining its world bounds. Use the reference pose before motion. For example, checkSize("Rod", bounds.max.y - bounds.min.y, DIM.standing_height["Kuya Rod"]). For Bantay use the shoulder landmark above the floor. The default check cannot inspect arbitrary models by itself.
