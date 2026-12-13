#!/usr/bin/env python3
"""Generate Jakob's animated profile README assets (light & dark).

Full-custom, self-hosted animated SVGs: CSS keyframes inside each SVG run
when GitHub serves the file as an <img> (camo). No external services except
the stats cards referenced directly in README.md.

Design: szark.org gallery plate (off-white, serif, mono labels) meets
macfolio's calm dark, with a brass accent. The hero is a text plate; the
portrait sits beside it as a real assets/portrait.jpg <img> in README.md
(embedded base64 photos do not render in iPhone WebKit).

Run: python3 tools/build_assets.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "assets")

THEMES = {
    "light": dict(bg="#f7f3ec", panel="#fbf8f1", ink="#1b1813", muted="#6f675a",
                  faint="#a79c8b", line="#d8cfbe", accent="#a97b2f", accent2="#c9a24d",
                  sky1="#e8dcc3", sky2="#c9b48a", hill="#8a7a5c", glow="#e9cf9a"),
    "dark": dict(bg="#0e0f12", panel="#14161b", ink="#ece6d8", muted="#9d9688",
                 faint="#5d594f", line="#2b2e36", accent="#d3ac63", accent2="#f0d49a",
                 sky1="#232733", sky2="#3d4356", hill="#565d73", glow="#8a6f35"),
}

SERIF = "Georgia, 'Times New Roman', serif"
MONO = "'SF Mono', Menlo, Consolas, monospace"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def grain(w, h, opacity):
    return (f'<filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" '
            f'numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>'
            f'<rect width="{w}" height="{h}" filter="url(#g)" opacity="{opacity}" pointer-events="none"/>')


def particles(t, seed_points):
    out = []
    for i, (x, y, r, dur, delay) in enumerate(seed_points):
        out.append(
            f'<circle class="pt" cx="{x}" cy="{y}" r="{r}" fill="{t["accent"]}" '
            f'style="animation-duration:{dur}s;animation-delay:{delay}s"/>')
    return "".join(out)


PARTICLE_CSS = """
.pt{opacity:0;animation:float linear infinite}
@keyframes float{0%{opacity:0;transform:translateY(14px)}18%{opacity:.75}
55%{opacity:.35}100%{opacity:0;transform:translateY(-46px)}}
"""


# ---------------------------------------------------------------- hero
def hero(t, theme):
    # Text plate only: the portrait sits beside it as a real <img> in the
    # README (embedded base64 photos do not render in iPhone WebKit).
    # 900x425 at 71% width matches portrait.jpg (640x794) at 27% height.
    w, h = 900, 425
    roles = ["Computer Science Student", "Working Student @ dSPACE",
              "Photographer &amp; Poet", "Chess · Arena International Master"]
    role_texts = ""
    for i, r in enumerate(roles):
        role_texts += (f'<text class="role" x="92" y="296" font-family="{MONO}" '
                       f'font-size="20" letter-spacing="1" fill="{t["ink"]}" '
                       f'style="animation-delay:{i*4}s">{r}<tspan class="cursor" fill="{t["accent"]}">_</tspan></text>')
    name = "Jakob Szarkowicz"
    letters = "".join(
        f'<tspan class="lt"{" dx=\"16\"" if i == 6 else ""} style="animation-delay:{0.15+i*0.045:.2f}s">{ch if ch != " " else ""}</tspan>'
        for i, ch in enumerate(name))
    pts = [(120, 380, 2.2, 7, 0), (300, 395, 1.6, 9, 2), (520, 385, 2, 8, 4),
           (80, 150, 1.8, 8, 3), (430, 70, 1.4, 7, 2.5), (600, 350, 1.7, 11, 6),
           (700, 385, 1.5, 10, 1), (840, 90, 1.8, 9, 5)]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jakob Szarkowicz — computer science, photographs and poems">
<style>
.lt{{animation:rise .9s cubic-bezier(.2,.7,.2,1) backwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(24px)}}to{{opacity:1;transform:translateY(0)}}}}
.fade{{animation:fadein 1.2s ease backwards}}
@keyframes fadein{{from{{opacity:0}}to{{opacity:1}}}}
.frame{{stroke-dasharray:2700;stroke-dashoffset:2700;animation:draw 2.6s ease .2s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.role{{opacity:0;animation:role 16s linear infinite}}
@keyframes role{{0%{{opacity:0;transform:translateY(12px)}}3%{{opacity:1;transform:translateY(0)}}
21%{{opacity:1;transform:translateY(0)}}25%,100%{{opacity:0;transform:translateY(-12px)}}}}
.cursor{{animation:blink 1.05s steps(1) infinite}}
@keyframes blink{{0%,55%{{opacity:1}}56%,100%{{opacity:0}}}}
.leak{{animation:leak 14s ease-in-out infinite alternate}}
@keyframes leak{{from{{transform:translate(0,0);opacity:.5}}to{{transform:translate(90px,28px);opacity:.9}}}}
.spin-slow{{transform-origin:746px 118px;animation:spin 46s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.sun{{animation:sun 7s ease-in-out infinite alternate}}
@keyframes sun{{from{{transform:translateY(6px)}}to{{transform:translateY(-10px)}}}}
{PARTICLE_CSS}
</style>
<defs>
<linearGradient id="bggrad" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['sky1']}"/>
</linearGradient>
<linearGradient id="accentgrad" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{t['accent']}"/><stop offset=".5" stop-color="{t['accent2']}"/>
<stop offset="1" stop-color="{t['accent']}">
<animate attributeName="offset" values="0;1;0" dur="7s" repeatCount="indefinite"/></stop>
</linearGradient>
<linearGradient id="scenegrad" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{t['sky2']}"/><stop offset="1" stop-color="{t['sky1']}"/>
</linearGradient>
<radialGradient id="leakg"><stop offset="0" stop-color="{t['glow']}" stop-opacity=".65"/>
<stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="{w}" height="{h}"/></clipPath>
<clipPath id="scene"><rect x="664" y="58" width="180" height="238"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{w}" height="{h}" fill="url(#bggrad)"/>
<ellipse class="leak" cx="200" cy="40" rx="360" ry="160" fill="url(#leakg)"/>
<ellipse class="leak" cx="820" cy="400" rx="320" ry="140" fill="url(#leakg)" style="animation-delay:-7s"/>
{particles(t, pts)}
<rect class="frame" x="20" y="20" width="{w-40}" height="{h-40}" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
<text class="fade" x="56" y="72" font-family="{MONO}" font-size="14" letter-spacing="4.5" fill="{t['muted']}" style="animation-delay:.1s">GITHUB · SHARKOFWITCH</text>
<rect class="fade" x="56" y="90" width="110" height="3" fill="url(#accentgrad)" style="animation-delay:.35s"/>
<text x="52" y="172" font-family="{SERIF}" font-size="63" fill="{t['ink']}">{letters}</text>
<text class="fade" x="56" y="222" font-family="{SERIF}" font-style="italic" font-size="27" fill="{t['muted']}" style="animation-delay:1s">Computer science, photographs &amp; poems.</text>
<text class="fade" x="56" y="296" font-family="{MONO}" font-size="20" fill="{t['accent']}" style="animation-delay:1.2s">&gt;</text>
{role_texts}
<line class="fade" x1="56" y1="330" x2="620" y2="330" stroke="{t['line']}" style="animation-delay:1.3s"/>
<text class="fade" x="56" y="362" font-family="{MONO}" font-size="13.5" letter-spacing="2" fill="{t['muted']}" style="animation-delay:1.4s">B.SC. INFORMATIK · UNIVERSITÄT PADERBORN</text>
<text class="fade" x="56" y="388" font-family="{MONO}" font-size="13.5" letter-spacing="2" fill="{t['muted']}" style="animation-delay:1.55s">WORKING STUDENT · DSPACE · PADERBORN</text>
<g clip-path="url(#scene)">
<rect x="664" y="58" width="180" height="238" fill="url(#scenegrad)"/>
<circle class="sun" cx="788" cy="128" r="30" fill="{t['accent']}" opacity=".9"/>
<path d="M664 296 L716 208 L762 252 L800 222 L844 258 L844 296 Z" fill="{t['hill']}"/>
<path d="M664 296 L700 240 L744 272 L786 246 L844 282 L844 296 Z" fill="{t['ink']}" opacity=".28"/>
</g>
<rect x="664" y="58" width="180" height="238" fill="none" stroke="{t['accent']}" stroke-width="1.5"/>
<g class="spin-slow" opacity=".85">
<circle cx="746" cy="118" r="16" fill="none" stroke="{t['accent']}" stroke-dasharray="4 6"/>
</g>
<circle cx="746" cy="118" r="3.5" fill="{t['accent']}"/>
<text class="fade" x="664" y="326" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{t['muted']}" style="animation-delay:1.6s">PLATE I — LIGHT</text>
<text class="fade" x="844" y="326" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t['faint']}" style="animation-delay:1.6s">szark.org</text>
<text class="fade" x="664" y="388" font-family="{SERIF}" font-style="italic" font-size="16" fill="{t['muted']}" style="animation-delay:1.7s">held still →</text>
{grain(w, h, 0.05)}
</g>
</svg>
'''


# ---------------------------------------------------------------- divider
def divider(t):
    w, h = 1200, 64
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="">
<style>
.wave{{stroke-dasharray:7 9;animation:dash 1.6s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-32}}}}
.pulse{{animation:pulse 2.6s ease-in-out infinite;transform-origin:600px 32px}}
@keyframes pulse{{0%,100%{{transform:scale(1);opacity:.9}}50%{{transform:scale(1.7);opacity:.45}}}}
</style>
<path class="wave" d="M20 32 Q 170 4, 320 32 T 620 32 T 920 32 T 1180 32" fill="none" stroke="{t['accent']}" stroke-width="2" opacity=".75"/>
<path d="M20 32 Q 170 56, 320 32 T 620 32 T 920 32 T 1180 32" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
<circle r="5" fill="{t['accent']}"><animateMotion dur="9s" repeatCount="indefinite" path="M20 32 Q 170 4, 320 32 T 620 32 T 920 32 T 1180 32"/></circle>
<circle class="pulse" cx="600" cy="32" r="6" fill="none" stroke="{t['accent']}"/>
<circle cx="600" cy="32" r="3" fill="{t['accent']}"/>
</svg>
'''


# ---------------------------------------------------------------- cards
PROJECTS = [
    ("szark", "01", "szark.org", "Photography portfolio —", "photographs paired with poems.", "SZARK.ORG", "aperture"),
    ("macfolio", "02", "jsz1.me", "macfolio — a macOS desktop", "in the browser, an iPhone on mobile.", "JSZ1.ME", "window"),
    ("retro-notebook", "03", "RetroNotebook", "A notes app for macOS", "with a nostalgic twist.", "OPEN SOURCE", "notebook"),
    ("zettel", "04", "zettel", "Markdown editor in your browser.", "Nothing to install — just write.", "ZETTEL.JSZ1.ME", "hash"),
    ("yinyang", "05", "Yīnyáng", "Chinese learning app for iPhone,", "testable in the browser.", "YINGYANG.JSZ1.ME", "yinyang"),
    ("contact", "06", "Contact", "For work, photographs,", "or a good conversation.", "CONTACT@SZARK.ORG", "letter"),
]


def motif(kind, t, cx=512, cy=86):
    a, m = t["accent"], t["faint"]
    if kind == "aperture":
        blades = "".join(
            f'<line x1="{cx}" y1="{cy}" x2="{cx+30*__import__("math").cos(i*1.047):.0f}" '
            f'y2="{cy+30*__import__("math").sin(i*1.047):.0f}" stroke="{m}"/>'
            for i in range(6))
        return (f'<g class="motif-spin"><circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{m}"/>'
                f'{blades}<circle cx="{cx}" cy="{cy}" r="15" fill="none" stroke="{a}"/></g>'
                f'<circle cx="{cx}" cy="{cy}" r="4" fill="{a}"/>')
    if kind == "window":
        return (f'<rect x="{cx-34}" y="{cy-24}" width="68" height="48" rx="7" fill="none" stroke="{m}"/>'
                f'<line x1="{cx-34}" y1="{cy-10}" x2="{cx+34}" y2="{cy-10}" stroke="{m}"/>'
                f'<circle class="dot" cx="{cx-24}" cy="{cy-17}" r="3.5" fill="{a}"/>'
                f'<circle class="dot" cx="{cx-13}" cy="{cy-17}" r="3.5" fill="{m}" style="animation-delay:.5s"/>'
                f'<circle class="dot" cx="{cx-2}" cy="{cy-17}" r="3.5" fill="{m}" style="animation-delay:1s"/>'
                f'<rect class="dock" x="{cx-20}" y="{cy+12}" width="40" height="5" rx="2.5" fill="{a}"/>')
    if kind == "notebook":
        lines = "".join(
            f'<line class="wline" x1="{cx-26}" y1="{cy-14+i*14}" x2="{cx+26}" y2="{cy-14+i*14}" '
            f'stroke="{a if i == 0 else m}" style="animation-delay:{i*0.7}s"/>' for i in range(3))
        return f'<rect x="{cx-34}" y="{cy-28}" width="68" height="56" rx="4" fill="none" stroke="{m}"/>{lines}'
    if kind == "hash":
        return (f'<text class="hashfloat" x="{cx}" y="{cy+18}" text-anchor="middle" '
                f'font-family="{SERIF}" font-size="56" fill="{a}">#</text>')
    if kind == "yinyang":
        return (f'<g class="motif-spin"><circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{m}"/>'
                f'<path d="M{cx} {cy-28} A28 28 0 0 1 {cx} {cy+28} A14 14 0 0 1 {cx} {cy} '
                f'A14 14 0 0 0 {cx} {cy-28} Z" fill="{a}" opacity="0.8"/>'
                f'<circle cx="{cx}" cy="{cy-14}" r="4" fill="{t["panel"]}"/>'
                f'<circle cx="{cx}" cy="{cy+14}" r="4" fill="{a}"/></g>')
    return (f'<rect x="{cx-34}" y="{cy-22}" width="68" height="44" rx="4" fill="none" stroke="{m}"/>'
            f'<path class="flap" d="M{cx-34} {cy-22} L{cx} {cy+8} L{cx+34} {cy-22}" fill="none" stroke="{a}"/>')


CARD_CSS = """
.motif-spin{transform-origin:512px 86px;animation:spin 26s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.dot{animation:dot 2.4s ease-in-out infinite}
@keyframes dot{0%,100%{opacity:.35}50%{opacity:1}}
.dock{animation:dock 3.2s ease-in-out infinite}
@keyframes dock{0%,100%{opacity:.45}50%{opacity:1}}
.wline{stroke-dasharray:52;stroke-dashoffset:52;animation:wline 4.2s ease-in-out infinite}
@keyframes wline{0%{stroke-dashoffset:52}45%,75%{stroke-dashoffset:0}100%{stroke-dashoffset:-52}}
.hashfloat{animation:floaty 4.5s ease-in-out infinite}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
.flap{animation:flap 3.6s ease-in-out infinite;transform-origin:512px 64px}
@keyframes flap{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.55)}}
.shimmer{opacity:0;animation:shimmer 6.5s ease-in-out infinite}
@keyframes shimmer{0%,55%{transform:translateX(-260px) skewX(-18deg);opacity:0}
70%{opacity:.5}90%,100%{transform:translateX(760px) skewX(-18deg);opacity:0}}
.idxdot{animation:dot 2.8s ease-in-out infinite}
.arrow{animation:arrow 2.6s ease-in-out infinite}
@keyframes arrow{0%,100%{transform:translateX(0)}50%{transform:translateX(7px)}}
"""


def card(t, idx, title, d1, d2, label, kind, order):
    w, h = 600, 320
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="235" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<style>{CARD_CSS}</style>
<defs>
<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{t['glow']}" stop-opacity="0"/>
<stop offset=".5" stop-color="{t['glow']}" stop-opacity=".35"/>
<stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/>
</linearGradient>
<clipPath id="cc"><rect width="{w}" height="{h}"/></clipPath>
</defs>
<g clip-path="url(#cc)">
<rect width="{w}" height="{h}" fill="{t['panel']}"/>
<rect x="14" y="14" width="{w-28}" height="{h-28}" fill="none" stroke="{t['line']}"/>
<circle class="idxdot" cx="44" cy="60" r="4" fill="{t['accent']}" style="animation-delay:{order*0.4}s"/>
<text x="58" y="66" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t['faint']}">{idx}</text>
{motif(kind, t)}
<text x="44" y="152" font-family="{SERIF}" font-size="44" fill="{t['ink']}">{title}</text>
<text x="44" y="196" font-family="{SANS}" font-size="19" fill="{t['muted']}">{d1}</text>
<text x="44" y="224" font-family="{SANS}" font-size="19" fill="{t['muted']}">{d2}</text>
<line x1="44" y1="262" x2="104" y2="262" stroke="{t['accent']}" stroke-width="2"/>
<text x="44" y="290" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t['muted']}">{label}</text>
<text class="arrow" x="{w-58}" y="290" font-family="{SERIF}" font-size="20" fill="{t['accent']}">→</text>
<rect class="shimmer" x="0" y="-40" width="150" height="{h+80}" fill="url(#sheen)" style="animation-delay:{order*1.1}s"/>
{grain(w, h, 0.04)}
</g>
</svg>
'''


# ---------------------------------------------------------------- stack
def stack(t):
    chips = ["TypeScript", "React", "Next.js", "Node.js", "Python", "C#",
             "Java", "SQL", "Docker", "Git", "macOS", "LaTeX · Typst"]
    w, h = 1200, 168
    rows = [chips[:6], chips[6:]]
    out = ""
    widths = [len(c) * 11 + 52 for c in chips]
    for r, row in enumerate(rows):
        row_w = sum(widths[r*6:(r+1)*6]) + 18 * 5
        x = (w - row_w) / 2
        for i, c in enumerate(row):
            cw = widths[r*6+i]
            y = 26 + r * 72
            delay = (r * 6 + i) * 0.14
            out += (f'<g class="chip" style="animation-delay:{delay:.2f}s">'
                    f'<rect x="{x:.0f}" y="{y}" width="{cw}" height="48" rx="24" '
                    f'fill="{t["panel"]}" stroke="{t["line"]}"/>'
                    f'<circle class="cdot" cx="{x+24:.0f}" cy="{y+24}" r="4" fill="{t["accent"]}" '
                    f'style="animation-delay:{delay:.2f}s"/>'
                    f'<text x="{x+40:.0f}" y="{y+31}" font-family="{MONO}" font-size="17" '
                    f'fill="{t["ink"]}">{c}</text></g>')
            x += cw + 18
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Stack: {", ".join(chips)}">
<style>
.chip{{animation:chipin .8s cubic-bezier(.2,.7,.2,1) backwards}}
@keyframes chipin{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:translateY(0)}}}}
.cdot{{animation:cdot 3s ease-in-out infinite}}
@keyframes cdot{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
</style>
{out}
</svg>
'''


# ---------------------------------------------------------------- filmstrip
def filmstrip(t, theme):
    w, h = 1200, 252
    strip_bg = "#17130d" if theme == "light" else "#08090c"
    frame_line = "#3a3226" if theme == "light" else "#2b2e36"
    scenes = []
    captions = ["TAIPEI", "LEICA T", "POEMS", "YASHICA", "LIGHT", "CHESS"]
    for i in range(6):
        x = 36 + i * 192
        if i % 3 == 0:
            scene = (f'<rect x="{x}" y="52" width="168" height="128" fill="{t["sky1"]}"/>'
                     f'<circle class="sun" cx="{x+118}" cy="92" r="17" fill="{t["accent"]}" style="animation-delay:{i}s"/>'
                     f'<path d="M{x} 180 L{x+56} 122 L{x+104} 156 L{x+136} 132 L{x+168} 158 L{x+168} 180 Z" fill="{t["hill"]}"/>')
        elif i % 3 == 1:
            scene = (f'<rect x="{x}" y="52" width="168" height="128" fill="{t["panel"]}"/>'
                     f'<g class="ap"><circle cx="{x+84}" cy="116" r="40" fill="none" stroke="{t["faint"]}"/>'
                     f'<circle cx="{x+84}" cy="116" r="21" fill="none" stroke="{t["accent"]}"/></g>'
                     f'<circle cx="{x+84}" cy="116" r="5" fill="{t["accent"]}"/>')
        else:
            glyph = "♞" if i == 6 else "¶"
            scene = (f'<rect x="{x}" y="52" width="168" height="128" fill="{t["panel"]}"/>'
                     f'<text class="glyph" x="{x+84}" y="142" text-anchor="middle" font-family="{SERIF}" '
                     f'font-size="72" fill="{t["accent"]}">{glyph}</text>')
        scenes.append(scene +
                      f'<rect x="{x}" y="52" width="168" height="128" fill="none" stroke="{frame_line}"/>'
                      f'<text x="{x+84}" y="204" text-anchor="middle" font-family="{MONO}" font-size="12" '
                      f'letter-spacing="3" fill="{t["muted"]}">{captions[i]}</text>')
    holes = ""
    for row_y in (18, 222):
        for i in range(31):
            holes += f'<rect x="{i*40+8}" y="{row_y}" width="20" height="12" rx="3" fill="{t["bg"]}" opacity=".85"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Film strip: photography at szark.org, Leica T and Yashica, poems, chess">
<style>
.holes{{animation:roll 2.8s linear infinite}}
@keyframes roll{{to{{transform:translateX(-40px)}}}}
.sun{{animation:sun 6s ease-in-out infinite alternate}}
@keyframes sun{{from{{transform:translateY(0)}}to{{transform:translateY(-12px)}}}}
.ap{{transform-origin:center;transform-box:fill-box;animation:spin 30s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.glyph{{animation:floaty 5s ease-in-out infinite}}
@keyframes floaty{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
</style>
<rect width="{w}" height="{h}" fill="{strip_bg}"/>
<g class="holes">{holes}</g>
{''.join(scenes)}
{grain(w, h, 0.06)}
</svg>
'''


# ---------------------------------------------------------------- footer
def footer(t):
    w, h = 1200, 190
    pts = [(200, 150, 2, 8, 0), (520, 165, 1.6, 10, 3), (860, 150, 2, 9, 5), (1050, 120, 1.5, 7, 2)]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Keep it retro, keep it sharp.">
<style>
.gradline{{animation:slide 5s linear infinite}}
@keyframes slide{{to{{transform:translateX(-240px)}}}}
.fade{{animation:fadein 1.4s ease .3s backwards}}
@keyframes fadein{{from{{opacity:0}}to{{opacity:1}}}}
{PARTICLE_CSS}
</style>
<defs><linearGradient id="fl" x1="0" y1="0" x2="240" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="repeat">
<stop offset="0" stop-color="{t['accent']}"/><stop offset=".5" stop-color="{t['accent2']}"/>
<stop offset="1" stop-color="{t['accent']}"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="{t['bg']}"/>
<rect class="gradline" x="0" y="18" width="{w+240}" height="3" fill="url(#fl)"/>
{particles(t, pts)}
<text class="fade" x="600" y="104" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="40" fill="{t['ink']}">Keep it retro, keep it sharp.</text>
<text class="fade" x="600" y="150" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t['muted']}" style="animation-delay:.7s">CONTACT@SZARK.ORG · SZARK.ORG · JSZ1.ME · LINKEDIN</text>
</svg>
'''


def main():
    os.makedirs(ROOT, exist_ok=True)
    for name, t in THEMES.items():
        files = {
            f"hero-text-{name}.svg": hero(t, name),
            f"divider-{name}.svg": divider(t),
            f"stack-{name}.svg": stack(t),
            f"filmstrip-{name}.svg": filmstrip(t, name),
            f"footer-v2-{name}.svg": footer(t),
        }
        for order, (key, idx, title, d1, d2, label, kind) in enumerate(PROJECTS):
            files[f"plate-{key}-{name}.svg"] = card(t, idx, title, d1, d2, label, kind, order)
        for fn, content in files.items():
            with open(os.path.join(ROOT, fn), "w") as f:
                f.write(content)
    print("wrote assets to", ROOT)


if __name__ == "__main__":
    main()
