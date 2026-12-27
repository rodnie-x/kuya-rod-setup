"""Private production helpers for the 320 x 568 Lush preview."""
import cv2 as cv
import numpy as np
from scipy.interpolate import PchipInterpolator


def track(keys):
    """Interpolate time, target xyz, view height, azimuth and elevation in degrees."""
    rows = np.asarray(keys, float)
    curve = PchipInterpolator(rows[:, 0], rows[:, 1:], axis=0)
    def sample(t):
        x, y, z, h, az, el = curve(np.clip(t, rows[0, 0], rows[-1, 0]))
        a, b = np.radians([az, el])
        u = np.array([np.sin(a)*np.cos(b), np.sin(b), np.cos(a)*np.cos(b)])
        distance = h * .5 / np.tan(np.radians(17))
        return np.r_[np.array([x, y, z]) + distance*u, -u, distance, 34, 0]
    return sample


def check_spacing(boxes, gap=6):
    """Return pairs of projected face boxes too close in screen pixels."""
    return [(i, j) for i, (l, t, r, b) in enumerate(boxes)
            for j, (x, y, z, w) in enumerate(boxes[:i])
            if min(r, z)+gap > max(l, x) and min(b, w)+gap > max(t, y)]


def stamp(frame, caption, mark):
    if frame.shape != (568, 320, 3):
        raise ValueError("Use the vertical 320p preview")
    h, w = caption.shape[:2]
    if w > 198:
        caption = cv.resize(caption, (198, round(198*h/w)), interpolation=cv.INTER_AREA)
    h, w = caption.shape[:2]
    x, y = 156-w//2, 385-h//2
    if x < 55 or x+w > 258 or y < 373 or y+h > 400 or h < 12:
        raise ValueError("Split caption into shorter phrases")
    for left, top, img, opacity in [(x, y, caption, 1), (232, 66, mark, .69)]:
        dst = frame[top:top+img.shape[0], left:left+img.shape[1]]
        alpha = img[:, :, 3:] * (opacity / 255.)
        dst[:] = dst*(1-alpha) + img[:, :, :3]*alpha
