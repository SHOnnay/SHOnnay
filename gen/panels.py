#!/usr/bin/env python3
"""Live + static comic panels: stats, field notes, commit heatmap, to-be-continued, section headers."""
import datetime
from common import (INK, CREAM, YEL, CYAN, SLATE, ORANGE, RED, ARIAL, FXC, load, esc, nice_date,
                    svg, panel, rays, burst, write)

D = load()
UPD = nice_date(D["updated"])


def stats():
    W, H = 880, 207
    tiles = [("CONTRIBUTIONS", f'{D["total"]:,}', "LAST 12 MONTHS", CYAN),
             ("LONGEST STREAK", f'{D["longest"]} DAYS', "PAST 12 MONTHS", ORANGE),
             ("ACTIVE DAYS", str(D["active_days"]), "OUT OF 365", SLATE),
             ("PUBLIC REPOS", str(D["repos"]), "AND GROWING", YEL)]
    tw = (W - 36 - 18) / 4
    body = panel(W, H, "POWER STATS", "LIVE · REFRESHED DAILY")
    for i, (label, num, cap, c) in enumerate(tiles):
        x = 18 + i * (tw + 6)
        body += (f'<rect x="{x:.1f}" y="55" width="{tw:.1f}" height="112" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{x:.1f}" y="55" width="{tw:.1f}" height="112" fill="url(#dots)"/>'
                 f'<text x="{x+12:.1f}" y="76" {ARIAL} font-size="12" font-weight="800" fill="{INK}">{label}</text>'
                 f'<text x="{x+12:.1f}" y="133" {FXC} font-size="52" fill="{INK}">{num}</text>'
                 f'<rect x="{x+8:.1f}" y="142" width="{tw-16:.1f}" height="18" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{x+tw/2:.1f}" y="155" {ARIAL} font-size="9.5" font-weight="800" fill="{INK}" text-anchor="middle">{cap}</text>')
    body += (f'<text x="20" y="190" {ARIAL} font-size="11" font-weight="800" fill="{INK}">SOURCE: GITHUB API · REDRAWN BY GITHUB ACTIONS</text>'
             f'<text x="{W-20}" y="190" {ARIAL} font-size="11" font-weight="800" fill="{INK}" text-anchor="end">UPDATED {UPD}</text>')
    label = (f'Power stats: {D["total"]:,} contributions in the last 12 months, longest streak {D["longest"]} days, '
             f'{D["active_days"]} active days, {D["repos"]} public repositories. Updated {UPD}.')
    write("stats.svg", svg(W, H, label, body))


def notes():
    W, H = 880, 173
    body = panel(W, H, "FIELD NOTES", "CURRENT FOCUS / 01")
    boxes = [(18, ORANGE, "ON THE WORKBENCH", "BUILDING ERP.", "Business systems / scalable modules", True),
             (446, CYAN, "DOWN THE RABBIT HOLE", "AGENTS + SYSTEMS.", "LLMs / backend optimization", False)]
    for x, c, kicker, head, sub, bolt in boxes:
        body += (f'<rect x="{x}" y="55" width="416" height="100" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{x}" y="55" width="416" height="100" fill="url(#dots)"/>'
                 f'<text x="{x+12}" y="75" {ARIAL} font-size="11" font-weight="800" fill="{INK}">{kicker}</text>'
                 f'<text x="{x+12}" y="114" {FXC} font-size="36" fill="{INK}">{head}</text>'
                 f'<text x="{x+12}" y="140" {ARIAL} font-size="12.5" font-weight="800" fill="{INK}">{sub}</text>')
    # bolt burst on the left box, robot-arm gear on the right one
    body += (f'<g class="pulse"><polygon points="{burst(380, 105, 38, 24)}" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M386 84 368 108h12l-6 20 20-28h-12l6-16z" fill="{INK}"/></g>'
             f'<g class="spin"><polygon points="{burst(808, 105, 34, 26, 16)}" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
             f'<circle cx="808" cy="105" r="11" fill="{SLATE}" stroke="{INK}" stroke-width="3"/></g>')
    css = (".pulse{transform-origin:380px 105px;animation:p 1.8s ease-in-out infinite}"
           ".spin{transform-origin:808px 105px;animation:s 12s linear infinite}"
           "@keyframes p{50%{transform:scale(1.08) rotate(4deg)}}@keyframes s{to{transform:rotate(360deg)}}")
    write("notes.svg", svg(W, H, "Field notes. On the workbench: building ERP, business systems and scalable modules. "
                                 "Down the rabbit hole: agents and systems, LLMs and backend optimization.", body, css))


def activity():
    W, H = 880, 262
    weeks = D["calendar"]["weeks"][-53:]
    nz = sorted(x["contributionCount"] for w in weeks for x in w["contributionDays"] if x["contributionCount"] > 0) or [1]
    q = [nz[int(len(nz) * f)] for f in (.25, .5, .75)]

    RAMP = ["#F3E9D2", "#C9E6EC", "#8CCAD8", "#3F98AE", "#1B5F72"]   # one hue: empty -> most

    def color(c):
        if c == 0:
            return RAMP[0]
        return RAMP[1] if c <= q[0] else RAMP[2] if c <= q[1] else RAMP[3] if c <= q[2] else RAMP[4]

    body = panel(W, H, "THE COMMIT CHRONICLES", "ACTIVITY / 01")
    body += (f'<text x="20" y="88" {FXC} font-size="34" fill="{INK}">{D["total"]:,}</text>'
             f'<text x="118" y="84" {ARIAL} font-size="12" font-weight="800" fill="{INK}">CONTRIBUTIONS / LAST YEAR</text>'
             f'<text x="652" y="84" {ARIAL} font-size="10" font-weight="800" fill="{INK}">LESS</text>')
    for i, c in enumerate(RAMP):
        body += f'<rect x="{684+i*17}" y="74" width="13" height="13" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    body += f'<text x="772" y="84" {ARIAL} font-size="10" font-weight="800" fill="{INK}">MORE</text>'
    x0, y0, s = 58, 112, 15
    last_month = None
    for wi, w in enumerate(weeks):
        first = datetime.date.fromisoformat(w["contributionDays"][0]["date"])
        if first.month != last_month and first.day <= 7:
            body += f'<text x="{x0+wi*s}" y="{y0-6}" {ARIAL} font-size="9.5" font-weight="800" fill="{INK}">{first.strftime("%b").upper()}</text>'
            last_month = first.month
        for x in w["contributionDays"]:
            di = datetime.date.fromisoformat(x["date"]).isoweekday() % 7
            body += (f'<rect x="{x0+wi*s}" y="{y0+di*s}" width="12" height="12" fill="{color(x["contributionCount"])}" ' +
                     (f'stroke="{INK}" stroke-opacity=".18" stroke-width="1"/>' if x["contributionCount"] == 0
                      else f'stroke="{INK}" stroke-width="1.2"/>'))
    last = weeks[-1]["contributionDays"][-1]
    di = datetime.date.fromisoformat(last["date"]).isoweekday() % 7
    body += (f'<rect class="blink" x="{x0+(len(weeks)-1)*s-2}" y="{y0+di*s-2}" width="16" height="16" fill="none" stroke="{RED}" stroke-width="3"/>')
    for di, lab in ((1, "MON"), (3, "WED"), (5, "FRI")):
        body += f'<text x="20" y="{y0+di*s+10}" {ARIAL} font-size="9.5" font-weight="800" fill="{INK}">{lab}</text>'
    body += (f'<text x="20" y="{H-20}" {ARIAL} font-size="11" font-weight="800" fill="{INK}">REAL DAILY COUNTS · RED BOX = TODAY</text>'
             f'<text x="{W-20}" y="{H-20}" {ARIAL} font-size="11" font-weight="800" fill="{INK}" text-anchor="end">UPDATED {UPD}</text>')
    css = ".blink{animation:b 1.2s steps(1) infinite}@keyframes b{50%{opacity:0}}"
    write("activity.svg", svg(W, H, f'Contribution calendar: {D["total"]:,} contributions in the last year, '
                                    f'{D["active_days"]} active days. Updated {UPD}.', body, css))


def strip():
    W, H = 880, 92
    cells = [(f'{D["total"]:,}', "CONTRIBUTIONS", "LAST 12 MONTHS", CYAN),
             (f'{D["longest"]}', "BEST STREAK", "DAYS IN A ROW", ORANGE),
             (f'{D["active_days"]}', "ACTIVE DAYS", "OUT OF 365", SLATE),
             (f'{D["repos"]}', "PUBLIC REPOS", f"LIVE · {UPD}", YEL)]
    body = f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="8" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
    cw = (W - 24) / 4
    for i, (num, lab, cap, c) in enumerate(cells):
        x = 12 + i * cw
        body += (f'<rect x="{x+3:.1f}" y="12" width="{cw-6:.1f}" height="{H-24}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="{x+3:.1f}" y="12" width="{cw-6:.1f}" height="{H-24}" fill="url(#dots)"/>'
                 f'<text x="{x+14:.1f}" y="33" {ARIAL} font-size="13" font-weight="800" fill="{INK}">{lab}</text>'
                 f'<text x="{x+14:.1f}" y="72" {FXC} font-size="38" fill="{INK}">{num}</text>'
                 f'<text x="{x+cw-14:.1f}" y="71" {ARIAL} font-size="12" font-weight="700" fill="{INK}" text-anchor="end">{cap}</text>')
    label = (f'{D["total"]:,} contributions in the last 12 months, best streak {D["longest"]} days, '
             f'{D["active_days"]} active days, {D["repos"]} public repositories. Updated {UPD}.')
    write("stats.svg", svg(W, H, label, body))


def continued():
    W, H = 880, 115
    lt = D.get("latest")
    line = (f'LATEST: {lt["repo"]} · “{lt["message"] if len(lt["message"]) <= 50 else lt["message"][:48].rstrip() + "…"}” · {nice_date(lt["date"])}' if lt
            else "Every commit is another chapter.")
    body = (f'<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="8" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
            f'<svg x="7" y="7" width="{W-14}" height="{H-14}" viewBox="0 0 {W-14} {H-14}"><g class="rays">{rays(780, 55, CYAN)}</g>'
            f'<rect width="100%" height="100%" fill="url(#dots)"/></svg>'
            f'<rect x="12" y="12" width="{W-24}" height="{H-24}" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<text x="24" y="68" {FXC} font-size="56" fill="{INK}">TO BE CONTINUED...</text>'
            f'<rect x="22" y="78" width="{min(720, 26 + len(line) * 7.4):.0f}" height="22" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>'
            f'<text x="30" y="94" {ARIAL} font-size="13" font-weight="800" fill="{INK}">{esc(line)}</text>'
            f'<g class="go"><polygon points="{burst(784, 56, 46, 30)}" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
            f'<text x="784" y="68" {FXC} font-size="34" fill="{INK}" text-anchor="middle">GO!</text></g>')
    css = (".rays{transform-origin:773px 48px;animation:r 60s linear infinite}"
           ".go{transform-origin:784px 56px;animation:g 1.4s ease-in-out infinite}"
           "@keyframes r{to{transform:rotate(360deg)}}@keyframes g{50%{transform:scale(1.1) rotate(-6deg)}}")
    write("continued.svg", svg(W, H, "To be continued. " + line, body, css))


def header(slug, title, page):
    W, H = 880, 60
    bw = 40 + len(title) * 17
    body = (f'<g transform="rotate(-1.2 {bw/2} 30)"><rect x="6" y="10" width="{bw}" height="42" fill="{INK}"/>'
            f'<rect x="2" y="6" width="{bw}" height="42" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
            f'<text x="20" y="38" {FXC} font-size="30" fill="{INK}">{title}</text></g>'
            f'<rect x="{W-112}" y="16" width="108" height="26" rx="13" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
            f'<text x="{W-58}" y="34" {ARIAL} font-size="12" font-weight="800" fill="{INK}" text-anchor="middle">{page}</text>')
    write(f"h-{slug}.svg", svg(W, H, title.title(), body))


if __name__ == "__main__":
    strip(); continued()
    header("story", "THE STORY SO FAR", "PAGE 01")
    header("chapters", "CHAPTERS · SELECTED BUILDS", "PAGE 02")
