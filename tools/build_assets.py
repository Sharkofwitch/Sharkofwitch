#!/usr/bin/env python3
"""
Generates the SVG assets for the profile README (hero banner + project cards).

    python3 tools/build_assets.py

Edit tools/projects.json to change the project cards, then run the script again.
Only the Python standard library is used.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
BG = "#0b0e14"
PANEL = "#12161f"
LINE = "#262d3b"
TEXT = "#e6edf3"
SOFT = "#b4bfd3"
MUTED = "#7a869e"
AMBER = "#f7c873"
GREEN = "#9ece6a"
CYAN = "#7dcfff"


def esc(s):
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


# ---------------------------------------------------------------- pixel art
GLYPHS = {
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
}

SPRITES = {
    "camera": [
        "00011100",
        "11111111",
        "10000001",
        "10011001",
        "10100101",
        "10100101",
        "10011001",
        "11111111",
    ],
    "notebook": [
        "01111110",
        "10000001",
        "10111101",
        "10000001",
        "10111101",
        "10000001",
        "10111001",
        "01111110",
    ],
    "note": [
        "11111100",
        "10000110",
        "10000101",
        "10000111",
        "10110001",
        "10000001",
        "10110001",
        "11111111",
    ],
}


def yinyang_svg(cx, cy, r, color, hole):
    """Crisp vector yin-yang (right half filled, S-curve, two dots)."""
    h = r / 2
    d = (
        f"M{cx:g},{cy - r:g} A{r:g},{r:g} 0 0 1 {cx:g},{cy + r:g} "
        f"A{h:g},{h:g} 0 0 0 {cx:g},{cy:g} A{h:g},{h:g} 0 0 1 {cx:g},{cy - r:g} Z"
    )
    return (
        f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="none" stroke="{color}" stroke-width="2.5"/>'
        f'<path d="{d}" fill="{color}"/>'
        f'<circle cx="{cx:g}" cy="{cy - h:g}" r="{r / 6:g}" fill="{hole}"/>'
        f'<circle cx="{cx:g}" cy="{cy + h:g}" r="{r / 6:g}" fill="{color}"/>'
    )


def pixels(rows, x, y, size, color, gap=1, opacity=1.0):
    out = []
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == "1":
                out.append(
                    f'<rect x="{x + i * size:g}" y="{y + j * size:g}" width="{size - gap:g}" '
                    f'height="{size - gap:g}" rx="1" fill="{color}" opacity="{opacity}"/>'
                )
    return "".join(out)


# ---------------------------------------------------------------- hero
def build_hero():
    W, H = 900, 400
    T = 17.0
    CW = 9.6  # char width at 16px mono
    css = []

    def pct(t):
        return f"{t / T * 100:.3f}"

    def gate(name, t_on, t_off=T - 1.0):
        css.append(
            f"@keyframes {name}{{0%,{pct(t_on)}%{{opacity:0}}"
            f"{float(pct(t_on)) + 0.01:.3f}%,{pct(t_off)}%{{opacity:1}}"
            f"{float(pct(t_off)) + 3:.3f}%,100%{{opacity:0}}}}"
            f".{name}{{animation:{name} {T}s linear infinite}}"
        )

    body = []

    def typed(k, y, cmd, t_prompt, t_start, speed):
        n = len(cmd)
        x0 = 40 + 2 * CW
        width = n * CW
        t_end = t_start + n * speed
        gate(f"g{k}", t_prompt)
        css.append(
            f"@keyframes c{k}{{0%,{pct(t_start)}%{{transform:translateX(0);"
            f"animation-timing-function:steps({n},end)}}"
            f"{pct(t_end)}%,100%{{transform:translateX({width:g}px)}}}}"
            f".c{k}{{animation:c{k} {T}s linear infinite}}"
        )
        css.append(
            f"@keyframes u{k}{{0%,{pct(t_start)}%{{opacity:0}}"
            f"{float(pct(t_start)) + 0.01:.3f}%,{pct(t_end + 0.35)}%{{opacity:1}}"
            f"{float(pct(t_end + 0.35)) + 0.01:.3f}%,100%{{opacity:0}}}}"
            f".u{k}{{animation:u{k} {T}s linear infinite}}"
        )
        body.append(
            f'<g class="g{k}">'
            f'<text x="40" y="{y}" fill="{GREEN}" font-size="16" font-weight="700">$</text>'
            f'<text x="{x0:g}" y="{y}" fill="{TEXT}" font-size="16" textLength="{width:g}" '
            f'lengthAdjust="spacing" xml:space="preserve">{esc(cmd)}</text>'
            f'<rect class="cov c{k}" x="{x0:g}" y="{y - 17}" width="{width + 14:g}" height="24" fill="{BG}"/>'
            f'<rect class="cur c{k} u{k}" x="{x0:g}" y="{y - 14}" width="9" height="18" fill="{AMBER}"/>'
            f"</g>"
        )

    def out(k, y, text, color, t_on):
        gate(f"o{k}", t_on)
        body.append(
            f'<g class="o{k}"><text x="40" y="{y}" fill="{color}" font-size="16" '
            f'textLength="{len(text) * CW:g}" lengthAdjust="spacing" xml:space="preserve">{esc(text)}</text></g>'
        )

    typed(1, 238, "ls ~/projects", 0.5, 0.8, 0.085)
    out(1, 264, "portfolio/  retro-notebook/  zet-tel/  yinyang/ (private)", CYAN, 2.4)
    typed(2, 300, "echo $VIBE", 3.5, 3.8, 0.085)
    out(2, 326, "retro, but sharp.", AMBER, 5.2)

    gate("g3", 6.4)
    body.append(
        f'<g class="g3"><text x="40" y="362" fill="{GREEN}" font-size="16" font-weight="700">$</text>'
        f'<rect class="blink" x="{40 + 2 * CW:g}" y="348" width="9" height="18" fill="{AMBER}"/></g>'
    )

    css.append(
        "@keyframes blink{50%{opacity:0}}.blink{animation:blink 1s steps(1) infinite}"
        "@keyframes flick{0%,100%{opacity:1}50%{opacity:.94}93%{opacity:1}94%{opacity:.82}95%{opacity:1}}"
        ".flick{animation:flick 7s linear infinite}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.cov,.cur{display:none}}"
    )

    # pixel logo
    logo = ""
    x = 40
    for ch in "SZARK":
        logo += pixels(GLYPHS[ch], x, 68, 11, AMBER, gap=1)
        x += 5 * 11 + 11

    info = [
        ("student", "Computer Science @ UPB"),
        ("work", "Working Student @ dSpace"),
        ("focus", "Web Dev + Data Security"),
        ("builds", "macOS apps, photography"),
    ]
    info_svg = ""
    for i, (k_, v) in enumerate(info):
        y = 92 + i * 26
        info_svg += (
            f'<text x="430" y="{y}" fill="{AMBER}" font-size="14" font-weight="700">{k_}</text>'
            f'<text x="500" y="{y}" fill="{TEXT}" font-size="14">{esc(v)}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d" font-family="{MONO}">
<title id="t">Szark's Retro Hub</title>
<desc id="d">Terminal-style banner: Computer Science student and working student focusing on web development, data security and macOS apps.</desc>
<style>{"".join(css)}</style>
<defs>
  <clipPath id="win"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="13"/></clipPath>
  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".045"/></pattern>
  <radialGradient id="vig" cx="50%" cy="45%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity=".45"/></radialGradient>
</defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{BG}" stroke="{LINE}"/>
<path d="M1,40 V14 A13,13 0 0 1 14,1 H{W - 14} A13,13 0 0 1 {W - 1},14 V40 Z" fill="{PANEL}"/>
<line x1="1" y1="40.5" x2="{W - 1}" y2="40.5" stroke="{LINE}"/>
<circle cx="26" cy="20" r="6" fill="#ff5f56"/><circle cx="46" cy="20" r="6" fill="#ffbd2e"/><circle cx="66" cy="20" r="6" fill="#27c93f"/>
<text x="{W / 2:g}" y="25" fill="{MUTED}" font-size="13" text-anchor="middle">szark@retro-hub: ~</text>

<g class="flick">
  <g filter="url(#glow)" opacity=".55">{logo}</g>
  {logo}
</g>
<text x="40" y="170" fill="{MUTED}" font-size="12" letter-spacing="2">RETRO HUB // v2026.12</text>
<line x1="400" y1="72" x2="400" y2="172" stroke="{LINE}"/>
{info_svg}
<line x1="40" y1="200" x2="{W - 40}" y2="200" stroke="{LINE}" stroke-dasharray="3 5"/>
{"".join(body)}
<g clip-path="url(#win)" pointer-events="none">
  <rect x="1" y="41" width="{W - 2}" height="{H - 42}" fill="url(#scan)"/>
  <rect x="1" y="41" width="{W - 2}" height="{H - 42}" fill="url(#vig)"/>
</g>
</svg>
"""
    (ASSETS / "hero.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- cards
def build_card(p):
    W, H = 440, 204
    a = p["accent"]
    if p["icon"] == "yinyang":
        icon = yinyang_svg(60, 64, 26, a, PANEL)
    else:
        rows = SPRITES[p["icon"]]
        size = 7
        ix = 24 + (72 - len(rows[0]) * size) / 2
        iy = 28 + (72 - len(rows) * size) / 2
        icon = pixels(rows, ix, iy, size, a, gap=1)

    status = p["status"]
    st_w = len(status) * 7.6
    st_x = W - 28
    dot_x = st_x - st_w - 12

    desc = ""
    for i, line in enumerate(p["desc"]):
        desc += f'<text x="28" y="{128 + i * 21}" fill="{SOFT}" font-size="14">{esc(line)}</text>'

    chips = ""
    cx = 28
    for tag in p["tags"]:
        w = len(tag) * 6.9 + 18
        chips += (
            f'<rect x="{cx:g}" y="165" width="{w:g}" height="22" rx="5" fill="{a}" fill-opacity=".1" '
            f'stroke="{a}" stroke-opacity=".55"/>'
            f'<text x="{cx + w / 2:g}" y="180" fill="{a}" font-size="11" text-anchor="middle">{esc(tag)}</text>'
        )
        cx += w + 8

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p['title'])}: {esc(' '.join(p['desc']))}" font-family="{MONO}">
<style>@keyframes b{{50%{{opacity:.25}}}}.dot{{animation:b 1.6s steps(1) infinite}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs>
  <radialGradient id="g" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(60 60) scale(300 220)"><stop stop-color="{a}" stop-opacity=".16"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
  <pattern id="s" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".04"/></pattern>
</defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{LINE}"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="url(#g)"/>
<rect x="24" y="28" width="72" height="72" rx="10" fill="{PANEL}" stroke="{LINE}"/>
{icon}
<text x="112" y="58" fill="{TEXT}" font-size="22" font-weight="700">{esc(p['title'])}</text>
<text x="112" y="80" fill="{MUTED}" font-size="12">{esc(p['sub'])}</text>
<circle class="dot" cx="{dot_x:g}" cy="45" r="3.5" fill="{a}"/>
<text x="{st_x}" y="49" fill="{a}" font-size="11" letter-spacing="1" text-anchor="end">{esc(status)}</text>
<line x1="28" y1="110" x2="{W - 28}" y2="110" stroke="{LINE}" stroke-dasharray="2 4"/>
{desc}
{chips}
<text x="{W - 28}" y="180" fill="{MUTED}" font-size="11" text-anchor="end">{esc(p['url_label'])}</text>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="11" fill="url(#s)" pointer-events="none"/>
</svg>
"""
    (ASSETS / f"card-{p['key']}.svg").write_text(svg, encoding="utf-8")


def main():
    build_hero()
    for p in json.loads((ROOT / "tools" / "projects.json").read_text(encoding="utf-8")):
        build_card(p)
    print("assets written to", ASSETS)


if __name__ == "__main__":
    main()
