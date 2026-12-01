#!/usr/bin/env python3
"""Build the LSC Lab logo files (SVG) from one source of truth.

Usage:
    python3 brand/src/build_brand.py path/to/IBMPlexSans[wdth,wght].ttf

The font is IBM Plex Sans (SIL Open Font License), available from
https://github.com/google/fonts/tree/main/ofl/ibmplexsans
Text in the lock-ups is converted to outlines, so the SVGs look the same on
every machine, with or without the font installed.

Writes to brand/svg/ and brand/icons/. PNG exports are made from these SVGs
(see brand/README.md).
"""
import math
import os
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # brand/

# ------------------------------------------------------------------ palette
# Keep in sync with the tokens at the top of assets/css/main.css.
C = {
    "leaf_light": "#7cc47e",
    "leaf_dark": "#2e7d3e",
    "red": "#bc0031",          # UvA red, used once: the output node
    "ink": "#17211b",
    "ink_soft": "#56635a",
    "paper": "#ffffff",
    # on dark backgrounds
    "d_leaf_light": "#9ad99a",
    "d_leaf_dark": "#4ea65a",
    "d_red": "#ef4a6a",
    "d_ink": "#e8ede7",
    "d_ink_soft": "#a7b3aa",
    "d_paper": "#0f1712",
}

NAME = "LSC Lab"
FULL = "Large-Scale Sustainable Computing"

# ------------------------------------------------------------------ geometry
# The mark lives in a 48 x 48 box. The leaf runs from its stem (bottom-left)
# to its tip (top-right). Inside it, a small neural network (2-3-3-2 layers,
# fully connected) runs from base to tip and ends in a red output node.
LEAF = "M3 45 C1 18 18 1 45 3 C47 30 30 47 3 45 Z"
BASE, TIP = (3.0, 45.0), (45.0, 3.0)


def along(u, v):
    """Point at fraction u along the midrib, offset v across it."""
    ax, ay = TIP[0] - BASE[0], TIP[1] - BASE[1]
    l = math.hypot(ax, ay)
    nx, ny = ay / l, -ax / l
    return (round(BASE[0] + ax * u + nx * v, 2), round(BASE[1] + ay * u + ny * v, 2))


LAYERS = [[-5, 5], [-9, 0, 9], [-9, 0, 9], [-5, 5]]
US = [0.24, 0.42, 0.60, 0.78]
NODES = [[along(u, v) for v in vs] for u, vs in zip(US, LAYERS)]
IN_NODE, OUT_NODE = along(0.08, 0), along(0.93, 0)
EDGES = [(a, b) for k in range(len(NODES) - 1) for a in NODES[k] for b in NODES[k + 1]]
EDGES += [(IN_NODE, n) for n in NODES[0]] + [(OUT_NODE, n) for n in NODES[-1]]


def network_shapes(colour, line_w=1.2, node_r=2.5):
    lines = "".join(
        f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a, b in EDGES)
    nodes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{node_r}"/>' for layer in NODES for x, y in layer)
    return (f'<g stroke="{colour}" stroke-width="{line_w}" stroke-linecap="round">{lines}</g>'
            f'<g fill="{colour}">{nodes}</g>'
            f'<circle cx="{OUT_NODE[0]}" cy="{OUT_NODE[1]}" r="4.4" fill="{colour}"/>')


def mark(uid, light, dark, red, x=0, y=0, size=48):
    """The neural-leaf mark. The network is cut out (transparent) using a mask,
    so the mark works on any background. `light`/`dark` are the two leaf
    halves; pass the same colour twice for a one-colour mark."""
    s = size / 48
    return f'''<g transform="translate({x} {y}) scale({s})">
  <defs>
    <mask id="{uid}-cut" maskUnits="userSpaceOnUse" x="0" y="0" width="48" height="48">
      <rect width="48" height="48" fill="#fff"/>
      {network_shapes("#000")}
    </mask>
    <clipPath id="{uid}-a"><path d="M0 48 L48 0 L0 0 Z"/></clipPath>
    <clipPath id="{uid}-b"><path d="M0 48 L48 0 L48 48 Z"/></clipPath>
  </defs>
  <line x1="1.5" y1="46.5" x2="7" y2="41" stroke="{dark}" stroke-width="2.8" stroke-linecap="round"/>
  <g mask="url(#{uid}-cut)">
    <path d="{LEAF}" fill="{light}" clip-path="url(#{uid}-a)"/>
    <path d="{LEAF}" fill="{dark}" clip-path="url(#{uid}-b)"/>
  </g>
  <circle cx="{OUT_NODE[0]}" cy="{OUT_NODE[1]}" r="3" fill="{red}"/>
</g>'''


# ------------------------------------------------------------------ text to outlines
class Outliner:
    def __init__(self, font_path):
        self.fonts = {}
        self.font_path = font_path

    def font(self, weight):
        if weight not in self.fonts:
            f = TTFont(self.font_path)
            self.fonts[weight] = instantiateVariableFont(f, {"wght": weight, "wdth": 100})
        return self.fonts[weight]

    def width(self, text, size, weight, tracking=0.0):
        f = self.font(weight)
        cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
        w = sum(hmtx[cmap[ord(ch)]][0] for ch in text) * size / upm
        return w + tracking * size * (len(text) - 1)

    def path(self, text, size, weight, x, y, tracking=0.0):
        f = self.font(weight)
        cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
        gs = f.getGlyphSet()
        sc = size / upm
        d = []
        cx = x
        for ch in text:
            g = cmap[ord(ch)]
            pen = SVGPathPen(gs)
            gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
            d.append(pen.getCommands())
            cx += hmtx[g][0] * sc + tracking * size
        return " ".join(p for p in d if p)


def fmt(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(w)} {fmt(h)}" '
            f'width="{fmt(w)}" height="{fmt(h)}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n{body}\n</svg>\n')


def write(rel, content):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as fh:
        fh.write(content)
    print("wrote", rel)


SCHEMES = {
    # name: (leaf light, leaf dark, red, name colour, subtitle colour)
    "": (C["leaf_light"], C["leaf_dark"], C["red"], C["ink"], C["ink_soft"]),
    "-on-dark": (C["d_leaf_light"], C["d_leaf_dark"], C["d_red"], C["d_ink"], C["d_ink_soft"]),
    "-mono-black": (C["ink"], C["ink"], C["ink"], C["ink"], C["ink"]),
    "-mono-white": ("#ffffff", "#ffffff", "#ffffff", "#ffffff", "#ffffff"),
}


def main(font_path):
    o = Outliner(font_path)
    title = f"{NAME}: {FULL}"

    for suffix, (ll, ld, rd, ink, soft) in SCHEMES.items():
        # 1. Mark only
        write(f"svg/lsc-mark{suffix}.svg", svg(48, 48, mark("m", ll, ld, rd), NAME))

        # 2. Horizontal lock-up: mark, then name over full name
        ms = 64
        tx = ms + 16
        n_size, s_size = 30, 13.6
        wn = o.width(NAME, n_size, 600)
        ws = o.width(FULL, s_size, 450, 0.01)
        w = tx + max(wn, ws) + 2
        body = (mark("h", ll, ld, rd, 0, 0, ms)
                + f'\n<path fill="{ink}" d="{o.path(NAME, n_size, 600, tx, 31)}"/>'
                + f'\n<path fill="{soft}" d="{o.path(FULL, s_size, 450, tx + 1, 53, 0.01)}"/>')
        write(f"svg/lsc-logo-horizontal{suffix}.svg", svg(w, ms, body, title))

        # 3. Stacked lock-up: mark above, centred text below
        ms2 = 112
        n2, s2 = 44, 16
        wn2 = o.width(NAME, n2, 600)
        ws2 = o.width(FULL, s2, 450, 0.01)
        w2 = max(ms2, wn2, ws2) + 8
        h2 = ms2 + 20 + 44 + 14 + 18
        body2 = (mark("s", ll, ld, rd, (w2 - ms2) / 2, 0, ms2)
                 + f'\n<path fill="{ink}" d="{o.path(NAME, n2, 600, (w2 - wn2) / 2, ms2 + 20 + 34)}"/>'
                 + f'\n<path fill="{soft}" d="{o.path(FULL, s2, 450, (w2 - ws2) / 2, h2 - 4, 0.01)}"/>')
        write(f"svg/lsc-logo-stacked{suffix}.svg", svg(w2, h2, body2, title))

    # 4. Favicon: adapts to the browser's light or dark theme.
    fav = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">
<style>
  .l{{fill:{C["leaf_light"]}}} .d{{fill:{C["leaf_dark"]}}} .s{{stroke:{C["leaf_dark"]}}} .r{{fill:{C["red"]}}}
  @media (prefers-color-scheme: dark) {{
    .l{{fill:{C["d_leaf_light"]}}} .d{{fill:{C["d_leaf_dark"]}}} .s{{stroke:{C["d_leaf_dark"]}}} .r{{fill:{C["d_red"]}}}
  }}
</style>
<defs>
  <mask id="f-cut" maskUnits="userSpaceOnUse" x="0" y="0" width="48" height="48">
    <rect width="48" height="48" fill="#fff"/>{network_shapes("#000", 1.5, 2.8)}
  </mask>
  <clipPath id="f-a"><path d="M0 48 L48 0 L0 0 Z"/></clipPath>
  <clipPath id="f-b"><path d="M0 48 L48 0 L48 48 Z"/></clipPath>
</defs>
<line class="s" x1="1.5" y1="46.5" x2="7" y2="41" stroke-width="3" stroke-linecap="round"/>
<g mask="url(#f-cut)">
  <path class="l" d="{LEAF}" clip-path="url(#f-a)"/>
  <path class="d" d="{LEAF}" clip-path="url(#f-b)"/>
</g>
<circle class="r" cx="{OUT_NODE[0]}" cy="{OUT_NODE[1]}" r="3.2"/>
</svg>
'''
    write("icons/favicon.svg", fav)

    # 5. App icon source (square, on paper background, for PNG export)
    write("icons/app-icon.svg", svg(512, 512,
          f'<rect width="512" height="512" rx="96" fill="{C["paper"]}"/>'
          + mark("a", C["leaf_light"], C["leaf_dark"], C["red"], 72, 72, 368), NAME))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
