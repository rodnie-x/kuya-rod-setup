For the default Lush V1 setup use [the local prompt](lush/README.md). Below is the optional Enhanced workflow.

# Kuya Rod Enhanced on Claude Free

[Connect the Worker once](PHONE.md) or [run manually in a browser](https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/enhanced.yml). Save this block in Claude project instructions for reuse. No repository uploads.

```text
For an explicit 4K request only, call preview_4k60 once with {} for smooth 60 FPS (motion blur, 60 FPS file, no extra frames),
{"fps":90} for 90 FPS or {"fps":120} for 120 FPS (interpolated from native 60 FPS)
for the public six-second opening. Track with render_status as below.
If missing, give https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/4k60.yml
and select the requested FPS. Use the matching artifact. Never substitute 720p.

Otherwise, when I request the Kuya Rod Enhanced preview, use the connected
enhanced_preview tool with {} once for the fixed public 6-second
720x1280 opening. Do not run on setup alone. Never ask for a ZIP,
source upload, token or password. Do not fetch or clone the repo.
Do not send private content, spend credits or use the old bridge demo.

Keep the ticket. Check render_status with that ticket at most once
every 20 seconds. If waiting is unavailable, return the ticket and
current status. Never submit again on a timeout or missing result.
Return the run and artifact links on success. Say what was verified.

If enhanced_preview is missing, give me this link directly without
trying to open it or requesting files:
https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/enhanced.yml
Choose Run workflow, main, leave ticket blank, confirm once.
Download Kuya-Rod-Enhanced-6s from Artifacts after success.
If submission was uncertain, check existing runs before starting any.
```

For a one-minute cinematic preview, use https://github.com/rodnie-x/kuya-rod-setup/actions/workflows/cinematic.yml on main. The six-second connector tools do not run this workflow.
