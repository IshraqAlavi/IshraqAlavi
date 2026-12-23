"""Dot: the full stop after "Alavi", come to life. A 9 second loop: typing, a bug, a flick, smugness."""

# Words the panel needs, outlined by make.py
TEXTS = {
    "head1": ("Meet the one", 46, 420, True, False),
    "head2": ("doing the wiring.", 46, 420, True, False),
    "likes": ("likes: buttons that work", 20, 400, False, True),
    "nope": ("dislikes: that one bug", 20, 400, False, True),
    "b1": ("wiring…", 22, 500, False, True),
    "b2": ("a bug?!", 22, 500, False, True),
    "b3": ("fixed. obviously.", 22, 500, False, True),
}

FACE = "#171614"  # Dot's features stay dark on the orange body in both themes
SKIN = "#d9a06b"


def _frames(name, stops):
    return f".{name}{{animation:{name} 9s linear infinite}}@keyframes {name}{{{stops}}}"


def _show(name, start, end):
    """Visible only between start% and end% of the loop."""
    before = f"0%,{start - 1}%{{opacity:0}}" if start else ""
    after = f"{end + 1}%,100%{{opacity:0}}" if end < 99 else ""
    return _frames(name, f"{before}{start}%,{end}%{{opacity:1}}{after}")


CSS = "@media (prefers-reduced-motion:no-preference){" + "".join([
    _show("s1", 0, 37), _show("s2", 39, 63), _show("s3", 65, 99),
    _show("open", 0, 66), _show("happy", 68, 99),
    # pupils: down at the screen, then across at the bug, then up as it flies
    _frames("eyes", "0%,37%{transform:none}42%,58%{transform:translate(9px,1px)}63%{transform:translate(8px,-9px)}68%,100%{transform:none}"),
    _frames("brow", "0%,37%{transform:none}41%,58%{transform:translateY(-10px)}63%,100%{transform:none}"),
    _frames("body", "0%,39%{transform:none}42%{transform:translateY(-9px)}46%,68%{transform:none}72%{transform:translateY(-22px)}76%{transform:none}80%{transform:translateY(-12px)}84%,100%{transform:none}"),
    _frames("flick", "0%,56%{transform:none}59%{transform:rotate(30deg)}62%{transform:rotate(-55deg)}68%,100%{transform:none}"),
    _frames("bug", "0%,14%{transform:translate(190px,0);opacity:0}16%{opacity:1}40%,61%{transform:none;opacity:1}"
                   "70%{transform:translate(120px,-210px) rotate(540deg);opacity:1}72%,100%{transform:translate(140px,-240px) rotate(600deg);opacity:0}"),
    _show("spark", 69, 82),
    ".blink{animation:blink 4.5s linear infinite;transform-box:fill-box;transform-origin:center}@keyframes blink{0%,93%,100%{transform:none}96%{transform:scaleY(.08)}}",
    ".tap{animation:tap .28s ease-in-out infinite alternate}.tap2{animation:tap .28s .14s ease-in-out infinite alternate}@keyframes tap{to{transform:translateY(6px)}}",
    ".steam{animation:steam 2.6s ease-in-out infinite}.steam2{animation:steam 2.6s 1.3s ease-in-out infinite}@keyframes steam{0%{opacity:0;transform:translateY(8px)}45%{opacity:1}100%{opacity:0;transform:translateY(-18px)}}",
]) + "}"


def _scene(c, text):
    """Drawn in a 560 x 300 box; the desk top is y=250."""
    def stroke(col=None, width=4):
        return f'fill="none" stroke="{col or c["ink"]}" stroke-width="{width}" stroke-linecap="round"'

    face = f'fill="none" stroke="{FACE}" stroke-width="6" stroke-linecap="round"'
    o = []
    # speech bubble
    o.append(f'<path d="M318 8h214a14 14 0 0 1 14 14v34a14 14 0 0 1-14 14H356l-30 26 6-26h-14a14 14 0 0 1-14-14V22a14 14 0 0 1 14-14z" '
             f'fill="{c["bg"]}" stroke="{c["ink"]}" stroke-width="3" stroke-linejoin="round"/>')
    for cls, key, hidden in (("s1", "b1", True), ("s2", "b2", True), ("s3", "b3", False)):
        hide = ' opacity="0"' if hidden else ''
        o.append(f'<g class="{cls}"{hide}>{text(key, 425, 47, "ink")}</g>')

    o.append('<g class="body">')
    o.append(f'<circle cx="232" cy="156" r="92" fill="{SKIN}"/>')
    # headphones
    o.append(f'<path {stroke(width=9)} d="M142 140C142 36 322 36 322 140"/>')
    for x in (128, 312):
        o.append(f'<rect x="{x}" y="126" width="24" height="52" rx="11" fill="{c["ink"]}"/>')
    o.append(f'<g class="brow"><path {face} d="M182 105q18-10 34 0M250 105q18-10 34 0"/></g>')
    o.append('<g class="open">')
    for x in (200, 264):
        o.append(f'<g class="blink"><ellipse cx="{x}" cy="135" rx="20" ry="23" fill="#fff"/>'
                 f'<g class="eyes"><circle cx="{x}" cy="139" r="10" fill="{FACE}"/><circle cx="{x+4}" cy="135" r="3" fill="#fff"/></g></g>')
    o.append("</g>")
    o.append(f'<path class="happy" opacity="0" {face} d="M184 140q16-24 32 0M248 140q16-24 32 0"/>')
    o.append(f'<path {face} d="M216 170q16 14 32 0"/>')
    o.append("</g>")

    # laptop (its back faces us), with the IA. mark
    o.append(f'<path d="M152 188h160a10 10 0 0 1 10 11l-6 51H148l-6-51a10 10 0 0 1 10-11z" fill="{c["ink"]}"/>')
    o.append(f'<circle cx="232" cy="219" r="9" fill="{c["tan"]}"/>')
    o.append(f'<rect x="128" y="244" width="208" height="10" rx="5" fill="{c["brick"]}"/>')
    # hands on the keys; the right one does the flicking
    o.append(f'<g class="tap"><circle cx="128" cy="236" r="17" fill="{SKIN}" stroke="{c["bg"]}" stroke-width="4"/></g>')
    o.append(f'<g class="flick" style="transform-origin:320px 205px"><g class="tap2"><circle cx="338" cy="236" r="17" fill="{SKIN}" stroke="{c["bg"]}" stroke-width="4"/></g></g>')

    # mug with steam
    o.append(f'<path d="M50 200h50v36a14 14 0 0 1-14 14H64a14 14 0 0 1-14-14z" fill="{c["brick"]}"/>')
    o.append(f'<path {stroke(c["brick"], 7)} d="M50 210c-22 0-22 24 0 24"/>')
    for cls, x in (("steam", 64), ("steam2", 84)):
        o.append(f'<path class="{cls}" {stroke(c["dim"])} d="M{x} 188c-10-10 10-16 0-28"/>')

    # the bug
    o.append('<g class="bug" opacity="0" style="transform-origin:392px 236px">')
    o.append(f'<path {stroke(width=3)} d="M378 236l-10 14M392 238v13M406 236l10 14M378 228l-12-6M406 228l12-6M386 218l-6-12M398 218l6-12"/>')
    o.append(f'<ellipse cx="392" cy="232" rx="18" ry="15" fill="{c["ink"]}"/><path d="M392 219v27" stroke="{c["bg"]}" stroke-width="2"/>')
    o.append(f'<circle cx="386" cy="227" r="3" fill="{c["bg"]}"/><circle cx="398" cy="227" r="3" fill="{c["bg"]}"/></g>')
    # sparkles
    o.append(f'<path class="spark" opacity="0" {stroke(c["tan"], 6)} d="M100 70l18 16M92 112h24M356 130l26-10M346 100l18-20"/>')
    # desk
    o.append(f'<path {stroke()} d="M24 254H536"/>')
    return "".join(o)


def render(narrow, c, G, keys):
    W, H = (600, 560) if narrow else (1200, 380)
    pad = 30 if narrow else 64

    def text(name, x, y, col, center=True):
        g = G[keys[name]]
        if center:
            x -= g["w"] / 2
        return f'<path transform="translate({x:.1f} {y})" fill="{c[col]}" d="{g["d"]}"/>'

    title = "Meet Dot, who does the wiring: typing away, spotting a bug, flicking it off and looking pleased."
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">',
         f"<title>{title}</title><style>{CSS}</style>",
         f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/>']
    if narrow:
        o += [text("head1", pad, 70, "ink", False), text("head2", pad, 122, "ink", False),
              f'<g transform="translate(20 150)">{_scene(c, text)}</g>',
              text("likes", pad, 484, "tan", False), text("nope", pad, 520, "dim", False)]
    else:
        o += [text("head1", pad, 134, "ink", False), text("head2", pad, 188, "ink", False),
              text("likes", pad, 258, "tan", False), text("nope", pad, 294, "dim", False),
              f'<g transform="translate(580 44)">{_scene(c, text)}</g>']
    o.append("</svg>")
    return "\n".join(o)
