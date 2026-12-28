# Kuya Rod · Local Claude Desktop gateway

For story requests, follow [the writing guide](SCRIPTWRITING.md) first. Check the draft and wait for approval before voice or video work.


This optional MCP server is a local process. There is no hosted endpoint, subscription or incoming network port. Claude needs a desktop client with local MCP tools enabled. A phone chat or web reader alone cannot run this. The client may ask for tool approval. The gateway uses the computer’s GitHub CLI authorization. Never paste credentials into a prompt or a config file.

## One-time setup

Install GitHub CLI and uv on the computer running Claude Desktop. Sign in locally with `gh auth login` using an account with Actions write access. Use an OS credential manager. Check `gh auth status`. Clone the public repo and keep it on disk.

    git clone https://github.com/rodnie-x/kuya-rod-setup.git

In Claude Desktop’s developer settings, edit the local MCP server configuration. Merge this entry into the existing mcpServers object, replacing both paths with your absolute paths. Find uv using `which uv` or `where.exe uv`. On Windows use forward slashes in paths. Ensure gh is on the desktop app's PATH. Restart Claude Desktop.

```json
{
  "mcpServers": {
    "kuya-rod": {
      "command": "/absolute/path/to/uv",
      "args": ["run", "--no-project", "--with", "mcp>=1.12,<2", "/absolute/path/to/kuya-rod-setup/gateway.py"]
    }
  }
}
```

## First prompt

> Use kuya-rod bridge_test once. Poll render_status with the returned ticket every 20 seconds until complete. Return the run and artifact links. Never resubmit on timeout. If the tool is unavailable, tell me and stop.

## Public demo only

> Use the kuya-rod tools. Follow SCRIPTWRITING.md. Stop for approval of the draft and public use before dispatching any demo. Topic = Why does water turn the wheel? Use no private material. Write a fresh 105-second conversational Filipino comedy at the San Isidro bridge. Kuya Rod leads and tests his idea. Mang Bert challenges him. Start with a visible oddity in three seconds. Establish stakes by 20 seconds. Show a failed test and Rod spotting the cause by 45 seconds. Pay it off physically by 60 seconds. Explain the science using a familiar object after the payoff. Verify the fact before rendering. End on a dry callback from Rod. No intro or joke explanation. Use short natural sentences. Honor the existing homes, garage, fenced sprout, bridge and wheel. Keep the two neighbors in frame for reactions. Use only supported shots from public_render. Split captions at natural word boundaries with | into phrases of 16 characters or less. Call public_render once with approved_public true and the new plan. Poll render_status every 20 seconds and give me the download and run links. No extra dispatches or paid services. If the tools are missing, stop.

## Limits and privacy

Only submit original public-safe demonstrations. GitHub workflow inputs, logs and videos may be visible to others. Artifacts expire in one day and GitHub requires sign-in for downloads. Use the standard public runner only. No private script or recording is needed. This does not maintain private series history.

The plan describes a bridge animatic, with two actors, limited gestures, camera presets, caption groups, water sounds and preset props. It cannot synthesize arbitrary scenes from prose. The optional experiment sequence uses search, fit, test, fix, light, aim, find, pour, offer and sip in order. Each cue triggers once. Use ask, point, idle and shrug between cues. The camera moves to a named view over 0.78 seconds. Example data is in [bridge.json](barangay/bridge.json). Run locally after setup with `.venv/bin/python barangay/build.py --plan barangay/bridge.json`. Use local files only for unreleased material.
