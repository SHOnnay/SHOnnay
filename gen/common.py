"""Palette, fonts, live data and shared drawing helpers for the Engineering Chronicles README."""
import base64, datetime, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
DATA_FILE = os.path.join(HERE, "data.json")

INK, CREAM, YEL, CYAN, SLATE, ORANGE, RED = "#14100F", "#FFF7E6", "#FFD240", "#A4D7E0", "#ADC1D7", "#FFA45B", "#E8503A"
ARIAL = 'font-family="Arial, Helvetica, sans-serif"'
FXC = "font-family=\"FXC, 'Arial Narrow', Arial, sans-serif\" font-style=\"italic\" font-weight=\"900\""
_FONT = base64.b64encode(open(os.path.join(HERE, "fira-xc-black-italic.woff2"), "rb").read()).decode()
FONT_CSS = f"@font-face{{font-family:'FXC';font-style:italic;font-weight:900;src:url(data:font/woff2;base64,{_FONT}) format('woff2');}}"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def load():
    d = json.load(open(DATA_FILE))
    days = [x for w in d["calendar"]["weeks"] for x in w["contributionDays"]]
    streak = 0
    for i, x in enumerate(reversed(days)):
        if x["contributionCount"] > 0:
            streak += 1
        elif i == 0:
            continue
        else:
            break
    best = run = 0
    for x in days:
        run = run + 1 if x["contributionCount"] > 0 else 0
        best = max(best, run)
    d["longest"] = best
    d["days"] = days
    d["streak"] = streak
    d["active_days"] = sum(1 for x in days if x["contributionCount"] > 0)
    d["total"] = d["calendar"]["totalContributions"]
    return d


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def nice_date(iso):
    return datetime.date.fromisoformat(iso[:10]).strftime("%b %d, %Y").upper()


def svg(w, h, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title><style>{FONT_CSS}{css}{REDUCED}</style>'
            f'<defs><pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".75" fill="{INK}" opacity=".16"/></pattern></defs>'
            f'{body}</svg>')


def panel(w, h, title, tag):
    """Outer card + yellow title bar, matching the original panels."""
    return (f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="8" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="7" y="7" width="{w-14}" height="{h-14}" fill="url(#dots)"/>'
            f'<rect x="12" y="12" width="{w-24}" height="35" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
            f'<text x="26" y="40" {FXC} font-size="28" fill="{INK}">{title}</text>'
            f'<text x="{w-26}" y="35" {ARIAL} font-size="12" font-weight="800" fill="{INK}" text-anchor="end">{tag}</text>')


def rays(cx, cy, color, n=24, r=1800):
    out = []
    step = 360 / n
    for k in range(n):
        a0, a1 = math.radians(k * step), math.radians(k * step + step / 2)
        out.append(f'<path d="M{cx},{cy} L{cx+r*math.cos(a0):.1f},{cy+r*math.sin(a0):.1f} L{cx+r*math.cos(a1):.1f},{cy+r*math.sin(a1):.1f} Z" fill="{color}"/>')
    return "".join(out)


def burst(cx, cy, r1, r2, n=20):
    pts = []
    for i in range(n):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * 2 * i / n
        pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    return " ".join(pts)


def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    open(p, "w").write(content)
    print(p.split("/assets/")[-1].rjust(22), os.path.getsize(p) // 1024, "KB")
