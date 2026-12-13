#!/usr/bin/env python3
"""Chapter cards in the Engineering Chronicles comic style. Writes ../assets/<slug>.svg.

Ray wedges are taken from the original card geometry; titles use an embedded
Fira Sans Extra Condensed Black Italic so every viewer sees the same face.
"""
import base64, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
INK, CREAM, YEL, CYAN, SLATE, ORANGE, RED = "#14100F", "#FFF7E6", "#FFD240", "#A4D7E0", "#ADC1D7", "#FFA45B", "#E8503A"
FONT = base64.b64encode(open(os.path.join(HERE, "fira-xc-black-italic.woff2"), "rb").read()).decode()
A = 'font-family="Arial, sans-serif"'


def rays(color):
    out = []
    for k in range(24):
        a0, a1 = math.radians(k * 15), math.radians(k * 15 + 7.5)
        out.append(f'<path d="M350,76 L{350+1800*math.cos(a0):.1f},{76+1800*math.sin(a0):.1f} '
                   f'L{350+1800*math.cos(a1):.1f},{76+1800*math.sin(a1):.1f} Z" fill="{color}"/>')
    return "".join(out)


BURST = ("421.0,113.0 396.6,125.9 408.8,150.6 381.5,146.7 376.8,173.9 357.0,154.6 337.2,173.9 332.5,146.7 "
         "305.2,150.6 317.4,125.9 293.0,113.0 317.4,100.1 305.2,75.4 332.5,79.3 337.2,52.1 357.0,71.4 376.8,52.1 "
         "381.5,79.3 408.8,75.4 396.6,100.1")

ICONS = {
    # padlock (from the original K3NCRYPT card)
    "lock": f'''<g transform="translate(310 73) rotate(8 42 40)"><path d="M21 32V19a23 23 0 0 1 46 0v13" fill="none" stroke="{INK}" stroke-width="13"/>
      <path d="M21 32V19a23 23 0 0 1 46 0v13" fill="none" stroke="{CREAM}" stroke-width="6"/>
      <rect x="3" y="30" width="82" height="57" rx="9" fill="{CYAN}" stroke="{INK}" stroke-width="4"/>
      <circle cx="44" cy="52" r="8" fill="{INK}"/><path d="M44 53v16" stroke="{INK}" stroke-width="6"/></g>''',
    # router fork (from the original VoxRouter card)
    "router": f'''<g transform="translate(310 73)" stroke="{INK}" stroke-width="4" stroke-linejoin="round">
      <path d="M0 42H31L70 8H99M31 42L70 76H99" fill="none" stroke-width="7"/>
      <rect x="0" y="27" width="30" height="30" fill="{YEL}" stroke="{INK}" stroke-width="3"/>
      <rect x="70" y="-4" width="30" height="24" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>
      <rect x="70" y="64" width="30" height="24" fill="{RED}" stroke="{INK}" stroke-width="3"/>
      <circle cx="31" cy="42" r="8" fill="{CREAM}"/></g>''',
    # parcel with a lightning bolt + speed lines
    "parcel": f'''<g transform="translate(316 70) rotate(-7 44 42)">
      <path d="M-22 34h16M-28 50h22M-20 66h14" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <rect x="4" y="20" width="84" height="66" rx="3" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <rect x="4" y="20" width="84" height="16" fill="{YEL}" stroke="{INK}" stroke-width="3"/>
      <rect x="38" y="20" width="16" height="16" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>
      <path d="M50 42 34 66h14l-6 18 20-28H48l6-14z" fill="{RED}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>''',
    # magnifier over code lines
    "lens": f'''<g transform="translate(312 70) rotate(-6 46 44)">
      <rect x="0" y="6" width="78" height="80" rx="4" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
      <path d="M12 24h40M12 38h28M20 52h34M12 66h22" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
      <path d="M78 74l22 22" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>
      <circle cx="62" cy="56" r="24" fill="{CYAN}" fill-opacity=".9" stroke="{INK}" stroke-width="5"/>
      <path d="M52 56l7 7 12-14" fill="none" stroke="{INK}" stroke-width="4"/></g>''',
}

CARDS = [
    dict(slug="k3ncrypt", no=1, title="K3NCRYPT", sub="Web + Android, end-to-end encrypted", proof="Contacts verified by a 30-digit number", stack="TypeScript / WebRTC / Android", ray=YEL, icon="lock"),
    dict(slug="voxrouter", no=2, title="VOXROUTER", sub="Local model first, cloud when unsure", proof="Graded by a 50-task benchmark", stack="Python / FastAPI / ROCm", ray=CYAN, icon="router"),
    dict(slug="zapshift", no=3, title="ZAPSHIFT", sub="Live: customer, rider + admin apps", proof="Stripe checkout, parcel tracking", stack="React / Express / MongoDB / Stripe", ray=ORANGE, icon="parcel"),
    dict(slug="repair-agent", no=4, title="REPAIR AGENT", sub="Read-only AI bug investigator", proof="Every claim cites a file + line", stack="Python / Ollama / local-first", ray=SLATE, icon="lens"),
]


def card(c):
    label = f'{c["title"]} — {c["sub"]}. {c["proof"]} — {c["stack"]}'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="192" viewBox="0 0 430 192" role="img" aria-label="{label}"><title>{label}</title>
<style>@font-face{{font-family:'FXC';font-style:italic;font-weight:900;src:url(data:font/woff2;base64,{FONT}) format('woff2');}}</style>
<defs><pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".75" fill="{INK}" opacity=".16"/></pattern></defs>
<rect x="2" y="2" width="426" height="188" rx="8" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>
<svg x="6" y="6" width="418" height="180" viewBox="0 0 418 180">{rays(c["ray"])}<rect width="100%" height="100%" fill="url(#dots)"/></svg>
<rect x="8" y="8" width="414" height="176" fill="none" stroke="{INK}" stroke-width="3"/>
<rect x="8" y="8" width="134" height="27" fill="{YEL}" stroke="{INK}" stroke-width="3"/>
<text x="19" y="27" {A} font-size="13" font-weight="900" fill="{INK}">CHAPTER {c["no"]:02d}</text>
<text x="20" y="84" font-family="FXC, 'Arial Narrow', sans-serif" font-style="italic" font-weight="900" font-size="47" fill="{INK}">{c["title"]}</text>
<text x="22" y="108" {A} font-size="13.5" font-weight="800" fill="{INK}">{c["sub"]}</text>
<text x="22" y="127" {A} font-size="13.5" font-weight="700" fill="{INK}">{c["proof"]}</text>
<rect x="20" y="145" width="276" height="26" rx="4" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>
<text x="29" y="163" {A} font-size="12" font-weight="800" fill="{INK}">{c["stack"]}</text>
<polygon points="{BURST}" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>
{ICONS[c["icon"]]}
<text x="405" y="30" {A} font-size="18" font-weight="900" fill="{INK}" text-anchor="end">↗</text></svg>'''


if __name__ == "__main__":
    for c in CARDS:
        p = os.path.join(OUT, c["slug"] + ".svg")
        open(p, "w").write(card(c))
        print(p, os.path.getsize(p) // 1024, "KB")
