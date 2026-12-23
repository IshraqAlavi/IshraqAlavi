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
SKIN = "#dfaa78"
HAIR = "#1d1815"
SHIRT = "#3f6e8c"
SHIRT_DARK = "#2b4f68"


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
    _frames("eyes", "0%,37%{transform:none}42%,58%{transform:translate(19px,3px)}63%{transform:translate(17px,-18px)}68%,100%{transform:none}"),
    _frames("brow", "0%,37%{transform:none}41%,58%{transform:translateY(-26px)}63%,100%{transform:none}"),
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
    # blue t-shirt with short sleeves
    o.append(f'<path d="M124 252L130 222Q138 196 170 188L206 180H258L294 188Q326 196 334 222L340 252Z" fill="{SHIRT}"/>')
    o.append(f'<path {stroke(SHIRT_DARK,4)} d="M154 212L148 250M310 212L316 250"/>')
    # The head follows the shape of the face mark it is based on, drawn in the mark's own 890 x 890 space
    o.append('<g transform="translate(126.7 7) scale(.236)">')
    o.append(f'<defs><linearGradient id="hair" gradientUnits="userSpaceOnUse" x1="0" y1="120" x2="0" y2="450"><stop offset="0" stop-color="{HAIR}"/>'
             f'<stop offset="1" stop-color="{HAIR}" stop-opacity=".3"/></linearGradient>'
             f'<linearGradient id="beard" gradientUnits="userSpaceOnUse" x1="0" y1="465" x2="0" y2="730"><stop offset="0" stop-color="{HAIR}" stop-opacity=".25"/>'
             f'<stop offset="1" stop-color="{HAIR}"/></linearGradient></defs>')
    head = ("M188 300C188 140 280 38 446 38S704 140 704 290C704 380 690 430 682 465C690 530 680 610 660 660"
            "C620 760 545 850 446 850S272 760 232 660C212 610 202 530 208 465C200 430 188 380 188 300Z")
    o.append(f'<path d="{head}" fill="{SKIN}" stroke="{c["rim"]}" stroke-width="12"/>')
    # cropped hair with a square hairline, fading down the sides
    o.append('<path fill="url(#hair)" d="M188 300C188 140 280 38 446 38S704 140 704 290C704 370 692 420 682 465C676 410 668 370 660 340'
             'C654 312 645 300 636 292C640 260 645 235 640 195C605 148 530 122 446 122S287 148 252 195C247 235 248 260 254 274'
             'C250 295 240 310 232 330C218 370 212 420 208 465C198 420 188 370 188 300Z"/>')
    # beard along the jaw
    o.append('<path fill="url(#beard)" d="M208 465C206 520 210 545 216 560C235 610 270 648 298 664C306 695 310 722 324 745C338 768 362 768 382 761'
             'C410 750 428 746 446 746S482 750 510 761C530 768 554 768 568 745C582 722 586 695 594 664C622 648 657 610 676 560'
             'C682 545 686 520 682 465C690 530 680 610 660 660C620 760 545 850 446 850S272 760 232 660C212 610 202 530 208 465Z"/>')
    # the heavy brows
    o.append(f'<g class="brow" fill="{HAIR}"><path d="M250 368C252 332 290 296 350 294C378 293 390 296 392 304L405 334C340 328 285 336 250 368Z"/>'
             '<path d="M642 368C640 332 602 296 542 294C514 293 502 296 500 304L487 334C552 328 607 336 642 368Z"/></g>')
    o.append('<g class="open">')
    for x in (332, 560):
        o.append(f'<g class="blink"><ellipse cx="{x}" cy="414" rx="37" ry="39" fill="#fff"/>'
                 f'<g class="eyes"><circle cx="{x}" cy="419" r="21" fill="{FACE}"/><circle cx="{x+8}" cy="410" r="7" fill="#fff"/></g></g>')
    o.append("</g>")
    face = f'fill="none" stroke="{FACE}" stroke-linecap="round" stroke-linejoin="round"'
    o.append(f'<path class="happy" opacity="0" {face} stroke-width="24" d="M286 430q46-58 92 0M514 430q46-58 92 0"/>')
    o.append(f'<path {face} stroke-width="15" stroke-opacity=".45" d="M430 470q-8 52-20 68q36 22 72 0"/>')
    # thin-framed glasses: two lenses, a bridge and the arms back to the ears
    o.append(f'<g fill="none" stroke="{FACE}" stroke-width="9" stroke-linecap="round">'
             '<rect x="255" y="357" width="154" height="122" rx="48"/><rect x="483" y="357" width="154" height="122" rx="48"/>'
             '<path d="M409 400q37-22 74 0M255 398L196 386M637 398L696 386"/></g>')
    # a slightly open smile: corners lifted, top teeth, a hint of tongue
    o.append(f'<path fill="#3a1f1c" stroke="{FACE}" stroke-width="9" stroke-linejoin="round" d="M366 626Q446 660 526 626C514 674 484 696 446 696S378 674 366 626Z"/>')
    o.append('<path fill="#fff" d="M379 637Q446 663 513 637Q508 653 499 662Q446 678 393 662Q384 653 379 637Z"/>')
    o.append('<path fill="#d9776a" d="M412 686Q446 666 480 686Q464 692 446 692T412 686Z"/>')
    o.append(f'<path {face} stroke-width="10" d="M354 632q10-2 16-14M538 632q-10-2-16-14"/>')
    o.append(f'<path fill="{HAIR}" d="M314 664C310 632 314 612 322 603C346 577 392 563 430 563C440 563 440 572 446 572S452 563 462 563'
             'C500 563 546 577 570 603C580 613 580 634 576 664C548 632 508 608 470 610C458 610 456 618 446 618S434 610 422 610C384 608 344 632 314 664Z"/>')
    o.append("</g>")
    # ribbed crew neckline, following the jaw
    o.append(f'<path {stroke(SHIRT_DARK,9)} d="M183 185Q198 212 232 213Q266 212 281 185"/>')
    # headphones
    o.append(f'<path {stroke(width=8)} d="M167 100C160 -40 304 -40 297 100"/>')
    for x in (156, 286):
        o.append(f'<rect x="{x}" y="86" width="22" height="46" rx="10" fill="{c["ink"]}"/>')
    o.append("</g>")

    # laptop (its back faces us), with the Apple mark
    o.append(f'<path d="M164 208h136a9 9 0 0 1 9 10l-4 32H159l-4-32a9 9 0 0 1 9-10z" fill="{c["ink"]}"/>')
    o.append(f'<path transform="translate(223.6 219.4) scale(.7)" fill="{c["bg"]}" d="M12 8C9 8 7.5 6 4.5 7.5C1 9 0 13 .5 16.5C1.2 21.5 5 27.5 8 27.5'
             'C9.8 27.5 10.2 26.5 12 26.5S14.2 27.5 16 27.5C19 27.5 21.5 23 23 19.5C20 18.2 18.8 16 19 13.5C19.2 11.3 20.3 9.8 22 8.8'
             'C20.5 7 18.5 6.8 17 7C14.8 7.3 13.8 8 12 8ZM11.8 6.5C11.5 3.5 14 .5 17.2 0C17.6 3.2 15 6.4 11.8 6.5Z"/>')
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

    title = "Meet the one who does the wiring: typing away, spotting a bug, flicking it off and looking pleased."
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
