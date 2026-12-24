#!/usr/bin/env python3
"""Profile README v9: the profile as a pull request.

Visual language of the live portfolio (near-black, Syne + IBM Plex Mono, acid #c8ff00, diff motifs),
framed as GitHub's own PR page: header + about.md diff, commits, files changed (one per build,
each with a real before/after line), upstream reviews, checks (stack), merge box (contact).

Writes ../assets/*.svg. Live values come from data.json (fetch_data.py), refreshed daily.
"""
import base64, datetime, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
BLACK, SURF, LINE, LINE2 = "#0a0a0a", "#111111", "#232323", "#333333"
TEXT, SUB, MUTED, DIM, WHITE = "#e0e0e0", "#a0a0a0", "#6e6e6e", "#454545", "#f4f4f4"
ACID, RED, VIOLET = "#c8ff00", "#ff6b5e", "#a78bfa"
ADD_BG, DEL_BG = "#c8ff0014", "#ff6b5e14"
W, X0, X1 = 880, 32, 848


def b64(name):
    return base64.b64encode(open(os.path.join(HERE, name), "rb").read()).decode()


FACE = {"syne": f"@font-face{{font-family:Syne;font-weight:800;src:url(data:font/woff2;base64,{b64('syne800.woff2')}) format('woff2')}}",
        "plex400": f"@font-face{{font-family:Plex;font-weight:400;src:url(data:font/woff2;base64,{b64('plex400.woff2')}) format('woff2')}}",
        "plex500": f"@font-face{{font-family:Plex;font-weight:500;src:url(data:font/woff2;base64,{b64('plex500.woff2')}) format('woff2')}}"}


def fonts_for(body):
    """Embed only the faces a panel uses: each one adds ~8-12 KB of base64."""
    out = FACE["plex400"]
    if "font-family=\"Syne" in body:
        out += FACE["syne"]
    if 'font-weight="500"' in body:
        out += FACE["plex500"]
    return out
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
SYNE = 'font-family="Syne, \'Arial Black\', sans-serif" font-weight="800"'
MONO = 'font-family="Plex, \'IBM Plex Mono\', Menlo, monospace"'
CW = 7.22  # Plex Mono advance at 12px, per char

D = json.load(open(os.path.join(HERE, "data.json")))
TOTAL = D["calendar"]["totalContributions"]
UPD = datetime.date.fromisoformat(D["updated"]).strftime("%b %d, %Y")
LT = D.get("latest")
OSS = D.get("oss", [])


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def svg(h, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title><style>{fonts_for(body)}{css}{REDUCED}</style>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="6" fill="{BLACK}" stroke="{LINE}"/>{body}</svg>')


def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name), "w").write(content)
    print(f"{name:>20} {len(content)//1024} KB")


def t(x, y, s, size=12, fill=SUB, font=MONO, extra=""):
    return f'<text x="{x}" y="{y}" {font} font-size="{size}" fill="{fill}" {extra}>{esc(s)}</text>'


def hr(y):
    return f'<path d="M1 {y}.5H{W-1}" stroke="{LINE}"/>'


def pill(x, y, label, fg=BLACK, bg=ACID, size=10.5, w=None):
    w = w or len(label) * size * 0.62 + 22
    return (f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="11" fill="{bg}"/>'
            + t(x + w / 2, y + 15, label, size, fg, MONO, 'font-weight="500" text-anchor="middle" letter-spacing=".4"')), w


def branch(x, y, name):
    w = len(name) * 7.0 + 14
    return (f'<rect x="{x}" y="{y-14}" width="{w}" height="20" rx="4" fill="{SURF}" stroke="{LINE2}"/>'
            + t(x + 7, y, name, 11.5, ACID if name == "main" else TEXT)), w


def section(title, right=""):
    """Thin title bar shared by every panel below the header."""
    return (hr(40) + t(X0, 25, title, 11.5, TEXT, MONO, 'font-weight="500"')
            + (t(X1, 25, right, 10, MUTED, MONO, 'letter-spacing="1.2" text-anchor="end"') if right else ""))


def diffline(y, sign, text, n, cls="", h=24):
    """One diff row: gutter number, sign, text on a tinted band."""
    c, bg = {"+": (ACID, ADD_BG), "-": (RED, DEL_BG), " ": (SUB, "none")}[sign]
    fill = TEXT if sign == "+" else (SUB if sign == " " else "#cfa5a0")
    return (f'<g class="{cls}"><rect x="1" y="{y-16}" width="{W-2}" height="{h}" fill="{bg}"/>'
            + t(X0, y, str(n), 11, DIM, MONO, 'text-anchor="end"' if False else "")
            + t(X0 + 34, y, sign, 13, c, MONO)
            + t(X0 + 54, y, text, 12.5, fill) + "</g>")


# ---------- header: the PR page itself ----------
ABOUT = [("-", "requirements: vague, changing, half of them buried in a chat"),
         ("+", "systems that ship: tested, deployed, used by real people"),
         ("-", "\"the AI said it works\""),
         ("+", "AI on purpose. I read every diff and I make the calls."),
         ("+", "AI engineer + full-stack developer · Dhaka, Bangladesh"),
         ("+", "Software Developer @ Seagull Technology · AI trainee @ Nacazo")]


def header():
    H = 466
    b = (t(X0, 25, "SHOnnay / SHOnnay", 11, MUTED) + t(X0 + 136, 25, "· pull request #1", 11, DIM)
         + t(X1, 25, "DHAKA · UTC+6", 10, MUTED, MONO, 'letter-spacing="1.4" text-anchor="end"') + hr(40))
    b += t(X0 - 1, 98, "Sakibul Huda Onnay", 44, WHITE, SYNE, 'letter-spacing="-1"')
    p, pw = pill(X0, 120, "● Open")
    b += p
    x = X0 + pw + 12
    b += t(x, 136, "onnay wants to merge", 12, SUB)
    x += 20 * CW + 8
    br, bw = branch(x, 136, "main")
    b += br
    x += bw + 8
    b += t(x, 136, "from", 12, SUB)
    x += 4 * CW + 8
    br, bw = branch(x, 136, "messy-requirements")
    b += br
    tabs = [("Conversation", ""), ("Commits", str(len(COMMITS))), ("Checks", "5"), ("Files changed", "4")]
    x, ty = X0, 186
    b += f'<path d="M1 {ty+14}.5H{W-1}" stroke="{LINE}"/>'
    for name, n in tabs:
        on = name == "Files changed"
        b += t(x, ty, name, 12, WHITE if on else MUTED, MONO, 'font-weight="500"' if on else "")
        x2 = x + len(name) * CW + 8
        if n:
            b += (f'<rect x="{x2}" y="{ty-12}" width="{len(n)*7+12}" height="16" rx="8" fill="{SURF}" stroke="{LINE2}"/>'
                  + t(x2 + 6, ty, n, 10, SUB))
            x2 += len(n) * 7 + 12
        if on:
            b += f'<rect x="{x-4}" y="{ty+12}" width="{x2-x+8}" height="3" fill="{ACID}"/>'
        x = x2 + 28
    b += t(X1, ty, f"+{sum(1 for s, _ in ABOUT if s == '+')}  −{sum(1 for s, _ in ABOUT if s == '-')}", 11, MUTED, MONO, 'text-anchor="end"')
    fy = 226
    b += (f'<rect x="{X0-12}" y="{fy}" width="{W-2*X0+24}" height="{34 + len(ABOUT)*26 + 10}" rx="5" fill="none" stroke="{LINE2}"/>'
          f'<path d="M{X0-12} {fy+30}.5H{X1+12}" stroke="{LINE2}"/>'
          + t(X0, fy + 20, "▾  about.md", 11.5, TEXT, MONO, 'font-weight="500"'))
    b += "".join(f'<rect x="{X1-58+i*12}" y="{fy+11}" width="9" height="9" rx="1.5" fill="{c}"/>'
                 for i, c in enumerate([ACID, ACID, ACID, ACID, RED]))
    y = fy + 56
    for i, (s, line) in enumerate(ABOUT):
        b += diffline(y, s, line, i + 1, f"ln l{i}", 26)
        if s == "-":
            b += f'<rect class="st s{i}" x="{X0+54}" y="{y-5}" width="{len(line)*7.55}" height="1.4" fill="{RED}"/>'
        y += 26
    b += hr(H - 40)
    if LT:
        when = datetime.date.fromisoformat(LT["date"][:10]).strftime("%b %d")
        msg = LT["message"] if len(LT["message"]) <= 66 else LT["message"][:64].rstrip() + "…"
        b += (f'<circle class="pu" cx="{X0+4}" cy="{H-20}" r="3.5" fill="{ACID}"/>'
              + t(X0 + 16, H - 16, "HEAD", 10.5, ACID, MONO, 'letter-spacing="1"')
              + t(X0 + 56, H - 16, f'{LT["repo"]} · {msg}', 10.5, SUB)
              + t(X1, H - 16, when, 10.5, MUTED, MONO, 'text-anchor="end"'))
    css = (".ln{animation:in .3s ease-out backwards}"
           + "".join(f".l{i}{{animation-delay:{0.05 + i*0.07:.2f}s}}" for i in range(len(ABOUT)))
           + "@keyframes in{from{opacity:0;transform:translateX(-10px)}}"
           ".st{transform-box:fill-box;transform-origin:left;animation:st .35s ease-in backwards}"
           + "".join(f".s{i}{{animation-delay:{0.55 + i*0.08:.2f}s}}" for i in range(len(ABOUT)))
           + "@keyframes st{from{transform:scaleX(0)}}"
           ".pu{animation:pu 1.6s ease-in-out infinite}@keyframes pu{50%{opacity:.25}}")
    label = ("Pull request #1, Sakibul Huda Onnay: onnay wants to merge into main from messy-requirements. "
             + " ".join(("Removed: " if s == "-" else "Added: ") + l + "." for s, l in ABOUT))
    write("header.svg", svg(H, label, b, css))


# ---------- commits: the changelog ----------
COMMITS = [("Dec 2026", "Ship K3NCRYPT private beta: E2EE web + Android", "k3ncrypt"),
           ("Dec 2026", "Graduate BSc CSE, AIUB", "edu"),
           ("Nov 2026", "Join Seagull Technology as a founding developer", "work"),
           ("Nov 2026", "Join Nacazo AI Software Builder bootcamp (5 seats)", "work"),
           ("Nov 2026", "Reach 20 merged PRs in AnyPS5", "oss"),
           ("2026", "Build VoxRouter + SDK at the AMD Developer Hackathon", "voxrouter"),
           ("Apr 2026", "Ship production Django ERP at Team Solutions BD", "work")]



def commits():
    H = 54 + len(COMMITS) * 36 + 14
    b = section(f"Commits on main", f"{len(COMMITS)} COMMITS · NEWEST FIRST")
    for i, (when, msg, tag) in enumerate(COMMITS):
        y = 70 + i * 36
        b += (f'<path d="M{X0+6}.5 {y-14}V{y+22}" stroke="{LINE2}"/>' if i < len(COMMITS) - 1 else "")
        b += (f'<circle cx="{X0+6.5}" cy="{y-4}" r="4.5" fill="{ACID if i == 0 else BLACK}" stroke="{ACID if i == 0 else MUTED}" stroke-width="1.5"/>'
              + t(X0 + 26, y, msg, 12.5, WHITE if i == 0 else TEXT)
              + t(X1 - 96, y, tag, 10, MUTED, MONO, 'text-anchor="end"')
              + t(X1, y, when, 10.5, SUB, MONO, 'text-anchor="end"'))
    write("commits.svg", svg(H, "Commits: " + ". ".join(f"{w}: {m}" for w, m, _ in COMMITS) + ".", b))


# ---------- files changed: one file per build, each with a real before/after ----------
BUILDS = [
    dict(slug="k3ncrypt", path="k3ncrypt/", status="BETA", stack="TypeScript · WebRTC · Android",
         desc="Messages, calls + files for family. The server can't read any of it.",
         lines=[("-", "one 60 s timer for ringing + setup: answered calls died on \"Connecting…\""),
                ("+", "own 30 s window from answer · 6 MB download 45 s → 5.1 s")]),
    dict(slug="voxrouter", path="voxrouter/", status="LIVE", stack="Python · FastAPI · Ollama · ROCm",
         desc="An LLM router: local model first, cloud only when it is unsure.",
         lines=[("-", "every prompt paid for in the cloud"),
                ("+", "local answers first · graded by a 50-task benchmark · pip install voxroutersho")]),
    dict(slug="zapshift", path="zapshift/", status="LIVE", stack="React · Express · MongoDB · Stripe",
         desc="Parcel delivery platform with customer, rider and admin apps.",
         lines=[("+", "new file: Stripe checkout, live parcel tracking, three role dashboards")]),
    dict(slug="repair-agent", path="verified-repair-agent/", status="LOCAL", stack="Python · Ollama",
         desc="Read-only AI bug investigator that has to show its evidence.",
         lines=[("-", "\"probably a null check somewhere\""),
                ("+", "every claim cites file:line, or it is not reported")]),
]


def files():
    H = 58
    b = (t(X0, 26, "Files changed", 13, WHITE, MONO, 'font-weight="500"')
         + t(X0, 45, "selected builds · click a file to open the repo", 10.5, MUTED)
         + t(X1, 34, f'{len(BUILDS)} of {D["repos"]} public repos', 10.5, MUTED, MONO, 'text-anchor="end"'))
    write("files.svg", svg(H, "Files changed: selected builds", b))
    for c in BUILDS:
        n = len(c["lines"])
        H = 76 + n * 26 + 16
        sc = ACID if c["status"] != "LOCAL" else MUTED
        adds = sum(1 for s, _ in c["lines"] if s == "+")
        b = (t(X0, 28, "▾", 11, MUTED) + t(X0 + 18, 30, c["path"], 18, WHITE, SYNE, 'letter-spacing="-.3"')
             + t(X1 - 120, 28, c["stack"], 10, MUTED, MONO, 'text-anchor="end"')
             + t(X1 - 28, 28, c["status"], 9.5, sc, MONO, 'letter-spacing="1.6" text-anchor="end"')
             + t(X1, 29, "↗", 14, MUTED, MONO, 'text-anchor="end" class="ar"')
             + t(X0 + 18, 52, c["desc"], 11.5, SUB) + hr(66))
        y = 90
        for i, (s, line) in enumerate(c["lines"]):
            b += diffline(y, s, line, i + 1, "", 26)
            y += 26
        css = ".ar{animation:ar 2.6s ease-in-out infinite}@keyframes ar{50%{fill:#c8ff00}}"
        label = f'{c["path"]} {c["desc"]} {c["stack"]}. Status {c["status"].lower()}. ' + " ".join(
            ("Before: " if s == "-" else "After: ") + l + "." for s, l in c["lines"])
        write(f"f-{c['slug']}.svg", svg(H, label, b, css))


# ---------- reviews: merged work in other people's public repos ----------
def reviews():
    if not OSS:
        return
    o = OSS[0]
    prs = o["latest"][:3]
    H = 150 + len(prs) * 28
    total = sum(x["merged"] for x in OSS)
    stars = f'{o["stars"]/1000:.0f}k' if o["stars"] >= 1000 else str(o["stars"])
    b = section("Reviews · upstream", "MERGED BY OTHER MAINTAINERS")
    b += (t(X0 - 2, 112, str(o["merged"]), 58, ACID, SYNE, 'letter-spacing="-1"')
          + t(X0 + 128, 82, "pull requests merged into", 12, SUB)
          + t(X0 + 128, 108, o["repo"], 20, WHITE, SYNE)
          + t(X1, 82, f"★ {stars}", 13, TEXT, MONO, 'text-anchor="end" font-weight="500"')
          + t(X1, 104, "stars on the repo", 10, MUTED, MONO, 'text-anchor="end"'))
    y = 148
    for p in prs:
        title = p["title"] if len(p["title"]) <= 78 else p["title"][:76].rstrip() + "…"
        b += (f'<g transform="translate({X0} {y-12})" fill="none" stroke="{VIOLET}" stroke-width="1.6">'
              f'<circle cx="3" cy="2" r="2.4"/><circle cx="3" cy="13" r="2.4"/><circle cx="12" cy="7.5" r="2.4"/>'
              f'<path d="M3 4.4v6.2M3 4.4c0 3 3 3.1 6.6 3.1"/></g>'
              + t(X0 + 26, y, title, 12, TEXT) + t(X1, y, f'#{p["n"]}', 11, MUTED, MONO, 'text-anchor="end"'))
        y += 28
    write("reviews.svg", svg(H, f'{o["merged"]} pull requests merged into {o["repo"]} ({stars} stars). Latest: '
                             + "; ".join(p["title"] for p in prs), b))


# ---------- checks: the stack ----------
CHECKS = [("ai", "ollama · rocm · pytorch · gemini · claude code"),
          ("backend", "node · express · django · laravel · fastapi"),
          ("frontend", "react · typescript · vite · tailwind"),
          ("data", "mongodb · mysql · sqlite"),
          ("ops", "docker · linux · git · firebase · stripe · webrtc")]


def checks():
    H = 58 + len(CHECKS) * 30 + 12
    b = section("All checks have passed", f"{len(CHECKS)} SUCCESSFUL · USED IN REAL PROJECTS")
    for i, (k, v) in enumerate(CHECKS):
        y = 70 + i * 30
        b += (f'<circle cx="{X0+6}" cy="{y-4}" r="7" fill="none" stroke="{ACID}" stroke-width="1.5"/>'
              f'<path d="M{X0+2.5} {y-4}l2.4 2.4 4.4-4.6" fill="none" stroke="{ACID}" stroke-width="1.6"/>'
              + t(X0 + 24, y, f"stack / {k}", 12, WHITE, MONO, 'font-weight="500"')
              + t(X0 + 160, y, v, 12, SUB)
              + t(X1, y, "passed", 10.5, MUTED, MONO, 'text-anchor="end"'))
    write("checks.svg", svg(H, "Stack. " + " ".join(f"{k}: {v}." for k, v in CHECKS), b))


# ---------- merge box: contact ----------
def merge():
    H = 176
    b = (f'<circle cx="{X0+14}" cy="40" r="14" fill="{ACID}"/>'
         f'<path d="M{X0+8} 40l4.2 4.2 7.6-8" fill="none" stroke="{BLACK}" stroke-width="2.4"/>'
         + t(X0 + 42, 36, "This branch has no conflicts with the base branch", 13, WHITE, MONO, 'font-weight="500"')
         + t(X0 + 42, 55, "Open to remote work and collaboration. Say hi.", 11.5, SUB))
    p, pw = pill(X0 + 42, 76, "Merge pull request  →  onnoy29@gmail.com", BLACK, ACID, 11.5)
    b += f'<g class="bt">{p}</g>'
    b += (t(X0 + 42 + pw + 18, 91, "or", 11.5, MUTED)
          + t(X0 + 42 + pw + 42, 91, "linkedin.com/in/sakibul-huda-onnay", 11.5, TEXT))
    b += hr(H - 44)
    b += (t(X0, H - 18, f'{TOTAL:,} contributions in the last year · {D["repos"]} public repos', 10, MUTED)
          + t(X1, H - 18, f"refreshed daily · {UPD}", 10, DIM, MONO, 'text-anchor="end"'))
    css = ".bt{animation:bt 2.4s ease-in-out infinite}@keyframes bt{50%{opacity:.78}}"
    write("merge.svg", svg(H, f"No conflicts. Open to work. Email onnoy29@gmail.com, LinkedIn sakibul-huda-onnay. "
                              f"{TOTAL:,} contributions in the last year.", b, css))


if __name__ == "__main__":
    header(); commits(); files(); reviews(); checks(); merge()
