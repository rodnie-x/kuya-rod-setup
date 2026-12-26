"""Interpolate the six-second UHD opening. Run in its prepared scene directory."""

import cv2 as cv, numpy as np, subprocess as sp, time
from replay import frame
from timing import subs
from safe_captions import overlay
from functools import lru_cache

cv.setNumThreads(4)
src = "original60.mp4"
dec = sp.Popen(
    [
        "ffmpeg",
        "-v",
        "error",
        "-threads",
        "3",
        "-i",
        src,
        "-an",
        "-pix_fmt",
        "yuv420p",
        "-f",
        "rawvideo",
        "-",
    ],
    stdout=sp.PIPE,
)
enc = sp.Popen(
    "ffmpeg -y -v error -f rawvideo -pixel_format yuv420p -video_size 2160x3840 -framerate 120 -i - -i".split()
    + [src]
    + "-map 0:v -map 1:a -c:a copy -c:v libx264 -preset veryfast -crf 15 -threads 4 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart candidate.mp4".split(),
    stdin=sp.PIPE,
)
w, h = 2160, 3840


def read():
    raw = dec.stdout.read(w * h * 3 // 2)
    if len(raw) != w * h * 3 // 2:
        raise RuntimeError("Incomplete source frame")
    p = np.frombuffer(raw, np.uint8)
    a = p[: w * h].reshape(h, w)
    return (
        raw,
        [a, *p[w * h :].reshape(2, h // 2, w // 2)],
        cv.resize(a, (540, 960), interpolation=cv.INTER_AREA),
    )


def grid(w, h):
    return np.stack(
        np.meshgrid(np.arange(w, dtype="f"), np.arange(h, dtype="f")), axis=2
    )


g = [grid(w, h), grid(w // 2, h // 2)]
flow = cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_FAST)


def line(i):
    t = frame(i)[1]
    return next(x for a, x in reversed(subs) if a <= t)


@lru_cache(None)
def mask(s):
    a = np.zeros((h, w), np.uint8)
    p = overlay(s)[2][:, :, 3]
    y, x = p.shape
    a[2400 - y : 2400 + y, 1080 - x : 1080 + x] = cv.resize(p, (2 * x, 2 * y))
    a[870:1050, 1668:1872] = cv.resize(cv.imread("kr.png", -1)[:, :, 3], (204, 180))
    a = cv.dilate(a, np.ones((15, 15), np.uint8))
    return [a, cv.resize(a, (w // 2, h // 2))]


start = time.time()
raw, A, a = read()
for i in range(359):
    enc.stdin.write(raw)
    nxt, B, b = read()
    change = line(i) != line(i + 1)
    if cv.absdiff(a, b).mean() > 43:
        print("cut/fast", i, flush=True)
        enc.stdin.write(raw)
    else:
        ab = flow.calc(a, b, None)
        ba = flow.calc(b, a, None)
        # Inverse maps at midpoint, evaluated on the original pixel grids
        for j, (left, right) in enumerate(zip(A, B)):
            k = min(j, 1)
            if j < 2:
                sz = (left.shape[1], left.shape[0])
                ma = cv.resize(ab * (-2 / (k + 1)), sz) + g[k]
                mb = cv.resize(ba * (-2 / (k + 1)), sz) + g[k]
            l = cv.remap(
                left, ma, None, cv.INTER_LINEAR, borderMode=cv.BORDER_REPLICATE
            )
            r = cv.remap(
                right, mb, None, cv.INTER_LINEAR, borderMode=cv.BORDER_REPLICATE
            )
            m = cv.addWeighted(l, 0.5, r, 0.5, 0)
            cv.copyTo(left, mask(line(i))[k], m)
            if change:
                cv.copyTo(left, mask(line(i + 1))[k], m)
            enc.stdin.write(m)
    raw, A, a = nxt, B, b
    if i % 40 == 0:
        print(i, round(time.time() - start, 2), flush=True)
# No next frame exists after the final source sample. Hold it for two ticks.
enc.stdin.write(raw)
enc.stdin.write(raw)
enc.stdin.close()
if dec.stdout.read(1):
    raise RuntimeError("Expected exactly 360 source frames")
if (dec.wait(), enc.wait()) != (0, 0):
    raise RuntimeError("FFmpeg interpolation failed")
print("seconds", time.time() - start)
