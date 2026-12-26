from pathlib import Path
import subprocess as sp, json

bounds = [0, 720, 1393, 1815, 2205, 2375, 2546, 3000, 3479, 3526, 3600]


def probe(f):
    return json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(f)]
        )
    )["streams"]


with open("clips.txt", "w") as out:
    for a, b in zip(bounds, bounds[1:]):
        f = Path("takes/%04d.mp4" % a)
        v = probe(f)[0]
        assert int(v["nb_frames"]) == b - a and v["r_frame_rate"] == "60/1", (f, v)
        print("file", f, file=out)
        print("duration", format((b - a) / 60, ".9f"), file=out)
dst = "Kuya-Rod-Camera-Preview.mp4"
sp.run(
    (
        "ffmpeg -y -v error -xerror -f concat -safe 1 -i clips.txt -i effects.wav -map 0:v -map 1:a -c:v copy -t 60 -af afade=t=out:st=59.48:d=0.52 -c:a aac -b:a 192k -movflags +faststart "
        + dst
    ).split(),
    check=True,
)
v, a = probe(dst)
print(
    [
        (x["codec_name"], x["duration"], x["nb_frames"], x["avg_frame_rate"])
        for x in [v, a]
    ],
    flush=True,
)
assert (v["width"], v["height"], v["avg_frame_rate"], v["nb_frames"]) == (
    1080,
    1920,
    "60/1",
    "3600",
)
assert all(abs(float(s["duration"]) - 60) < 0.002 for s in (v, a))
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-i",
        dst,
        "-map",
        "0:a",
        "-f",
        "null",
        "-",
        "-map",
        "0:v",
        "-vf",
        "fps=1,scale=135:240,tile=10x6",
        "-frames:v",
        "1",
        "-y",
        "framing.jpg",
    ],
    check=True,
)
print("Verified", Path(dst).stat().st_size)
