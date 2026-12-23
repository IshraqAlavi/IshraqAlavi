#!/usr/bin/env python3
"""Builds assets/*.svg and README.md from build/data.json (aggregate numbers only)."""
import datetime as dt, json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "build/data.json").read_text())
THEMES = {
    "dark":  dict(bg="#0f0e0c", ink="#e8e2d8", dim="#9a948a", rule="#34312c", tan="#d09a6c", brick="#7d776d"),
    "light": dict(bg="#f6f6f4", ink="#171614", dim="#5f5b54", rule="#d4d2cc", tan="#9a5b2c", brick="#8f8a81"),
}
day = lambda s: dt.date.fromisoformat(s)
nice = lambda s: f"{day(s).day} {day(s):%b %Y}"

jobs = {}
def T(text, size, wght=400, italic=False, track=0.0, mono=False):
    key = f"{text}|{size}|{wght}|{italic}|{track}" + ("|mono" if mono else "")
    jobs[key] = dict(key=key, text=text, size=size, wght=wght, italic=italic, track=track, mono=mono)
    return key

def outline():
    r = subprocess.run(["swift", str(ROOT / "build/outline.swift")], input=json.dumps(list(jobs.values())),
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)

# ---------------------------------------------------------------- layouts
# Each layout is a list of draw ops, so text can be outlined in one swift run.
def hero(m):
    W, pad = (600, 30) if m else (1200, 64)
    weeks = D["weeks"]
    col = (W - 2 * pad) / len(weeks)
    bw, bh, gap = (col - 1.3, 4.2, 1.2) if m else (col - 2.4, 6.0, 2.0)
    deepest = max(w["commits"] for w in weeks) * (bh + gap)
    ops = []
    if m:
        ops += [("name", pad, 108, T("Ishraq", 104, 420, False, -2.0), "ink", 0),
                ("name", pad, 204, T("Alavi", 104, 420, False, -2.0), "ink", 6), ("dot", "Alavi", 204, 104),
                ("t", pad, 262, T("Product builder & professional button-wirer", 26, 400, True), "tan"),
                ("t", pad, 310, T("I make the part you touch, then build", 27), "dim"),
                ("t", pad, 345, T("everything it is quietly hiding.", 27), "dim")]
        line = 386
    else:
        ops += [("name", pad, 188, T("Ishraq Alavi", 172, 420, False, -4.0), "ink", 0), ("dot", "Ishraq Alavi", 188, 172),
                ("t", pad + 4, 254, T("Product builder, and a professional wirer of buttons", 34, 400, True), "tan"),
                ("t", pad + 4, 302, T("I make the part you touch, then build everything it is quietly hiding.", 31), "dim")]
        line = 350
    ops.append(("line", pad, line, W - pad))
    top = line + (8 if m else 10)
    for i, w in enumerate(weeks):
        ops.append(("col", i, pad + i * col, top, bw, bh, gap, w["commits"], w["public"]))
    y = top + deepest + (30 if m else 32)
    ls = 20 if m else 21
    first, last = day(D["from"]), day(D["to"])
    jan = next(i for i, w in enumerate(weeks) if day(w["week"]).year == last.year)
    ops += [("t", pad, y, T(f"{first:%B %Y}", ls), "dim"),
            ("t", pad + jan * col, y, T(str(last.year), ls), "dim"),
            ("r", W - pad, y, T(f"{last:%B %Y}", ls), "dim")]
    y += 46 if m else 48
    if m:
        ops += [("t", pad, y, T("Every brick is a commit. Weeks pile up.", 22, 400, True), "ink"),
                ("sq", pad, y + 22, "tan"), ("t", pad + 20, y + 34, T("in the open", 20), "dim"),
                ("sq", pad + 180, y + 22, "brick"), ("t", pad + 200, y + 34, T("closed doors", 20), "dim")]
        H = y + 66
    else:
        ops += [("t", pad, y, T("Under the floorboards: every brick is a commit, week by week.", 25, 400, True), "ink"),
                ("sq", W - pad - 362, y - 13, "tan"), ("t", W - pad - 342, y, T("in the open", 21), "dim"),
                ("sq", W - pad - 208, y - 13, "brick"), ("t", W - pad - 188, y, T("behind closed doors", 21), "dim")]
        H = y + 40
    return W, int(H), ops

def ledger(m):
    W, pad = (600, 30) if m else (1200, 64)
    figs = [(f"{D['commits']:,}", "times I hit commit"), (str(D["prsMerged"]), "pull requests landed"),
            (str(D["activeDays"]), "days I showed up"), (str(D["repos"]), "repos I have poked at")]
    ops = []
    for i, (n, label) in enumerate(figs):
        if m:
            x, y = pad + (i % 2) * 280, 102 + (i // 2) * 138
            ops += [("fig", x, y, T(n, 90, 340, False, -1.5), "ink", i), ("t", x, y + 34, T(label, 23), "dim")]
        else:
            x, y = pad + i * 276, 138
            ops += [("fig", x, y, T(n, 112, 340, False, -2.0), "ink", i), ("t", x + 3, y + 40, T(label, 24), "dim")]
    y = 342 if m else 248
    ops.append(("line", pad, y, W - pad))
    y += 46
    ops.append(("t", pad, y, T("What I speak, judging by where the commits went" if not m else "What I speak, by commit", 24 if m else 25, 400, True), "ink"))
    y += 22
    total = sum(n for _, n in D["languages"])
    langs = D["languages"][:3]
    langs.append(["Other", total - sum(n for _, n in langs)])
    x, width = pad, W - 2 * pad
    bar_at = (x, y, width)
    shades = ["tan", "ink", "brick", "rule"]
    for (name, n), c in zip(langs, shades):
        seg = width * n / total
        ops.append(("bar", x, y, max(seg - 3, 2), 18, c)); x += seg
    ops.append(("shine", *bar_at))
    y += 58
    lx = pad
    for i, ((name, n), c) in enumerate(zip(langs, shades)):
        x, yy = (pad + (i % 2) * 280, y + (i // 2) * 36) if m else (pad + i * 232, y)
        ops += [("sq", x, yy - 14, c), ("t", x + 22, yy, T(f"{name} {round(100 * n / total)}%", 22), "dim")]
    y += (36 if m else 0) + 46
    note = f"Counted {nice(D['from'])} to {nice(D['to'])}, default branches, open doors and closed."
    if m:
        ops += [("t", pad, y, T(f"{nice(D['from'])} to {nice(D['to'])}.", 19), "dim"),
                ("t", pad, y + 27, T("Default branches, all doors.", 19), "dim")]
        y += 27
    else:
        ops.append(("t", pad, y, T(note, 20), "dim"))
    return W, int(y + 34), ops

# ---------------------------------------------------------------- render
CSS = ("@media (prefers-reduced-motion:no-preference){"
       ".l{animation:rise .8s cubic-bezier(.16,1,.3,1) backwards}"
       "@keyframes rise{from{opacity:0;transform:translateY(34px)}}"
       ".dot{animation:fall .9s 1s cubic-bezier(.3,1.6,.5,1) backwards,breathe 4s 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
       "@keyframes fall{from{opacity:0;transform:translateY(-90px)}}"
       "@keyframes breathe{50%{transform:scale(1.22)}}"
       ".w{animation:drop .9s cubic-bezier(.16,1,.3,1) backwards}"
       "@keyframes drop{from{opacity:0;transform:translateY(-26px)}}"
       ".v{animation:wave 8s ease-in-out infinite}"
       "@keyframes wave{0%,12%,100%{transform:none}6%{transform:translateY(9px)}}"
       ".gr{animation:grow 1.2s .5s cubic-bezier(.16,1,.3,1) backwards;transform-box:fill-box;transform-origin:left}"
       "@keyframes grow{from{transform:scaleX(0)}}"
       ".sh{animation:shine 5s 2s ease-in-out infinite}"
       "@keyframes shine{0%{opacity:.45;transform:none}35%,100%{opacity:.45;transform:translateX(var(--d))}}}")


def signal(m, theme):
    """A click travels from the interface down to the data and back again, on a 7s loop."""
    c = THEMES[theme]
    W, H = (600, 848) if m else (1200, 330)
    pad = 30 if m else 64
    bw, bh = (300, 130) if m else (206, 150)
    if m:
        pos = [(150, 118 + i * 190) for i in range(4)]
    else:
        pos = [(pad + i * (bw + (W - 2 * pad - 4 * bw) / 3), 140) for i in range(4)]
    mid = [(x + bw / 2, y + bh / 2) for x, y in pos]
    dx, dy = mid[3][0] - mid[0][0], mid[3][1] - mid[0][1]
    out, back = (18, 28, 38, 48), (56, 66, 76, 84)

    def text(key, x, y, col, center=False):
        if center:
            x -= G[key]["w"] / 2
        return f'<path transform="translate({x:.1f} {y:.1f})" fill="{c[col]}" d="{G[key]["d"]}"/>'

    css = ["@media (prefers-reduced-motion:no-preference){",
           ".p{animation:travel 7s linear infinite}",
           f"@keyframes travel{{0%,{out[0]-1}%{{transform:none;opacity:0}}{out[0]}%{{transform:none;opacity:1}}"
           f"{out[3]}%,{back[0]}%{{transform:translate({dx:.0f}px,{dy:.0f}px);opacity:1}}{back[3]}%{{transform:none;opacity:1}}{back[3]+2}%,100%{{transform:none;opacity:0}}}}",
           ".cur{animation:cursor 7s cubic-bezier(.5,0,.2,1) infinite}",
           "@keyframes cursor{0%{transform:translate(46px,34px)}13%,90%{transform:none}100%{transform:translate(46px,34px)}}",
           ".btn{animation:press 7s linear infinite}@keyframes press{0%,13%,19%,100%{opacity:1}15%{opacity:.35}}",
           ".ok{animation:done 7s linear infinite}@keyframes done{0%,84%{opacity:0}87%,98%{opacity:1}100%{opacity:0}}",
           ".tx{animation:send 7s linear infinite}@keyframes send{0%,84%{opacity:1}87%,98%{opacity:0}100%{opacity:1}}"]
    for i in range(4):
        hits = sorted({out[i], back[3 - i]})
        frames = "0%,100%{opacity:0}" + "".join(f"{h-4}%{{opacity:0}}{h}%{{opacity:1}}{h+7}%{{opacity:0}}" for h in hits)
        css.append(f".n{i}{{animation:n{i} 7s linear infinite}}@keyframes n{i}{{{frames}}}")
    css.append("}")

    title = "One tap travels from what you see, through the thinking and the messenger, to the memory, and back."
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">',
         f"<title>{title}</title><style>{''.join(css)}</style>",
         f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/>',
         text(SIG["head"], pad, 72 if m else 76, "ink")]
    o.append(f'<path d="M{mid[0][0]} {mid[0][1]}L{mid[3][0]} {mid[3][1]}" stroke="{c["rule"]}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>')
    # drawn before the boxes, so the signal passes behind them and shows in the gaps
    o.append(f'<circle class="p" opacity="0" cx="{mid[0][0]}" cy="{mid[0][1]}" r="11" fill="{c["tan"]}"/>')
    for i, (x, y) in enumerate(pos):
        cx = x + bw / 2
        o.append(f'<rect x="{x:.0f}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="{c["bg"]}" stroke="{c["rule"]}" stroke-width="2"/>')
        o.append(f'<rect class="n{i}" opacity="0" x="{x:.0f}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="none" stroke="{c["tan"]}" stroke-width="4"/>')
        o.append(text(SIG["names"][i], cx, y + bh - 20, "dim", True))
        gy, s_ = y + 24, f'fill="none" stroke="{c["ink"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
        if i == 0:
            o.append(f'<rect class="btn" x="{cx-62:.0f}" y="{gy+12}" width="124" height="46" rx="23" fill="{c["tan"]}"/>')
            o.append('<g class="tx">' + text(SIG["send"], cx, gy + 43, "bg", True) + "</g>")
            o.append(f'<path class="ok" opacity="0" d="M{cx-14:.0f} {gy+35}l10 10 19-20" fill="none" stroke="{c["bg"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
        elif i == 1:
            o.append(f'<path {s_} d="M{cx-44:.0f} {gy+34}h28c18 0 14-22 32-22h28M{cx-16:.0f} {gy+34}c18 0 14 22 32 22h28"/>')
        elif i == 2:
            o.append(f'<path {s_} d="M{cx-24:.0f} {gy+10}c-18 0-2 22-20 24 18 2 2 24 20 24M{cx+24:.0f} {gy+10}c18 0 2 22 20 24-18 2-2 24-20 24M{cx-8:.0f} {gy+34}h1M{cx+7:.0f} {gy+34}h1"/>')
        else:
            o.append(f'<path {s_} d="M{cx-32:.0f} {gy+18}a32 9 0 1 0 64 0a32 9 0 1 0-64 0v36a32 9 0 0 0 64 0v-36M{cx-32:.0f} {gy+36}a32 9 0 0 0 64 0"/>')
    x0, y0 = mid[0][0] + 34, pos[0][1] + 58
    o.append(f'<g class="cur"><path transform="translate({x0:.0f} {y0})" d="M0 0v30l8-7 6 13 7-3-6-13h11z" fill="{c["ink"]}" stroke="{c["bg"]}" stroke-width="2"/></g>')
    o.append("</svg>")
    return "\n".join(o)

def render(layout, theme, G, title):
    W, H, ops = layout
    c = THEMES[theme]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">',
         f"<title>{title}</title>", f"<style>{CSS}</style>",
         f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/>']
    for op in ops:
        k = op[0]
        if k in ("name", "fig"):
            _, x, y, key, col, n = op
            o.append(f'<g transform="translate({x:.1f} {y})" fill="{c[col]}">')
            if k == "name":
                for j, d in enumerate(G[key]["g"]):
                    o.append(f'<path class="l" style="animation-delay:{(n + j) * 0.055:.3f}s" d="{d}"/>')
            else:
                o.append(f'<path class="l" style="animation-delay:{n * 0.18:.2f}s" d="{G[key]["d"]}"/>')
            o.append("</g>")
            continue
        if k == "shine":
            _, x, y, w = op
            o.append(f'<clipPath id="b"><rect x="{x}" y="{y}" width="{w}" height="18"/></clipPath><g clip-path="url(#b)">'
                     f'<rect class="sh" x="{x - 90}" y="{y}" width="70" height="18" fill="#fff" opacity="0" style="--d:{w + 110}px"/></g>')
            continue
        if k in ("t", "r"):
            _, x, y, key, col = op
            if k == "r": x -= G[key]["w"]
            o.append(f'<path transform="translate({x:.1f} {y})" fill="{c[col]}" d="{G[key]["d"]}"/>')
        elif k == "dot":
            _, word, y, size = op
            key = next(k2 for k2 in G if k2.startswith(f"{word}|{size}|"))
            r = size * 0.072
            pad = 30 if W == 600 else 64
            o.append(f'<circle class="dot" cx="{pad + G[key]["w"] + r * 2.1:.1f}" cy="{y - r:.1f}" r="{r:.1f}" fill="{c["tan"]}"/>')
        elif k == "line":
            _, x, y, x2 = op
            o.append(f'<path d="M{x} {y}H{x2}" stroke="{c["rule"]}" stroke-width="2"/>')
        elif k == "sq":
            _, x, y, col = op
            o.append(f'<rect x="{x:.1f}" y="{y}" width="12" height="12" rx="1.5" fill="{c[col]}"/>')
        elif k == "bar":
            _, x, y, w, h, col = op
            o.append(f'<rect class="gr" x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="2" fill="{c[col]}"/>')
        elif k == "col":
            _, i, x, top, bw, bh, gap, n, pub = op
            if not n:
                continue
            o.append(f'<g class="w" style="animation-delay:{0.5 + i * 0.012:.3f}s"><g class="v" style="animation-delay:{3 + i * 0.035:.3f}s">')
            for j in range(n):
                o.append(f'<rect x="{x:.2f}" y="{top + j * (bh + gap):.1f}" width="{bw:.2f}" height="{bh}" rx="1" fill="{c["tan"] if j < pub else c["brick"]}"/>')
            o.append("</g></g>")
    o.append("</svg>")
    return "\n".join(o)

ASK_TEXT = "got something worth building?"
ASK = T(ASK_TEXT, 22, 500, mono=True)
LINKS = {"ishraq.bd": ("site", "https://ishraq.bd"),
         "linkedin": ("linkedin", "https://linkedin.com/in/ishraqalavi"),
         "x / @IshraqAlavi": ("x", "https://x.com/IshraqAlavi")}
CHIPS = {label: T(label, 19, 500, mono=True) for label in LINKS}
layouts = {"hero": (hero(False), hero(True)), "ledger": (ledger(False), ledger(True))}
SIG = {"head": T("You tap once. All of this wakes up.", 30, 400, True),
       "names": [T(n, 23) for n in ("What you see", "The thinking", "The messenger", "The memory")], "send": T("Go", 25, 500)}
G = outline()
titles = {
    "signal": "One tap travels from what you see, through the thinking and the messenger, to the memory, and back.",
    "hero": f"Ishraq Alavi, product builder. I make the part you touch, then build what it hides. A chart of {D['commits']} commits by week, {nice(D['from'])} to {nice(D['to'])}.",
    "ledger": f"{D['commits']} commits, {D['prsMerged']} pull requests merged, {D['activeDays']} days with a commit, {D['repos']} repositories.",
}
(ROOT / "assets").mkdir(exist_ok=True)
for name, (wide, narrow) in layouts.items():
    for theme in THEMES:
        (ROOT / f"assets/{name}-{theme}.svg").write_text(render(wide, theme, G, titles[name]))
        (ROOT / f"assets/{name}-{theme}-narrow.svg").write_text(render(narrow, theme, G, titles[name]))

for theme in THEMES:
    (ROOT / f"assets/signal-{theme}.svg").write_text(signal(False, theme))
    (ROOT / f"assets/signal-{theme}-narrow.svg").write_text(signal(True, theme))

def chip(label, theme, primary):
    c = THEMES[theme]
    g = G[CHIPS[label]]
    W, H = int(g["w"] + 44), 52
    fill, ink = (c["tan"], c["bg"]) if primary else (c["bg"], c["ink"])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><title>{label}</title>'
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{fill}" stroke="{c["tan"]}" stroke-width="2"/>'
            f'<path transform="translate(22 33)" fill="{ink}" d="{g["d"]}"/></svg>'), W


def prompt(theme):
    c = THEMES[theme]
    g = G[ASK]
    W, H = int(g["w"] + 100), 60
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{ASK_TEXT}"><title>{ASK_TEXT}</title>'
            "<style>@media (prefers-reduced-motion:no-preference){.c{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}}</style>"
            f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>'
            f'<path d="M22 21l10 9-10 9" fill="none" stroke="{c["tan"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path transform="translate(48 37)" fill="{c["ink"]}" d="{g["d"]}"/>'
            f'<rect class="c" x="{g["w"] + 58:.0f}" y="19" width="12" height="23" fill="{c["tan"]}"/></svg>'), W


WIDTHS = {}
for theme in THEMES:
    svg, WIDTHS["ask"] = prompt(theme)
    (ROOT / f"assets/ask-{theme}.svg").write_text(svg)
    for i, (label, (slug, _)) in enumerate(LINKS.items()):
        svg, WIDTHS[slug] = chip(label, theme, i == 0)
        (ROOT / f"assets/link-{slug}-{theme}.svg").write_text(svg)


def small(name, alt):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<img alt="{alt}" src="assets/{name}-light.svg" width="{WIDTHS[name.removeprefix("link-")]}"></picture>')


def footer():
    links = "\n".join(f'<a href="{url}">{small("link-" + slug, label)}</a>' for label, (slug, url) in LINKS.items())
    return f'<p align="center">{small("ask", ASK_TEXT)}</p>\n<p align="center">\n{links}\n</p>'


def picture(name):
    return f"""<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/{name}-dark-narrow.svg">
  <source media="(max-width: 600px)" srcset="assets/{name}-light-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">
  <img alt="{titles[name]}" src="assets/{name}-light.svg" width="100%">
</picture>"""

(ROOT / "README.md").write_text(f"""<a href="https://ishraq.bd">
{picture("hero")}
</a>

{picture("signal")}

{picture("ledger")}

{footer()}
""")
print("ok")
