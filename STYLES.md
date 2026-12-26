# Public bridge styles

This local proposal covers both actors in the public bridge scene. It uses the
existing public motions, camera, captions and lighting. Classic restores the
stock public character rig in the temporary render directory and keeps its
full depth. It does not reproduce an archived episode or import private data.

After a separately approved rollout, ask Claude to call `list_styles` with
`{}` for discovery only. Expect
`{"default":"sunlight_25d","styles":["sunlight_25d","classic_3d"]}`.

- `bridge_test` accepts `{}` or `{"style":"classic_3d"}`.
- `public_render` accepts optional `style` beside `plan` and `approved_public`.
  Require explicit approval of the exact public plan before submitting.
- Keep using `render_status` with the returned ticket.
- Omission and explicit `sunlight_25d` preserve the original workflow payload.
  Other values outside the two IDs fail. No custom models, code or uploads.

For direct local use only, add the optional style field to a copy of
barangay/bridge.json under work/ and pass that file to barangay/build.py
with --plan using the existing renderer environment. The gateway puts the
style in the workflow plan automatically. Keep renderer and gateway versions
in sync. Older renderers reject the extra field.

Offline checks from the project root with MCP already available to Python
and a modern Node runtime

    python3 -m unittest discover -s tests -p '*_test.py'
    node tests/styles.test.mjs

Both suites mock dispatch. Live jobs would expose public inputs and outputs.
