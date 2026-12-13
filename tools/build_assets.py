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
    # Pure typographic plate: NO framed motif (it read as an empty image
    # placeholder next to the real portrait). Big serif name fills the plate;
    # decoration is lines, arcs, ghost glyph, particles only.
    w, h = 900, 425
    roles = ["Computer Science Student", "Working Student @ dSPACE",
              "Photographer &amp; Poet", "Chess \u00b7 Arena International Master"]
    role_texts = ""
    for i, r in enumerate(roles):
        role_texts += (f'<text class="role" x="92" y="318" font-family="{MONO}" '
                       f'font-size="20" letter-spacing="1" fill="{t["ink"]}" '
                       f'style="animation-delay:{i*4}s">{r}<tspan class="cursor" fill="{t["accent"]}">_</tspan></text>')
    def letters(word, base):
        return "".join(
            f'<tspan class="lt" style="animation-delay:{base+i*0.045:.2f}s">{ch}</tspan>'
            for i, ch in enumerate(word))
    pts = [(120, 390, 2.2, 7, 0), (340, 400, 1.6, 9, 2), (560, 392, 2, 8, 4),
           (80, 120, 1.8, 8, 3), (760, 70, 1.4, 7, 2.5), (660, 360, 1.7, 11, 6),
           (830, 300, 1.5, 10, 1), (850, 90, 1.8, 9, 5)]
    dots = "".join(f'<circle cx="{700+ (i%6)*32}" cy="{250+(i//6)*32}" r="2.2" fill="{t["faint"]}" opacity=".55"/>'
                   for i in range(24))
    arcs = "".join(f'<circle cx="900" cy="0" r="{r}" fill="none" stroke="{t["line"]}" stroke-width="1.2"/>'
                   for r in (90, 150, 215, 285))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jakob Szarkowicz \u2014 computer science, photographs and poems">
<style>
.lt{{animation:rise .9s cubic-bezier(.2,.7,.2,1) backwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(26px)}}to{{opacity:1;transform:translateY(0)}}}}
.fade{{animation:fadein 1.2s ease backwards}}
@keyframes fadein{{from{{opacity:0}}to{{opacity:1}}}}
.frame{{stroke-dasharray:2700;stroke-dashoffset:2700;animation:draw 2.6s ease .2s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.rule{{stroke-dasharray:820;stroke-dashoffset:820;animation:draw 1.8s ease .8s forwards}}
.role{{opacity:0;animation:role 16s linear infinite}}
@keyframes role{{0%{{opacity:0;transform:translateY(12px)}}3%{{opacity:1;transform:translateY(0)}}
21%{{opacity:1;transform:translateY(0)}}25%,100%{{opacity:0;transform:translateY(-12px)}}}}
.cursor{{animation:blink 1.05s steps(1) infinite}}
@keyframes blink{{0%,55%{{opacity:1}}56%,100%{{opacity:0}}}}
.leak{{animation:leak 14s ease-in-out infinite alternate}}
@keyframes leak{{from{{transform:translate(0,0);opacity:.5}}to{{transform:translate(90px,28px);opacity:.9}}}}
.ghost{{animation:ghost 9s ease-in-out infinite alternate}}
@keyframes ghost{{from{{transform:translateY(0)}}to{{transform:translateY(-14px)}}}}
.orbit{{transform-origin:812px 88px;animation:spin 40s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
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
<radialGradient id="leakg"><stop offset="0" stop-color="{t['glow']}" stop-opacity=".65"/>
<stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="{w}" height="{h}"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{w}" height="{h}" fill="url(#bggrad)"/>
{arcs}
<text class="ghost" x="688" y="330" font-family="{SERIF}" font-style="italic" font-size="300" fill="{t['accent']}" opacity=".10">J</text>
<ellipse class="leak" cx="200" cy="30" rx="380" ry="160" fill="url(#leakg)"/>
<ellipse class="leak" cx="840" cy="410" rx="320" ry="140" fill="url(#leakg)" style="animation-delay:-7s"/>
{dots}
{particles(t, pts)}
<rect class="frame" x="20" y="20" width="{w-40}" height="{h-40}" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
<text class="fade" x="56" y="66" font-family="{MONO}" font-size="14" letter-spacing="4.5" fill="{t['muted']}" style="animation-delay:.1s">GITHUB \u00b7 SHARKOFWITCH \u00b7 EST. PADERBORN</text>
<rect class="fade" x="56" y="82" width="130" height="3" fill="url(#accentgrad)" style="animation-delay:.35s"/>
<text x="52" y="168" font-family="{SERIF}" font-size="88" fill="{t['ink']}">{letters("Jakob",0.15)}</text>
<text x="52" y="252" font-family="{SERIF}" font-size="88" fill="{t['ink']}">{letters("Szarkowicz",0.45)}<tspan class="fade" fill="{t['accent']}" style="animation-delay:1s">.</tspan></text>
<text class="fade" x="56" y="318" font-family="{MONO}" font-size="20" fill="{t['accent']}" style="animation-delay:1.2s">&gt;</text>
{role_texts}
<line class="rule" x1="56" y1="342" x2="844" y2="342" stroke="{t['line']}"/>
<text class="fade" x="56" y="372" font-family="{MONO}" font-size="13.5" letter-spacing="2" fill="{t['muted']}" style="animation-delay:1.4s">B.SC. INFORMATIK \u00b7 UNIVERSIT\u00c4T PADERBORN</text>
<text class="fade" x="844" y="372" text-anchor="end" font-family="{MONO}" font-size="13.5" letter-spacing="2" fill="{t['muted']}" style="animation-delay:1.55s">DSPACE \u00b7 PHOTOGRAPHY \u00b7 CHESS</text>
<text class="fade" x="56" y="398" font-family="{SERIF}" font-style="italic" font-size="17" fill="{t['muted']}" style="animation-delay:1.65s">Computer science, photographs &amp; poems \u2014 held still.</text>
<g class="orbit"><circle cx="812" cy="88" r="34" fill="none" stroke="{t['accent']}" stroke-dasharray="3 7" opacity=".8"/><circle cx="846" cy="88" r="4" fill="{t['accent']}"/></g>
<circle cx="812" cy="88" r="4" fill="{t['accent']}"/>
{grain(w, h, 0.05)}
</g>
</svg>
'''


# ---------------------------------------------------------------- hero (animated, roles integrated)
def hero_anim(t, theme):
    # Left plate of the hero field; portrait.jpg sits right of it in README
    # at 68% / 32% inside ONE table cell. Two cells broke the alignment:
    # GitHub cell padding shrinks the narrower portrait column
    # proportionally more, leaving its bottom ~15px above the plate and a
    # dark gutter between. In one cell both widths share the same content
    # box, and 815x476 gives 0.68/(815/476) == 0.32/(640/794), so bottoms
    # are flush at any width. Roles cycle INSIDE the plate (SMIL, keyTimes
    # end at 1); no separate roles strip below the hero.
    w, h = 815, 476
    roles = ["Computer Science Student", "Working Student @ dSPACE",
             "Photographer &amp; Poet", "Chess &#183; Arena International Master"]
    role_texts = ""
    for i, r in enumerate(roles):
        if i == 0:
            kt, vals, base = "0;0.23;0.25;1", "1;1;0;0", ' opacity="1"'
        elif i == 3:
            kt, vals, base = "0;0.75;0.77;0.98;1", "0;0;1;1;1", ' opacity="0"'
        else:
            a, b = i * 0.25, (i + 1) * 0.25
            kt = f"0;{a:.2f};{a+0.02:.2f};{b-0.02:.2f};{b:.2f};1"
            vals, base = "0;0;1;1;0;0", ' opacity="0"'
        role_texts += (f'<text x="92" y="308" font-family="{MONO}" font-size="19" '
                       f'letter-spacing="1" fill="{t["ink"]}"{base}>{r}'
                       f'<tspan class="cursor" fill="{t["accent"]}">_</tspan>'
                       f'<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" '
                       f'dur="16s" repeatCount="indefinite"/></text>')
    def letters(word, base):
        return "".join(
            f'<tspan class="lt" style="animation-delay:{base+i*0.045:.2f}s">{ch}</tspan>'
            for i, ch in enumerate(word))
    pts = [(110, 420, 2.2, 7, 0), (320, 430, 1.6, 9, 2), (540, 422, 2, 8, 4),
           (70, 110, 1.8, 8, 3), (700, 70, 1.4, 7, 2.5), (620, 390, 1.7, 11, 6),
           (760, 300, 1.5, 10, 1), (780, 90, 1.8, 9, 5)]
    dots = "".join(f'<circle cx="{610+(i%6)*30}" cy="{250+(i//6)*30}" r="2.2" fill="{t["faint"]}" opacity=".55"/>'
                   for i in range(24))
    arcs = "".join(f'<circle cx="{w}" cy="0" r="{r}" fill="none" stroke="{t["line"]}" stroke-width="1.2"/>'
                   for r in (90, 150, 215, 285))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jakob Szarkowicz \u2014 computer science, photographs and poems. Computer Science Student, Working Student at dSPACE, Photographer and Poet, Chess Arena International Master.">
<style>
.lt{{animation:rise .9s cubic-bezier(.2,.7,.2,1) backwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(26px)}}to{{opacity:1;transform:translateY(0)}}}}
.fade{{animation:fadein 1.2s ease backwards}}
@keyframes fadein{{from{{opacity:0}}to{{opacity:1}}}}
.frame{{stroke-dasharray:2600;stroke-dashoffset:2600;animation:draw 2.6s ease .2s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.rule{{stroke-dasharray:700;stroke-dashoffset:700;animation:draw 1.8s ease .8s forwards}}
.cursor{{animation:blink 1.05s steps(1) infinite}}
@keyframes blink{{0%,55%{{opacity:1}}56%,100%{{opacity:0}}}}
.leak{{animation:leak 14s ease-in-out infinite alternate}}
@keyframes leak{{from{{transform:translate(0,0);opacity:.5}}to{{transform:translate(80px,24px);opacity:.9}}}}
.ghost{{animation:ghost 9s ease-in-out infinite alternate}}
@keyframes ghost{{from{{transform:translateY(0)}}to{{transform:translateY(-14px)}}}}
.orbit{{transform-origin:724px 82px;animation:spin 40s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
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
<radialGradient id="leakg"><stop offset="0" stop-color="{t['glow']}" stop-opacity=".65"/>
<stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="{w}" height="{h}"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{w}" height="{h}" fill="url(#bggrad)"/>
{arcs}
<text class="ghost" x="596" y="372" font-family="{SERIF}" font-style="italic" font-size="280" fill="{t['accent']}" opacity=".10">J</text>
<ellipse class="leak" cx="180" cy="26" rx="340" ry="150" fill="url(#leakg)"/>
<ellipse class="leak" cx="760" cy="450" rx="300" ry="130" fill="url(#leakg)" style="animation-delay:-7s"/>
{dots}
{particles(t, pts)}
<rect class="frame" x="18" y="18" width="{w-36}" height="{h-36}" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
<text class="fade" x="52" y="60" font-family="{MONO}" font-size="13.5" letter-spacing="4" fill="{t['muted']}" style="animation-delay:.1s">GITHUB \u00b7 SHARKOFWITCH \u00b7 EST. PADERBORN</text>
<rect class="fade" x="52" y="76" width="120" height="3" fill="url(#accentgrad)" style="animation-delay:.35s"/>
<text x="48" y="152" font-family="{SERIF}" font-size="80" fill="{t['ink']}">{letters("Jakob",0.15)}</text>
<text x="48" y="228" font-family="{SERIF}" font-size="80" fill="{t['ink']}">{letters("Szarkowicz",0.45)}<tspan class="fade" fill="{t['accent']}" style="animation-delay:1s">.</tspan></text>
<text class="fade" x="52" y="266" font-family="{SERIF}" font-style="italic" font-size="19" fill="{t['muted']}" style="animation-delay:1.1s">Computer science, photographs &amp; poems \u2014 held still.</text>
<text class="fade" x="52" y="308" font-family="{MONO}" font-size="19" fill="{t['accent']}" style="animation-delay:1.2s">&gt;</text>
{role_texts}
<line class="rule" x1="52" y1="334" x2="{w-52}" y2="334" stroke="{t['line']}"/>
<text class="fade" x="52" y="364" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t['muted']}" style="animation-delay:1.4s">B.SC. INFORMATIK \u00b7 UNIVERSIT\u00c4T PADERBORN</text>
<text class="fade" x="{w-52}" y="364" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t['muted']}" style="animation-delay:1.55s">DSPACE \u00b7 PHOTOGRAPHY \u00b7 CHESS</text>
<line x1="52" y1="396" x2="{w-52}" y2="396" stroke="{t['line']}"/>
<text class="fade" x="52" y="424" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{t['faint']}" style="animation-delay:1.7s">PLATE I \u2014 THE WORK &amp; THE AUTHOR</text>
<text class="fade" x="{w-52}" y="424" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{t['faint']}" style="animation-delay:1.8s">EST. PADERBORN \u00b7 2006</text>
<g class="orbit"><circle cx="724" cy="82" r="32" fill="none" stroke="{t['accent']}" stroke-dasharray="3 7" opacity=".8"/><circle cx="756" cy="82" r="4" fill="{t['accent']}"/></g>
<circle cx="724" cy="82" r="4" fill="{t['accent']}"/>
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
<path d="M320 24 L328 32 L320 40 L312 32 Z" fill="{t['accent']}" opacity=".8"/>
<path d="M880 24 L888 32 L880 40 L872 32 Z" fill="{t['accent']}" opacity=".8"/>
<line x1="20" y1="14" x2="20" y2="50" stroke="{t['line']}"/><line x1="1180" y1="14" x2="1180" y2="50" stroke="{t['line']}"/>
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
<defs><pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="{t['line']}"/></pattern></defs>
<rect x="330" y="0" width="270" height="{h}" fill="url(#dots)" opacity=".5"/>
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


# ---------------------------------------------------------------- captions
def caption(t, left, right, w):
    h = 44
    fs, ls = (15, 2.5) if w >= 500 else (12.5, 1.2)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{left} {right}">
<style>.fade{{animation:fadein 1.2s ease .4s backwards}}@keyframes fadein{{from{{opacity:0}}to{{opacity:1}}}}</style>
<rect width="{w}" height="{h}" fill="{t['bg']}"/>
<line x1="0" y1="6" x2="{w}" y2="6" stroke="{t['accent']}" stroke-width="2"/>
<text class="fade" x="2" y="32" font-family="{MONO}" font-size="{fs}" letter-spacing="{ls}" fill="{t['muted']}">{left}</text>
<text class="fade" x="{w-2}" y="32" text-anchor="end" font-family="{MONO}" font-size="{fs}" letter-spacing="{ls}" fill="{t['faint']}">{right}</text>
</svg>
'''


# ---------------------------------------------------------------- headers
SECTIONS = [
    ("work", "01", "Selected Work", "SIX PLATES \u00b7 WEB, MAC, BROWSER", "aperture"),
    ("stack", "02", "Stack", "TOOLS OF THE TRADE", "layers"),
    ("live", "03", "GitHub, Live", "NUMBERS, UPDATED BY THEMSELVES", "pulse"),
    ("photo", "04", "Photography &amp; Chess", "LIGHT, HELD STILL \u00b7 64 SQUARES", "knight"),
]


def header_motif(kind, t, cx=1128, cy=52):
    a, m = t["accent"], t["faint"]
    if kind == "aperture":
        import math
        blades = "".join(
            f'<line x1="{cx}" y1="{cy}" x2="{cx+26*math.cos(i*1.047):.0f}" '
            f'y2="{cy+26*math.sin(i*1.047):.0f}" stroke="{m}"/>'
            for i in range(6))
        return (f'<g class="hm-spin"><circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{m}"/>'
                f'{blades}<circle cx="{cx}" cy="{cy}" r="13" fill="none" stroke="{a}"/></g>'
                f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{a}"/>')
    if kind == "layers":
        return "".join(
            f'<rect class="hm-layer" x="{cx-30+i*7}" y="{cy-24+i*15}" width="60" height="11" rx="5.5" '
            f'fill="none" stroke="{a if i==1 else m}" style="animation-delay:{i*0.45}s"/>' for i in range(3))
    if kind == "pulse":
        path = (f"M{cx-38} {cy} L{cx-16} {cy} L{cx-8} {cy-18} "
                f"L{cx+4} {cy+16} L{cx+12} {cy} L{cx+38} {cy}")
        return (f'<path class="hm-pulse" d="{path}" fill="none" stroke="{a}" stroke-width="2.5"/>'
                f'<circle r="4" fill="{a}"><animateMotion dur="3.2s" repeatCount="indefinite" '
                f'path="{path}"/></circle>')
    return (f'<text class="hm-knight" x="{cx}" y="{cy+24}" text-anchor="middle" '
            f'font-size="58" fill="{a}">&#9822;</text>')


def header(t, idx, title, sub, kind):
    w, h = 1200, 118
    plain = title.replace("&amp;", "&")
    letters = "".join(
        f'<tspan class="lt" style="animation-delay:{0.12+i*0.04:.2f}s">'
        f'{"&amp;" if ch == "&" else ch}</tspan>' for i, ch in enumerate(plain))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<style>
.lt{{animation:rise .85s cubic-bezier(.2,.7,.2,1) backwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(24px)}}to{{opacity:1;transform:translateY(0)}}}}
.rule{{stroke-dasharray:1200;stroke-dashoffset:1200;animation:draw 2s ease .25s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.fade{{animation:fadein 1.1s ease backwards}}
@keyframes fadein{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
.idxdot{{animation:dot 2.8s ease-in-out infinite;transform-origin:10px 44px}}
@keyframes dot{{0%,100%{{opacity:.35;transform:scale(1)}}50%{{opacity:1;transform:scale(1.55)}}}}
.shine{{opacity:0;animation:shine 7s ease-in-out infinite}}
@keyframes shine{{0%,58%{{transform:translateX(-320px) skewX(-18deg);opacity:0}}
72%{{opacity:.55}}92%,100%{{transform:translateX(1420px) skewX(-18deg);opacity:0}}}}
.ghostnum{{animation:ghost 8s ease-in-out infinite alternate}}
@keyframes ghost{{from{{transform:translateY(0)}}to{{transform:translateY(-8px)}}}}
.hm-spin{{transform-origin:1128px 52px;animation:spin 26s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.hm-layer{{animation:layer 3.4s ease-in-out infinite}}
@keyframes layer{{0%,100%{{opacity:.4}}50%{{opacity:1}}}}
.hm-pulse{{stroke-dasharray:170;stroke-dashoffset:170;animation:pulseline 3.2s linear infinite}}
@keyframes pulseline{{to{{stroke-dashoffset:-170}}}}
.hm-knight{{animation:floaty 4.5s ease-in-out infinite}}
@keyframes floaty{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-7px)}}}}
</style>
<defs>
<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{t['glow']}" stop-opacity="0"/>
<stop offset=".5" stop-color="{t['glow']}" stop-opacity=".4"/>
<stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/>
</linearGradient>
<clipPath id="hc"><rect width="{w}" height="{h}"/></clipPath>
</defs>
<g clip-path="url(#hc)">
<rect width="{w}" height="{h}" fill="{t['bg']}"/>
<text class="ghostnum" x="1010" y="96" font-family="{SERIF}" font-style="italic" font-size="104" fill="{t['accent']}" opacity=".10">{idx}</text>
<circle class="idxdot" cx="10" cy="44" r="5" fill="{t['accent']}"/>
<text class="fade" x="28" y="52" font-family="{MONO}" font-size="17" letter-spacing="4" fill="{t['faint']}">{idx}</text>
<text x="96" y="66" font-family="{SERIF}" font-size="52" fill="{t['ink']}">{letters}</text>
<text class="fade" x="1062" y="52" text-anchor="end" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t['muted']}" style="animation-delay:.4s">{sub}</text>
{header_motif(kind, t)}
<line class="rule" x1="0" y1="94" x2="{w}" y2="94" stroke="{t['accent']}" stroke-width="2"/>
<line x1="0" y1="102" x2="{w}" y2="102" stroke="{t['line']}"/>
<rect class="shine" x="0" y="-20" width="170" height="{h+40}" fill="url(#sheen)"/>
</g>
</svg>
"""


# ---------------------------------------------------------------- roles strip
def roles_strip(t):
    # Attached directly under banner.jpg at same width: reads as one plate.
    # SMIL opacity cycle; keyTimes MUST end at 1 (else browsers drop it).
    w, h = 1200, 62
    roles = ["Computer Science Student", "Working Student @ dSPACE",
             "Photographer &amp; Poet", "Chess &#183; Arena International Master"]
    texts = ""
    for i, r in enumerate(roles):
        if i == 0:
            kt, vals, base = "0;0.23;0.25;1", "1;1;0;0", ' opacity="1"'
        elif i == 3:
            kt, vals, base = "0;0.75;0.77;0.98;1", "0;0;1;1;1", ' opacity="0"'
        else:
            a, b = i * 0.25, (i + 1) * 0.25
            kt = f"0;{a:.2f};{a+0.02:.2f};{b-0.02:.2f};{b:.2f};1"
            vals, base = "0;0;1;1;0;0", ' opacity="0"'
        texts += (f'<text x="86" y="40" font-family="{MONO}" font-size="19" letter-spacing="1.5" '
                  f'fill="{t["ink"]}"{base}>{r}'
                  f'<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" '
                  f'dur="16s" repeatCount="indefinite"/></text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Computer Science Student, Working Student at dSPACE, Photographer and Poet, Chess Arena International Master">
<style>.cursor{{animation:blink 1.05s steps(1) infinite}}
@keyframes blink{{0%,55%{{opacity:1}}56%,100%{{opacity:0}}}}</style>
<rect width="{w}" height="{h}" fill="{t['bg']}"/>
<rect x="21" y="0" width="{w-42}" height="{h-14}" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
<text x="52" y="40" font-family="{MONO}" font-size="19" fill="{t['accent']}">&gt;</text>
{texts}
<rect class="cursor" x="640" y="22" width="11" height="22" fill="{t['accent']}"/>
<text x="1150" y="40" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t['faint']}">ROLE &#183; ROTATING</text>
</svg>
"""


# ---------------------------------------------------------------- sprocket strip
def sprocket(t, theme):
    # Film-strip edge: sprocket holes + frame numbers. Used above AND below
    # the 6-photo table row so the photos read as frames in one strip.
    w, h = 1200, 54
    strip_bg = "#17130d" if theme == "light" else "#08090c"
    holes = "".join(
        f'<rect x="{i*40+8}" y="10" width="20" height="13" rx="3" fill="{t["bg"]}" opacity=".9"/>'
        for i in range(32))
    nums = "".join(
        f'<text x="{100+i*200}" y="44" text-anchor="middle" font-family="{MONO}" font-size="12" '
        f'letter-spacing="3" fill="{t["accent"]}">{i+1:02d}A &#9656;</text>' for i in range(6))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="">
<style>.holes{{animation:roll 2.8s linear infinite}}
@keyframes roll{{to{{transform:translateX(-40px)}}}}</style>
<rect width="{w}" height="{h}" fill="{strip_bg}"/>
<g class="holes">{holes}</g>
{nums}
</svg>
"""


# ---------------------------------------------------------------- chess
def chess(t, theme):
    w, h = 1200, 430
    bx, by, sq = 56, 47, 42
    squares = ""
    for r in range(8):
        for c in range(8):
            fill = t["sky1"] if (r + c) % 2 == 0 else t["hill"]
            squares += f'<rect x="{bx+c*sq}" y="{by+r*sq}" width="{sq}" height="{sq}" fill="{fill}" opacity="{0.55 if (r+c)%2 else 0.9}"/>'
    pieces = [(0,0,"\u265c"),(1,0,"\u265e"),(2,0,"\u265d"),(3,0,"\u265b"),(4,0,"\u265a"),(5,0,"\u265d"),(6,0,"\u265e"),(7,0,"\u265c"),
              (0,7,"\u2656"),(1,7,"\u2658"),(2,7,"\u2657"),(3,7,"\u2655"),(4,7,"\u2654"),(5,7,"\u2657"),(6,7,"\u2658"),(7,7,"\u2656"),
              (4,4,"\u2659"),(3,3,"\u265f")]
    glyphs = ""
    for c, r, g in pieces:
        dark_piece = r < 4
        glyphs += (f'<text x="{bx+c*sq+sq/2}" y="{by+r*sq+32}" text-anchor="middle" '
                   f'font-size="34" fill="{t["ink"] if dark_piece else t["bg"]}" '
                   f'stroke="{t["bg"] if dark_piece else t["ink"]}" stroke-width=".6">{g}</text>')
    # knight tour path across board
    pts = [(1,7),(2,5),(4,4),(6,5),(7,3),(5,2),(3,3),(1,4),(2,6),(4,7),(6,6),(7,4)]
    path = "M" + " L".join(f"{bx+c*sq+sq/2} {by+r*sq+sq/2}" for c, r in pts)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Chess \u2014 FIDE Arena International Master">
<style>
.fade{{animation:fadein 1.2s ease backwards}}
@keyframes fadein{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}
.tour{{stroke-dasharray:9 8;animation:dash 1.4s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-34}}}}
.frame{{stroke-dasharray:1600;stroke-dashoffset:1600;animation:draw 2.4s ease .2s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.knight{{animation:floaty 4.5s ease-in-out infinite}}
@keyframes floaty{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
{PARTICLE_CSS}
</style>
<defs><linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['sky1']}"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="url(#cbg)"/>
<rect class="frame" x="20" y="20" width="{w-40}" height="{h-40}" fill="none" stroke="{t['line']}" stroke-width="1.5"/>
{squares}
<rect x="{bx}" y="{by}" width="{8*sq}" height="{8*sq}" fill="none" stroke="{t['accent']}" stroke-width="2"/>
<path class="tour" d="{path}" fill="none" stroke="{t['accent']}" stroke-width="2.5" opacity=".85"/>
<circle r="6" fill="{t['accent']}"><animateMotion dur="14s" repeatCount="indefinite" path="{path}"/></circle>
{glyphs}
<text class="fade" x="470" y="104" font-family="{MONO}" font-size="14" letter-spacing="4" fill="{t['muted']}">AWAY FROM THE SCREEN</text>
<text class="fade" x="466" y="172" font-family="{SERIF}" font-size="58" fill="{t['ink']}" style="animation-delay:.2s">Chess, seriously.</text>
<text class="fade" x="470" y="224" font-family="{SERIF}" font-style="italic" font-size="25" fill="{t['muted']}" style="animation-delay:.4s">FIDE Arena International Master \u2014</text>
<text class="fade" x="470" y="260" font-family="{SERIF}" font-style="italic" font-size="25" fill="{t['muted']}" style="animation-delay:.55s">calculation as a quiet sport.</text>
<line x1="470" y1="292" x2="760" y2="292" stroke="{t['accent']}" stroke-width="2"/>
<text class="fade" x="470" y="330" font-family="{MONO}" font-size="14" letter-spacing="2.5" fill="{t['muted']}" style="animation-delay:.7s">THE DOTTED LINE IS A KNIGHT\u2019S TOUR.</text>
<text class="knight" x="1050" y="356" text-anchor="middle" font-size="120" fill="{t['accent']}" opacity=".9">\u265e</text>
{particles(t, [(520,390,2,8,0),(820,60,1.6,9,3),(1080,90,2,10,5)])}
{grain(w, h, 0.05)}
</svg>
'''


def main():
    os.makedirs(ROOT, exist_ok=True)
    for name, t in THEMES.items():
        files = {
            f"hero-anim-v2-{name}.svg": hero_anim(t, name),
            f"divider-{name}.svg": divider(t),
            f"stack-{name}.svg": stack(t),
            f"footer-v2-{name}.svg": footer(t),
            f"chess-{name}.svg": chess(t, name),
        }
        for key, idx, title, sub, kind in SECTIONS:
            files[f"header-{key}-v2-{name}.svg"] = header(t, idx, title, sub, kind)
        for order, (key, idx, title, d1, d2, label, kind) in enumerate(PROJECTS):
            files[f"plate-{key}-{name}.svg"] = card(t, idx, title, d1, d2, label, kind, order)
        for fn, content in files.items():
            with open(os.path.join(ROOT, fn), "w") as f:
                f.write(content)
    print("wrote assets to", ROOT)


if __name__ == "__main__":
    main()
