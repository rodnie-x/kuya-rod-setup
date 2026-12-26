from director import *
import subprocess as sp, time

name, start, end = sys.argv[1:]
start, end = int(start), int(end)
m = load(name)
print(name, start, end, flush=True)
st = time.time()
# Soft shoulder, warm key and lifted ambient interior light.
x = np.arange(256, dtype=np.float32) / 255
grade = []
for power in [0.89, 0.76]:
    y = x**power
    grade.append(
        np.uint8(
            255
            * np.clip(np.stack([y * 0.987, y, y * 1.012], axis=-1)[:, None, :], 0, 1)
        )
    )
indoor = name in ["indoor", "gindoor"]
grid = np.stack(np.meshgrid(np.arange(W, dtype="f"), np.arange(H, dtype="f")), axis=2)
flow = cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_ULTRAFAST)


def expose(img, small, last):
    if last is None or cv.absdiff(small, last).mean() > 39:
        return img
    u = flow.calc(small, last, None)
    speed = cv.magnitude(u[:, :, 0], u[:, :, 1])
    u *= np.minimum(0.40, 2.2 / (speed + 0.001))[:, :, None]
    delta = cv.resize(u, (W, H))
    a = cv.remap(
        img, grid + delta, None, cv.INTER_LINEAR, borderMode=cv.BORDER_REPLICATE
    )
    b = cv.remap(
        img, grid - delta, None, cv.INTER_LINEAR, borderMode=cv.BORDER_REPLICATE
    )
    return cv.addWeighted(img, 0.48, cv.addWeighted(a, 0.5, b, 0.5, 0), 0.52, 0)


def prep(p):
    a = p[:, :, 3:] / 255.0
    return np.float32(p[:, :, 2::-1] * a), np.float32(1 - a)


@lru_cache(None)
def title(s):
    return prep(overlay(s)[2])


logo = cv.resize(cv.imread("kr.png", -1), (102, 90), interpolation=cv.INTER_AREA)
logo[:, :, 3] = logo[:, :, 3] * 0.69
logo = prep(logo)


def over(f, p, x, y):
    rgb, a = p
    h, w = a.shape[:2]
    r = f[y - h // 2 : y - h // 2 + h, x - w // 2 : x - w // 2 + w]
    r[:] = rgb + r * a


last = None
enc = sp.Popen(
    (
        "ffmpeg -nostdin -y -v error -xerror -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 17 -threads 2 -pix_fmt yuv420p takes/%04d.mp4"
        % start
    ).split(),
    stdin=sp.PIPE,
)
for i in range(start, end):
    n, t = clockat(i)
    assert n == name
    img = m.r.draw(t * 60, still=True)
    small = cv.cvtColor(
        cv.resize(img, (270, 480), interpolation=cv.INTER_AREA), cv.COLOR_BGR2GRAY
    )
    img = expose(img, small, last)
    last = small
    img = cv.LUT(img, grade[int(indoor)])
    line = next(line for a, line in reversed(subs) if a <= t)
    over(img, title(line), 540, 1200)
    over(img, logo, 885, 480)
    if i > 3575:
        img = cv.convertScaleAbs(img, alpha=0.5 + 0.5 * cos(pi * (i - 3575) / 24))
    enc.stdin.write(img)
    if (i - start) % 120 == 0:
        print(i, round(time.time() - st, 2), flush=True)
enc.stdin.close()
assert enc.wait() == 0
print("finished", end, round(time.time() - st, 2), flush=True)
