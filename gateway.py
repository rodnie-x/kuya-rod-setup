"""Local, stdio-only MCP gateway for one public rendering workflow."""
import json
from pathlib import Path
import subprocess
import time
import uuid
from mcp.server.fastmcp import FastMCP
from barangay.src.plan import DEFAULT, STYLES, Style, check_style, validate

app = FastMCP("Kuya Rod public renders")
repo = "rodnie-x/kuya-rod-setup"
base = f"repos/{repo}/actions"
workflow = base + "/workflows/preview.yml"
last = -1000.0

def api(route, data=None):
    cmd = ["gh", "api", route]
    if data is not None:
        cmd += ["--method", "POST", "--input", "-"]
    result = subprocess.run(cmd, input=json.dumps(data) if data else None,
                            text=True, capture_output=True, timeout=30)
    if result.returncode:
        raise RuntimeError("GitHub request failed. Check gh auth status and Actions access locally. Check existing runs before retrying.")
    return json.loads(result.stdout or '{}')

@app.tool()
def list_styles() -> dict:
    """List bridge styles without starting a job. Style applies to both actors."""
    return {"default":DEFAULT, "styles":list(STYLES)}


def styled(plan, style):
    check_style(style)
    if isinstance(plan, dict) and "style" in plan:
        raise ValueError("Pass style beside plan, not inside it")
    validate(plan)
    return plan if style == DEFAULT else dict(plan, style=style)


@app.tool()
def bridge_test(style: Style = DEFAULT) -> dict:
    """Start one six-second public bridge demo with built-in generic captions."""
    demo=json.loads(Path(__file__).with_name('barangay').joinpath('bridge.json').read_text())
    return dispatch(styled(demo,style))

@app.tool()
def public_render(plan: dict, approved_public: bool = False, style: Style = DEFAULT) -> dict:
    """Submit explicitly public material only. Inputs and video are public. Never send private scripts.
    plan = {"seconds":6 or integer 90..120,"shots":[[startSec, speaker, camera, action, caption],...]}.
    Start at 0. Speaker R/B/N. Camera wide/pair/rod/bert/wheel/lamp/feet/drive/coffee.
    Actions idle/point/ask/shrug/search/fit/test/fix/light/aim/find/pour/offer/sip.
    Split captions with | into short phrases of about 16 characters. Max 60 shots.
    """
    if approved_public is not True:
        raise ValueError("Explicit approval for public use is required")
    return dispatch(styled(plan,style))

def dispatch(plan):
    global last
    ticket = uuid.uuid4().hex[:16]
    if time.monotonic()-last < 60:
        raise ValueError("Wait a minute before starting another render")
    if any(
            run['status']!='completed' for run in api(workflow + "/runs?per_page=10")['workflow_runs']):
        raise ValueError("Another preview is still running")
    last = time.monotonic()
    api(workflow + "/dispatches", {"ref":"main","inputs":{
        "ticket": ticket, "plan": json.dumps(plan, ensure_ascii=False)}})
    return {"ticket":ticket, "status":"submitted", "next":"Call render_status with this ticket in 15 seconds. Do not resubmit."}

@app.tool()
def render_status(ticket: str) -> dict:
    """Check a public gateway ticket and return the run and available artifact links."""
    if len(ticket)!=16 or any(c not in '0123456789abcdef' for c in ticket):
        raise ValueError("Invalid ticket")
    for r in api(workflow + "/runs?per_page=50")['workflow_runs']:
        if r['display_title'] != "Kuya Rod "+ticket:
            continue
        result = {"status":r['conclusion'] or r['status'], "url":r['html_url']}
        if r['conclusion']=='success':
            result['downloads'] = [r['html_url']+'/artifacts/'+str(a['id'])
                for a in api(base+'/runs/'+str(r['id'])+'/artifacts')['artifacts'] if not a['expired']]
        return result
    return {"status":"not yet visible or outside last 50 runs"}

if __name__=='__main__':
    app.run(transport='stdio')
