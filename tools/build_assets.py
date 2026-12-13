#!/usr/bin/env python3
"""Generate the profile README plates (hero + project cards), light & dark.

Design: szark.org gallery-plate (off-white, serif, mono labels, restraint)
meets macfolio's calm dark. Run: python3 tools/build_assets.py
"""
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "assets")

THEMES = {
    "light": dict(bg="#f7f3ec", panel="#fbf8f1", ink="#1b1813", muted="#6f675a",
                  faint="#a79c8b", line="#d8cfbe", accent="#a97b2f",
                  sky1="#e8dcc3", sky2="#c9b48a", hill="#8a7a5c"),
    "dark": dict(bg="#0e0f12", panel="#14161b", ink="#ece6d8", muted="#9d9688",
                 faint="#5d594f", line="#2b2e36", accent="#d3ac63",
                 sky1="#232733", sky2="#3d4356", hill="#565d73"),
}

SERIF = "Georgia, 'Times New Roman', serif"
MONO = "'SF Mono', Menlo, Consolas, monospace"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def grain(w, h, opacity):
    return (f'<filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" '
            f'numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>'
            f'<rect width="{w}" height="{h}" filter="url(#g)" opacity="{opacity}"/>')


def hero(t):
    w, h = 1200, 440
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Jakob Szarkowicz">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{t['sky1']}"/><stop offset="1" stop-color="{t['sky2']}"/>
</linearGradient>
<clipPath id="plate"><rect x="838" y="64" width="298" height="252"/></clipPath>
</defs>
<rect width="{w}" height="{h}" fill="{t['bg']}"/>
<rect x="24" y="24" width="{w-48}" height="{h-48}" fill="none" stroke="{t['line']}"/>
<text x="72" y="96" font-family="{MONO}" font-size="15" letter-spacing="4" fill="{t['muted']}">GITHUB · SHARKOFWITCH</text>
<line x1="72" y1="118" x2="132" y2="118" stroke="{t['accent']}" stroke-width="2"/>
<text x="70" y="196" font-family="{SERIF}" font-size="76" fill="{t['ink']}">Jakob Szarkowicz</text>
<text x="72" y="248" font-family="{SERIF}" font-style="italic" font-size="27" fill="{t['muted']}">Computer science, photographs &amp; poems.</text>
<text x="72" y="322" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{t['ink']}">B.SC. INFORMATIK · UNIVERSITÄT PADERBORN</text>
<text x="72" y="350" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{t['muted']}">WORKING STUDENT · dSPACE</text>
<g clip-path="url(#plate)">
<rect x="838" y="64" width="298" height="252" fill="url(#sky)"/>
<circle cx="1052" cy="128" r="26" fill="{t['accent']}" opacity="0.85"/>
<path d="M838 252 L946 176 L1022 228 L1084 192 L1136 232 L1136 316 L838 316 Z" fill="{t['hill']}" opacity="0.55"/>
<path d="M838 282 L930 224 L1010 268 L1076 238 L1136 272 L1136 316 L838 316 Z" fill="{t['hill']}" opacity="0.8"/>
</g>
<rect x="838" y="64" width="298" height="252" fill="none" stroke="{t['line']}"/>
<text x="838" y="344" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{t['muted']}">PLATE I — LIGHT, HELD STILL</text>
<text x="1136" y="344" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t['faint']}">szark.org</text>
{grain(w, h, 0.05)}
</svg>
'''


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
        return (f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{m}"/>'
                f'<circle cx="{cx}" cy="{cy}" r="17" fill="none" stroke="{a}"/>'
                f'<circle cx="{cx}" cy="{cy}" r="4" fill="{a}"/>')
    if kind == "window":
        return (f'<rect x="{cx-34}" y="{cy-24}" width="68" height="48" rx="7" fill="none" stroke="{m}"/>'
                f'<line x1="{cx-34}" y1="{cy-10}" x2="{cx+34}" y2="{cy-10}" stroke="{m}"/>'
                f'<circle cx="{cx-24}" cy="{cy-17}" r="3" fill="{a}"/><circle cx="{cx-13}" cy="{cy-17}" r="3" fill="{m}"/>'
                f'<rect x="{cx-20}" y="{cy+12}" width="40" height="5" rx="2.5" fill="{a}" opacity="0.7"/>')
    if kind == "notebook":
        lines = "".join(f'<line x1="{cx-26}" y1="{cy-14+i*14}" x2="{cx+26}" y2="{cy-14+i*14}" stroke="{m}"/>' for i in range(3))
        return f'<rect x="{cx-34}" y="{cy-28}" width="68" height="56" rx="4" fill="none" stroke="{m}"/>{lines}'
    if kind == "hash":
        return f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-family="{SERIF}" font-size="52" fill="{a}">#</text>'
    if kind == "yinyang":
        return (f'<circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{m}"/>'
                f'<path d="M{cx} {cy-28} A28 28 0 0 1 {cx} {cy+28} A14 14 0 0 1 {cx} {cy} A14 14 0 0 0 {cx} {cy-28} Z" fill="{a}" opacity="0.75"/>'
                f'<circle cx="{cx}" cy="{cy-14}" r="4" fill="{t["panel"]}"/><circle cx="{cx}" cy="{cy+14}" r="4" fill="{a}"/>')
    return (f'<rect x="{cx-34}" y="{cy-22}" width="68" height="44" rx="4" fill="none" stroke="{m}"/>'
            f'<path d="M{cx-34} {cy-22} L{cx} {cy+6} L{cx+34} {cy-22}" fill="none" stroke="{a}"/>')


def card(t, idx, title, d1, d2, label, kind):
    # Design on a 600x320 canvas, but declare a 440px natural width so two
    # cards fit side by side in the README column (Markdown images have no
    # width attribute). viewBox keeps all type proportional at that size.
    w, h = 600, 320
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="235" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<rect width="{w}" height="{h}" fill="{t['panel']}"/>
<rect x="14" y="14" width="{w-28}" height="{h-28}" fill="none" stroke="{t['line']}"/>
<text x="44" y="66" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t['faint']}">{idx}</text>
{motif(kind, t)}
<text x="44" y="152" font-family="{SERIF}" font-size="44" fill="{t['ink']}">{title}</text>
<text x="44" y="196" font-family="{SANS}" font-size="19" fill="{t['muted']}">{d1}</text>
<text x="44" y="224" font-family="{SANS}" font-size="19" fill="{t['muted']}">{d2}</text>
<line x1="44" y1="262" x2="104" y2="262" stroke="{t['accent']}" stroke-width="2"/>
<text x="44" y="290" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t['muted']}">{label}</text>
<text x="{w-44}" y="290" text-anchor="end" font-family="{SERIF}" font-size="20" fill="{t['accent']}">→</text>
{grain(w, h, 0.04)}
</svg>
'''


def main():
    os.makedirs(ROOT, exist_ok=True)
    for stale in ("hero-light.svg", "hero-dark.svg"):
        path = os.path.join(ROOT, stale)
        if os.path.exists(path):
            os.remove(path)
    for name, t in THEMES.items():
        with open(os.path.join(ROOT, f"hero-v2-{name}.svg"), "w") as f:
            f.write(hero(t))
        for key, idx, title, d1, d2, label, kind in PROJECTS:
            with open(os.path.join(ROOT, f"card-{key}-{name}.svg"), "w") as f:
                f.write(card(t, idx, title, d1, d2, label, kind))
    print("wrote", len(os.listdir(ROOT)), "assets")


if __name__ == "__main__":
    main()
