"""Shared mobile caption bounds for 1080 x 1920 frames, including outline."""
from functools import lru_cache
from pathlib import Path

import engine
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BOX = (186, 1258, 894, 1354)
STROKE = 7
LOGO_XY = (924, 228)


@lru_cache(None)
def font(size):
    face = ImageFont.truetype(Path(engine.__file__).parent / 'fonts/Fredoka.ttf', size)
    face.set_variation_by_axes([630, 98])
    return face


@lru_cache(512)
def layout(text):
    if not text.strip() or len(text.splitlines()) != 1:
        return None
    left, top, right, bottom = BOX
    # Keep phrases at a consistent size. Shrink within readable limits.
    sizes = range(68, 54, -2)
    for size in sizes:
        bounds = font(size).getbbox(text, stroke_width=STROKE)
        l, t, r, b = bounds
        if r-l <= right-left and b-t <= bottom-top:
            return size, r-l, b-t, [text], [bounds]
    return None


@lru_cache(32)
def overlay(text):
    result = layout(text)
    if not result:
        raise ValueError(f'Split caption at a word boundary before rendering: {text}')
    size, width, height, rows, boxes = result
    image = Image.new('RGBA', (width, height))
    draw = ImageDraw.Draw(image)
    l, t, _, _ = boxes[0]
    draw.text((-l, -t), text, font=font(size), fill='#fffaf1',
              stroke_width=STROKE, stroke_fill='#12101a')
    left, top, right, bottom = BOX
    return (left+right-width)//2, (top+bottom-height)//2, np.asarray(image)


def paint(frame, text):
    x, y, rgba = overlay(text)
    h, w = rgba.shape[:2]
    region = frame[y:y+h, x:x+w]
    alpha = rgba[:, :, 3:].astype(np.float32)/255
    region[:] = np.rint(region*(1-alpha) + rgba[:, :, 2::-1]*alpha)
