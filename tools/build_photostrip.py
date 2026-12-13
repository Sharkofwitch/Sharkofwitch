#!/usr/bin/env python3
"""Compose the animated photostrip: one integrated element, no text.

Six szark.org photos as frames in a black film strip; sprocket holes top
and bottom scroll with the frames in a seamless horizontal loop.
Downloads the 384x580 cover-cropped frames via weserv (same URLs the
README used before), composes with PIL, writes upload/photostrip-v2.webp.

Run: python3 tools/build_photostrip.py
"""
import io
import os
import urllib.request

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
UPLOAD = os.path.join(HERE, "..", "upload")

PHOTOS = [
    "1790414929855-between-the-lights.jpeg",
    "1774214904586-standing-still-while-the-light-moves-on.jpeg",
    "1774215868416-where-the-grass-glows-and-time-slows.jpeg",
    "1774215209622-effigy-at-the-edge-of-day.jpeg",
    "1756312446076-captain-of-the-sidewalk.jpg",
    "1756312329608-midday-pause.jpeg",
]

W, H = 1200, 344          # canvas
FRAME_W, FRAME_H = 180, 272
GAP = 12
PERIOD = FRAME_W + GAP    # 192; loop width = 6 * 192 = 1152
TOP = (H - FRAME_H) // 2  # 36 sprocket band
N_FRAMES = 64
DURATION_MS = 90          # 5.76 s per loop
STRIP_BG = (18, 15, 11)
HOLE = (247, 243, 236)
EDGE = (60, 52, 40)


def fetch(name):
    url = (f"https://images.weserv.nl/?url=ssl:www.szark.org/api/photos/{name}"
           f"&w=384&h=580&fit=cover&q=85")
    with urllib.request.urlopen(url, timeout=30) as r:
        return Image.open(io.BytesIO(r.read())).convert("RGB")


def main():
    frames_src = [fetch(n).resize((FRAME_W, FRAME_H), Image.LANCZOS)
                  for n in PHOTOS]
    loop_w = PERIOD * len(frames_src)
    out = []
    for i in range(N_FRAMES):
        off = round(i * loop_w / N_FRAMES)
        img = Image.new("RGB", (W, H), STRIP_BG)
        d = ImageDraw.Draw(img)
        # Photos: tile the duplicated sequence far enough that the right
        # edge stays covered at every offset. off runs to loop_w (1152),
        # so k must reach (W + loop_w) / PERIOD ~= 12.3; the old range
        # ending at 7 left a growing blank black segment on the right
        # before the loop reset. x is taken modulo the sequence width
        # implicitly: frame k % 6 at k*PERIOD - off repeats every loop_w.
        for k in range(-1, len(frames_src) + W // PERIOD + 3):
            x = k * PERIOD - off + GAP // 2
            if x + FRAME_W < 0 or x > W:
                continue
            img.paste(frames_src[k % len(frames_src)], (x, TOP))
            d.rectangle([x - 1, TOP - 1, x + FRAME_W, TOP + FRAME_H],
                        outline=EDGE, width=1)
        # sprocket holes, scrolling with the strip (spacing 48 divides loop)
        for band_y in (11, H - 25):
            for hx in range(-48, W + 48, 48):
                x = hx - (off % 48)
                d.rounded_rectangle([x, band_y, x + 24, band_y + 14],
                                    radius=4, fill=HOLE)
        out.append(img)

    os.makedirs(UPLOAD, exist_ok=True)
    webp = os.path.join(UPLOAD, "photostrip-v2.webp")
    out[0].save(webp, save_all=True, append_images=out[1:],
                duration=DURATION_MS, loop=0, quality=50, method=6)
    print(webp, os.path.getsize(webp) // 1024, "KB")


if __name__ == "__main__":
    main()
