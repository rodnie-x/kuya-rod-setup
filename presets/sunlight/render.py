"""Build the approved review cut in a new private directory."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from install import install

preset = Path(__file__).resolve().parent
root = preset.parents[1]
work = root / "work"
work.mkdir(exist_ok=True)
folder = Path(tempfile.mkdtemp(prefix="farm-", dir=work))
print(folder, flush=True)


def run(*args):
    subprocess.run(args, cwd=folder, check=True)


install(folder)
for path in (root / "reference").iterdir():
    if not (folder/path.name).exists() and path.suffix in {".py", ".png", ".svg"}:
        shutil.copy(path, folder)
for name in ("captions.srt", "phones.json", "plan.json", "cards"):
    shutil.copy(preset.parent / "farm" / name, folder)
shutil.copy(root / "template.json", folder / "episode.json")
shutil.copy(preset / "sample.py", folder / "preview.py")
(folder / "ice-demo").touch()
voice = root / "work/voice.mp3"
if voice.is_file():
    run("ffmpeg", "-v", "error", "-i", voice, "-ar", "48000", "voice.wav")
else:
    # No recording in the public edition. Use written phoneme cues and silent AAC.
    run("ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "15", "voice.wav")
    (folder / "silent").touch()
run("ffmpeg", "-v", "error", "-i", "voice.wav", "-c:a", "aac", "-b:a", "112k", "mix.m4a")
run(sys.executable, "visemes.py")
run(sys.executable, "preview.py", "15")
meta = json.loads(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_streams", "-of", "json", "preview.mp4"], cwd=folder))
streams = {s["codec_type"]: s for s in meta["streams"]}
v = streams["video"]
if (v["width"], v["height"], int(v["nb_frames"])) != (540, 960, 300) or any(
        abs(float(streams[k]["duration"]) - 15) > .05 for k in ("video", "audio")):
    raise SystemExit("Unexpected farm preview format or duration")
run("ffmpeg", "-v", "error", "-xerror", "-i", "preview.mp4", "-f", "null", "-")
print("Verified", folder / "preview.mp4")
