#!/usr/bin/env python3
"""Compose profile banner: portrait + typographic text in ONE field, no captions.
Outputs assets/banner-light.jpg / banner-dark.jpg (1600x700)."""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
import os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTRAIT = os.path.expanduser("~/workspace/typst-cv/cv-projekt/portrait-crop.jpg")
W, H = 1600, 700
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
MONO = "/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf"

def font(p, s): return ImageFont.truetype(p, s)
def tracked(d, xy, text, f, fill, tracking=4):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tracking
    return x - tracking

def duotone(im, dark, light):
    g = ImageOps.grayscale(im)
    g = ImageOps.autocontrast(g, cutoff=1)
    return ImageOps.colorize(g, black=dark, white=light)

def banner(theme):
    if theme == "light":
        bg, ink, muted, brass, line = (247,243,236),(27,24,19),(111,103,90),(169,123,47),(216,207,190)
        duo = ((58,46,32),(250,244,230))
    else:
        bg, ink, muted, brass, line = (14,15,18),(236,230,216),(157,150,136),(211,172,99),(43,46,54)
        duo = ((10,11,14),(232,222,200))
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img, "RGBA")
    # grain
    random.seed(7)
    for _ in range(2600):
        x, y = random.randrange(W), random.randrange(H)
        a = random.randrange(6, 20)
        d.point((x, y), fill=(ink[0], ink[1], ink[2], a))
    # hairline frame
    d.rectangle([28, 28, W-29, H-29], outline=line+(255,), width=2)
    d.rectangle([40, 40, W-41, H-41], outline=line+(120,), width=1)
    # portrait right, arch crop, inside same field
    pw, ph, px, py = 430, 520, W-40-430-46, 70
    port = Image.open(PORTRAIT).convert("RGB")
    port = ImageOps.fit(port, (pw, ph), method=Image.LANCZOS, centering=(0.5, 0.32))
    port = duotone(port, *duo)
    port = ImageEnhance.Contrast(port).enhance(1.04)
    mask = Image.new("L", (pw, ph), 0)
    md = ImageDraw.Draw(mask)
    md.pieslice([0, 0, pw, pw], 180, 360, fill=255)
    md.rectangle([0, pw//2, pw, ph], fill=255)
    img.paste(port, (px, py), mask)
    # arch outline
    d.arc([px, py, px+pw, py+pw], 180, 360, fill=brass+(255,), width=3)
    d.line([px, py+pw//2, px, py+ph], fill=brass+(255,), width=3)
    d.line([px+pw, py+pw//2, px+pw, py+ph], fill=brass+(255,), width=3)
    d.line([px, py+ph, px+pw, py+ph], fill=brass+(255,), width=3)
    # text left
    x = 96
    tracked(d, (x, 122), "GITHUB · SHARKOFWITCH", font(MONO, 25), brass, 5)
    d.text((x-4, 170), "Jakob", font=font(SERIF, 128), fill=ink)
    wname = d.textlength("Szarkowicz", font=font(SERIF, 128))
    d.text((x-4, 302), "Szarkowicz", font=font(SERIF, 128), fill=ink)
    d.text((x-4+wname+6, 302), ".", font=font(SERIF, 128), fill=brass)
    d.text((x, 458), "Computer science, photographs & poems.", font=font(SERIF_I, 40), fill=muted)
    d.line([x, 532, x+150, 532], fill=brass+(255,), width=4)
    tracked(d, (x, 558), "B.SC. INFORMATIK · UNIVERSITÄT PADERBORN", font(MONO, 24), ink, 3)
    tracked(d, (x, 596), "WORKING STUDENT · DSPACE", font(MONO, 24), muted, 3)
    out = os.path.join(ROOT, "assets", f"banner-{theme}.jpg")
    img.save(out, quality=88, subsampling=1)
    print(out, os.path.getsize(out))

if __name__ == "__main__":
    banner("light"); banner("dark")
