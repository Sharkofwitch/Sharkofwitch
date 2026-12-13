#!/usr/bin/env python3
"""Compose hero banner: portrait integrated into the plate (one field).
Outputs assets/banner-{light,dark}.jpg + copies in upload/ (binary upload).
1600x700. Animated roles strip (roles-strip-*.svg) attaches underneath.
"""
import os, random, shutil
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.expanduser("~/workspace/typst-cv/cv-projekt/portrait-crop.jpg")
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_IT = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
W, H = 1600, 700

THEMES = {
 "light": dict(bg=(247,243,236), bg2=(232,220,195), ink=(27,24,19), muted=(111,103,90),
               faint=(167,156,139), line=(216,207,190), accent=(169,123,47),
               duo_dark=(58,44,28), duo_light=(243,232,210)),
 "dark": dict(bg=(14,15,18), bg2=(35,39,51), ink=(236,230,216), muted=(157,150,136),
              faint=(93,89,79), line=(43,46,54), accent=(211,172,99),
              duo_dark=(24,22,20), duo_light=(216,196,158)),
}

def font(p, s): return ImageFont.truetype(p, s)
def spaced(d, xy, text, f, fill, tracking=4):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tracking
    return x

def build(name, t):
    img = Image.new("RGB", (W, H), t["bg"])
    # diagonal gradient
    grad = Image.linear_gradient("L").resize((W, H)).rotate(0)
    img = Image.composite(Image.new("RGB", (W,H), t["bg2"]), img, grad.point(lambda v: int(v*0.55)))
    d = ImageDraw.Draw(img, "RGBA")
    # ghost J (alpha-composited, draw on RGB ignores alpha)
    ghost = Image.new("RGBA", (W, H), (0,0,0,0))
    ImageDraw.Draw(ghost).text((900, 150), "J", font=font(SERIF_IT, 380), fill=t["accent"]+(34,))
    img = Image.alpha_composite(img.convert("RGBA"), ghost).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    # arcs top-right
    for r in (120, 200, 285, 375):
        d.ellipse([W-r, -r, W+r, r], outline=t["line"]+(160,), width=2)
    # dot grid
    for i in range(24):
        cx, cy = 880 + (i % 6)*36, 90 + (i//6)*36
        d.ellipse([cx-3, cy-3, cx+3, cy+3], fill=t["faint"]+(140,))
    # particles
    rnd = random.Random(7)
    for _ in range(26):
        x, y, r = rnd.randint(60, 1080), rnd.randint(50, 640), rnd.randint(2, 4)
        d.ellipse([x-r, y-r, x+r, y+r], fill=t["accent"]+(150,))
    # portrait arch right
    px, py, pw, ph = 1130, 64, 372, 520
    port = Image.open(SRC).convert("RGB")
    port = ImageOps.fit(port, (pw, ph), method=Image.LANCZOS)
    gray = ImageOps.autocontrast(port.convert("L"))
    port = ImageOps.colorize(gray, black=t["duo_dark"], white=t["duo_light"], mid=(150,125,92))
    mask = Image.new("L", (pw, ph), 0)
    md = ImageDraw.Draw(mask)
    md.pieslice([0, 0, pw, pw], 180, 360, fill=255)
    md.rectangle([0, pw//2, pw, ph], fill=255)
    img.paste(port, (px, py), mask)
    d = ImageDraw.Draw(img, "RGBA")
    d.arc([px, py, px+pw, py+pw], 180, 360, fill=t["accent"], width=4)
    d.line([px, py+pw//2, px, py+ph], fill=t["accent"], width=4)
    d.line([px+pw, py+pw//2, px+pw, py+ph], fill=t["accent"], width=4)
    d.line([px, py+ph, px+pw, py+ph], fill=t["accent"], width=4)
    # frame
    d.rectangle([28, 28, W-28, H-28], outline=t["line"], width=2)
    # text left
    spaced(d, (84, 84), "GITHUB · SHARKOFWITCH · EST. PADERBORN", font(MONO, 21), t["muted"], 5)
    d.rectangle([84, 128, 268, 133], fill=t["accent"])
    d.text((80, 158), "Jakob", font=font(SERIF, 118), fill=t["ink"])
    d.text((80, 282), "Szarkowicz", font=font(SERIF, 118), fill=t["ink"])
    tw = d.textlength("Szarkowicz", font=font(SERIF, 118))
    d.text((84+tw, 282), ".", font=font(SERIF, 118), fill=t["accent"])
    d.text((84, 432), "Computer science, photographs & poems — held still.",
           font=font(SERIF_IT, 31), fill=t["muted"])
    spaced(d, (84, 498), "B.SC. INFORMATIK · UNIVERSITÄT PADERBORN", font(MONO, 22), t["muted"], 3)
    spaced(d, (84, 538), "WORKING STUDENT · DSPACE · PHOTOGRAPHY · CHESS", font(MONO, 22), t["muted"], 3)
    # caption inside the field
    d.line([84, 608, W-84, 608], fill=t["accent"], width=3)
    spaced(d, (84, 626), "PLATE I — THE WORK & THE AUTHOR", font(MONO, 21), t["muted"], 4)
    cap = "EST. PADERBORN · 2006"
    f = font(MONO, 21)
    cw = sum(d.textlength(c, font=f)+4 for c in cap)
    spaced(d, (W-84-cw, 626), cap, f, t["faint"], 4)
    # grain
    noise = Image.effect_noise((W, H), 14).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.045)
    out = os.path.join(ROOT, "assets", f"banner-{name}.jpg")
    img.save(out, quality=88)
    os.makedirs(os.path.join(ROOT, "upload"), exist_ok=True)
    shutil.copy(out, os.path.join(ROOT, "upload", f"banner-{name}.jpg"))
    print(out, os.path.getsize(out)//1024, "KB")

if __name__ == "__main__":
    for n, t in THEMES.items():
        build(n, t)
