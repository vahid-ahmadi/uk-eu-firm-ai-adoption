"""Conceptual cover illustration (1456x816), in the screen-print style of the website's
paper-cover series (deep teal ground, paper and mint ink, fine grain, terracotta mark).

Two mirrored quays of firms step up from a small shop at the outer edge to a tower beside
the water. A lit window is a firm using AI.
  - Every low and mid building is an exact mirror image, with one window in three lit.
  - The two towers have 40 windows each: 18 lit on the left (45%), 28 on the right (70%).
  - Nine terracotta, half-drawn windows on the left tower (23%) are the "not sure" answers.
Both towers fly a flag of the same size at the same height.

Run:  python scripts/cover_concept.py   (writes charts/cover_concept.svg and, if Google
Chrome is installed, renders charts/cover_concept.png with it so the grain filter shows)
"""
from pathlib import Path
import math
import random
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
W, H = 1456, 816
C = dict(deep="#0b352e", ground="#12493f", mid="#2c7564", mid2="#24695a", sage="#6fa594",
         mint="#bcd9cd", paper="#f5f0e4", warm="#e07b4c")
GY = 674            # pavement line
CX = W / 2          # mirror axis
ROAD = GY + 50      # where wheels touch the road
TW, TH = 150, 462   # tower width and height
TX = 553            # left tower's left edge (the right tower mirrors it)
FW, FH = 108, 72    # flag size, the same for both
FLAG_Y = 98

# ---------------------------------------------------------------- small helpers
def rect(x, y, w, h, fill, op=None, extra=""):
    o = f' opacity="{op}"' if op is not None else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{o}{extra}/>'


def person(x, y, s, fill, case=False):
    out = (f'<circle cx="{x:.1f}" cy="{y-16*s:.1f}" r="{3.8*s:.1f}" fill="{fill}"/>'
           f'<path d="M{x-5.5*s:.1f} {y} V{y-7*s:.1f} Q{x-5.5*s:.1f} {y-11.5*s:.1f} {x:.1f} {y-11.5*s:.1f} '
           f'Q{x+5.5*s:.1f} {y-11.5*s:.1f} {x+5.5*s:.1f} {y-7*s:.1f} V{y} Z" fill="{fill}"/>')
    if case:  # a briefcase
        out += rect(x + 6 * s, y - 8 * s, 6.5 * s, 5.5 * s, C["sage"])
    return out


def tree(x, r=14):
    return (rect(x - 2, GY - 26, 4, 26, C["sage"]) +
            f'<circle cx="{x}" cy="{GY-30-r*0.4:.1f}" r="{r}" fill="{C["sage"]}"/>'
            f'<circle cx="{x-4}" cy="{GY-34-r*0.4:.1f}" r="{r*0.42:.1f}" fill="{C["mint"]}" opacity="0.5"/>')


def wheel(x, r=6.5):
    return (f'<circle cx="{x}" cy="{ROAD-r}" r="{r}" fill="{C["deep"]}"/>'
            f'<circle cx="{x}" cy="{ROAD-r}" r="{r*0.38:.1f}" fill="{C["mint"]}"/>')


def car(x):
    y = ROAD - 5
    return (f'<path d="M{x+12} {y-15} L{x+19} {y-28} H{x+38} L{x+46} {y-15} Z" fill="{C["paper"]}"/>'
            f'<path d="M{x+17} {y-16} L{x+21.5} {y-24.5} H{x+27} V{y-16} Z M{x+30} {y-16} V{y-24.5} H{x+36} L{x+41} {y-16} Z" fill="{C["mid"]}"/>'
            f'<rect x="{x}" y="{y-16}" width="58" height="14" rx="5" fill="{C["paper"]}"/>'
            + wheel(x + 13) + wheel(x + 45))


def van(x):
    y = ROAD - 5
    return (rect(x, y - 36, 50, 34, C["mint"]) + rect(x, y - 22, 50, 4, C["sage"]) +
            f'<path d="M{x+52} {y-2} V{y-27} H{x+64} L{x+74} {y-14} V{y-2} Z" fill="{C["sage"]}"/>'
            f'<path d="M{x+56} {y-23} H{x+62.5} L{x+69} {y-14.5} H{x+56} Z" fill="{C["deep"]}" opacity="0.7"/>'
            + wheel(x + 13) + wheel(x + 60))


def cyclist(x):
    y = ROAD
    p = C["paper"]
    return (f'<g fill="none" stroke="{p}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="{x}" cy="{y-9}" r="9"/><circle cx="{x+28}" cy="{y-9}" r="9"/>'
            f'<path d="M{x} {y-9} L{x+11} {y-22} H{x+23} L{x+28} {y-9} M{x+11} {y-22} L{x+15} {y-9} L{x+23} {y-22} M{x+22} {y-27} H{x+27}"/></g>'
            f'<path d="M{x+9} {y-24} L{x+13} {y-38} L{x+23} {y-30}" fill="none" stroke="{p}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{x+15}" cy="{y-45}" r="5" fill="{p}"/>')


def windows(x, top, w, h, cols, rows, lit, mx=14, my=18, clear=58, mullion=False, body=None, mirror=False):
    """Window grid. `lit` is a set of (row, col); returns svg and the cell geometry."""
    ww = (w - 2 * mx) / (cols * 1.5 - 0.5)
    avail = h - my - clear
    pitch = avail / rows
    wh = min(pitch * 0.62, ww * 1.25)
    out = []
    for r in range(rows):
        for c in range(cols):
            wx = x + mx + c * ww * 1.5
            wy = top + my + r * pitch
            on = (r, c) in lit
            out.append(rect(wx, wy, ww, wh, C["paper"] if on else C["mint"], None if on else 0.17))
            if mullion:
                out.append(rect(wx, wy + wh * 0.46, ww, 2, body))
    return "".join(out)


def people(x, w, n, seed, door=True):
    rr = random.Random(seed)
    out = []
    slots = [x + 12 + k * 16.5 for k in range(int((w - 24) / 16.5) + 1)]
    if door:
        slots = [s for s in slots if abs(s - (x + w / 2)) > 15]
    for k, px in enumerate(sorted(rr.sample(slots, min(n, len(slots))))):
        out.append(person(px, GY, rr.choice([1.15, 1.22, 1.3]), C["mint"] if k % 4 == 3 else C["paper"], case=(k % 3 == 1)))
    return "".join(out)


def third(cols, rows, seed):
    """Exactly one window in three lit (rounded), in a seeded arrangement."""
    cells = [(r, c) for r in range(rows) for c in range(cols)]
    random.Random(seed).shuffle(cells)
    return set(cells[:round(len(cells) / 3)])


# ---------------------------------------------------------------- one quay (drawn once, mirrored once)
def quay():
    o = []
    # sky: flat screen-print clouds
    for cx, cy, cw in [(150, 168, 150), (196, 188, 92), (392, 104, 120), (360, 122, 70)]:
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="13" rx="6.5" fill="{C["mint"]}" opacity="0.2"/>')
    # far skyline, then a nearer one with faint windows
    for fx, fh in [(24, 96), (88, 150), (150, 118), (214, 196), (276, 156), (340, 244), (404, 204), (470, 294), (540, 256), (606, 334)]:
        o.append(rect(fx, GY - fh, 58, fh, C["mid"], 0.22))
    for fx, fw, fh in [(52, 44, 150), (128, 40, 196), (214, 50, 236), (300, 46, 300), (418, 48, 390)]:
        o.append(rect(fx, GY - fh, fw, fh, C["mid"], 0.4))
        for r in range(int((fh - 40) / 26)):
            for c in range(2):
                o.append(rect(fx + 9 + c * (fw - 18 - 9) , GY - fh + 14 + r * 26, 9, 12, C["mint"], 0.1))
    o.append(rect(0, GY - 130, 730, 130, "url(#dots)", 0.09))

    # 1. corner shop: awning, lit display window, flat above (1 of 3 windows lit)
    x, w, h = 76, 66, 98
    top = GY - h
    o.append(rect(x, top, w, h, C["mid2"]))
    o.append(rect(x - 3, top - 6, w + 6, 6, C["sage"]))
    o.append(rect(x + 44, top - 22, 10, 16, C["mid2"]))                       # chimney
    for c in range(2):
        o.append(rect(x + 11 + c * 27, top + 14, 17, 20, C["mint"], 0.17))
    o.append(rect(x + 8, GY - 40, 30, 26, C["paper"]))                        # display window (lit)
    o.append(rect(x + 44, GY - 40, 15, 40, C["deep"], 0.65))                  # door
    n = 6; st = (w + 6) / n
    o.append(rect(x - 3, GY - 58, w + 6, 10, C["paper"]))
    for k in range(n):
        o.append(f'<circle cx="{x-3+st/2+k*st:.1f}" cy="{GY-48}" r="{st/2:.1f}" fill="{C["paper"] if k % 2 == 0 else C["warm"] if False else C["sage"]}"/>')
    o.append(person(x - 15, GY, 1.22, C["paper"]))

    # 2. townhouse: pitched roof, chimney (1 of 3 lit)
    x, w, h = 151, 76, 112
    top = GY - h
    o.append(f'<path d="M{x-4} {top} L{x+w/2} {top-34} L{x+w+4} {top} Z" fill="{C["sage"]}"/>')
    o.append(rect(x + 54, top - 34, 11, 26, C["mid"]))
    o.append(rect(x, top, w, h, C["mid"]))
    o.append(windows(x, top, w, h, 3, 1, {(0, 1)}, mx=11, my=20, clear=62))
    o.append(rect(x + w / 2 - 9, GY - 34, 18, 34, C["deep"], 0.6))
    o.append(rect(x + 9, GY - 40, 16, 18, C["mint"], 0.17) + rect(x + w - 25, GY - 40, 16, 18, C["mint"], 0.17))
    o.append(people(x, w, 2, 11))

    # 3. workshop: sawtooth roof, stack with smoke (2 of 6 lit)
    x, w, h = 236, 86, 150
    top = GY - h
    d = "".join(f'M{x+k*w/3:.1f} {top} V{top-26} L{x+(k+1)*w/3:.1f} {top} Z ' for k in range(3))
    o.append(f'<path d="{d}" fill="{C["mid2"]}"/>')
    o.append(rect(x + w - 16, top - 52, 11, 52, C["sage"]))
    o.append(f'<circle cx="{x+w-6}" cy="{top-64}" r="8" fill="{C["mint"]}" opacity="0.3"/><circle cx="{x+w+6}" cy="{top-80}" r="11" fill="{C["mint"]}" opacity="0.2"/>')
    o.append(rect(x, top, w, h, C["mid2"]))
    o.append(rect(x + w - 5, top, 5, h, C["sage"], 0.35))
    o.append(windows(x, top, w, h, 3, 2, third(3, 2, 3), clear=64))
    o.append(rect(x + w / 2 - 17, GY - 36, 34, 36, C["deep"], 0.6))            # roller door
    for k in range(3):
        o.append(rect(x + w / 2 - 17, GY - 30 + k * 10, 34, 1.5, C["sage"], 0.5))
    o.append(people(x, w, 3, 12))

    # 4. office block: parapet, aerial, tall mullioned windows (5 of 15 lit)
    x, w, h = 331, 96, 244
    top = GY - h
    o.append(rect(x + 8, top - 10, w - 16, 10, C["mid"]))
    o.append(f'<path d="M{x+24} {top-10} V{top-46} M{x+16} {top-36} H{x+32} M{x+19} {top-28} H{x+29}" stroke="{C["mint"]}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    o.append(rect(x + 58, top - 24, 20, 14, C["sage"]))                         # vent box
    o.append(rect(x, top, w, h, C["mid"]))
    o.append(rect(x + w - 5, top, 5, h, C["sage"], 0.35))
    o.append(windows(x, top, w, h, 3, 5, third(3, 5, 4), mullion=True, body=C["mid"]))
    o.append(rect(x + w / 2 - 11, GY - 32, 22, 32, C["deep"], 0.6))
    o.append(people(x, w, 3, 13))

    # 5. mid-rise: water tank, vents (9 of 28 lit)
    x, w, h = 436, 108, 344
    top = GY - h
    tx = x + 16
    o.append(f'<path d="M{tx+3} {top} V{top-14} M{tx+25} {top} V{top-14}" stroke="{C["sage"]}" stroke-width="3"/>')
    o.append(rect(tx, top - 38, 28, 26, C["sage"]) + f'<path d="M{tx-3} {top-38} L{tx+14} {top-50} L{tx+31} {top-38} Z" fill="{C["mint"]}"/>')
    o.append(rect(tx, top - 28, 28, 2, C["mid"]) + rect(tx, top - 20, 28, 2, C["mid"]))
    o.append(rect(x + 62, top - 16, 30, 16, C["mid2"]) + rect(x + 70, top - 24, 6, 8, C["sage"]) + rect(x + 81, top - 22, 6, 6, C["sage"]))
    o.append(rect(x, top, w, h, C["mid2"]))
    o.append(rect(x + w - 5, top, 5, h, C["sage"], 0.35))
    o.append(windows(x, top, w, h, 4, 7, third(4, 7, 5)))
    o.append(rect(x + w / 2 - 12, GY - 34, 24, 34, C["deep"], 0.6))
    o.append(people(x, w, 4, 14))

    # 6. tower shell (windows and flag are drawn per side)
    x, w, h = TX, TW, TH
    top = GY - h
    o.append(rect(x + 44, top - 20, 78, 20, C["mid"]))                          # plant room
    for k in range(5):
        o.append(rect(x + 52 + k * 13, top - 14, 7, 9, C["deep"], 0.45))        # louvres
    o.append(rect(x + 128, top - 12, 12, 12, C["sage"]))
    o.append(rect(x, top, w, h, C["mid"]))
    for r in range(1, 10):                                                      # floor lines
        o.append(rect(x, top + 16 + r * 38.2 - 7, w, 1.5, C["sage"], 0.22))
    o.append(rect(x + w - 6, top, 6, h, C["sage"], 0.4))
    o.append(rect(x - 3, top - 4, w + 6, 5, C["sage"]))
    o.append(rect(x + w / 2 - 20, GY - 40, 40, 40, C["deep"], 0.65))            # lobby
    o.append(rect(x + w / 2 - 1, GY - 40, 2, 40, C["sage"], 0.6))
    o.append(rect(x + w / 2 - 30, GY - 48, 60, 7, C["mint"]))                   # canopy
    o.append(people(x, w, 6, 15))
    # flag mast (flag itself added per side)
    o.append(f'<path d="M{x+21} {top-4} V{FLAG_Y-6}" stroke="{C["paper"]}" stroke-width="3.2" stroke-linecap="round"/>'
             f'<circle cx="{x+21}" cy="{FLAG_Y-9}" r="4.5" fill="{C["paper"]}"/>')

    # street trees and lamps
    o.append(tree(146) + tree(326, 12))
    for lx in (230, 432, 548):
        o.append(f'<path d="M{lx} {GY} V{GY-44} H{lx+9}" fill="none" stroke="{C["mint"]}" stroke-width="2" stroke-linecap="round"/>'
                 f'<circle cx="{lx+10}" cy="{GY-41}" r="3.2" fill="{C["paper"]}"/>')

    # pavement, road, traffic
    o.append(rect(0, GY, 716, H - GY, C["deep"], 0.5))
    o.append(rect(40, GY, 676, 7, C["mid"], 0.9))
    o.append(f'<path d="M40 {GY} H716" stroke="{C["mint"]}" stroke-opacity="0.7" stroke-width="2.5"/>')
    o.append(f'<path d="M52 {ROAD+12} H640" stroke="{C["mint"]}" stroke-opacity="0.3" stroke-width="2" stroke-dasharray="22 16"/>')
    o.append(car(196) + cyclist(352) + van(468))
    # quay edge and bollards beside the water
    for k in range(3):
        bx = 664 - k * 6
        by = ROAD + 34 + k * 26
        o.append(rect(bx - k * 9, by, 7 + k, 12 + k * 2, C["mint"], 0.6))
    # halftone and hatching fading into the foreground
    o.append(rect(40, ROAD + 30, 560, 66, "url(#hatch)", 0.1))
    return "".join(o)


def tower_windows(side, lit, unsure):
    x = TX if side == "L" else W - TX - TW
    top = GY - TH
    cols, rows, mx = 4, 10, 18
    ww = (TW - 2 * mx) / (cols * 1.5 - 0.5)
    pitch = 38.2
    wh = 23
    out = []
    for r in range(rows):
        for c in range(cols):
            cc = c if side == "L" else cols - 1 - c
            wx = x + mx + cc * ww * 1.5
            wy = top + 16 + r * pitch
            if (r, c) in lit:
                out.append(rect(wx, wy, ww, wh, C["paper"]))
            elif (r, c) in unsure:      # blind half drawn: neither lit nor dark
                out.append(rect(wx, wy, ww, wh, C["warm"]) + rect(wx, wy, ww, wh * 0.38, C["deep"], 0.72))
            else:
                out.append(rect(wx, wy, ww, wh, C["mint"], 0.17))
    return "".join(out)


def star(cx, cy, r):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rad = r if k % 2 == 0 else r * 0.382
        pts.append(f"{cx + rad * math.cos(a):.2f},{cy + rad * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="#e8c35a"/>'


def flag_uk(x, y):
    """Union Flag, correct counterchange, slightly muted. Drawn on a 60x30 grid then scaled."""
    blue, red, white = "#1d2f6f", "#c23b34", C["paper"]
    return (f'<g transform="translate({x},{y}) scale({FW/60},{FH/30})" clip-path="url(#uk-s)">'
            f'<path d="M0,0 v30 h60 v-30 z" fill="{blue}"/>'
            f'<path d="M0,0 L60,30 M60,0 L0,30" stroke="{white}" stroke-width="6"/>'
            f'<path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#uk-t)" stroke="{red}" stroke-width="4"/>'
            f'<path d="M30,0 v30 M0,15 h60" stroke="{white}" stroke-width="10"/>'
            f'<path d="M30,0 v30 M0,15 h60" stroke="{red}" stroke-width="6"/></g>'
            f'<rect x="{x}" y="{y}" width="{FW}" height="{FH}" fill="none" stroke="{C["paper"]}" stroke-opacity="0.55" stroke-width="1.5"/>')


def flag_eu(x, y):
    """Twelve upright five-pointed gold stars in a ring on blue, slightly muted."""
    out = [rect(x, y, FW, FH, "#24479c")]
    for k in range(12):
        a = k * math.pi / 6
        out.append(star(x + FW / 2 + 24 * math.sin(a), y + FH / 2 - 24 * math.cos(a), 5.2))
    out.append(f'<rect x="{x}" y="{y}" width="{FW}" height="{FH}" fill="none" stroke="{C["paper"]}" stroke-opacity="0.55" stroke-width="1.5"/>')
    return "".join(out)


# ---------------------------------------------------------------- compose
cells = [(r, c) for r in range(10) for c in range(4)]
random.Random(21).shuffle(cells)
LIT_L = set(cells[:18])              # 45% of 40
UNSURE = set(cells[18:27])           # 23% of 40: lit on the right, undetermined on the left
LIT_R = set(cells[:28])              # 70% of 40

o = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>']
for k, rad in enumerate([170, 262, 366, 486, 624]):
    o.append(f'<circle cx="{CX}" cy="250" r="{rad}" fill="none" stroke="{C["mint"]}" stroke-opacity="{0.26-k*0.04:.2f}" stroke-width="1.6" clip-path="url(#sky)"/>')
o.append(f'<g id="quay">{quay()}</g>')
o.append(f'<use href="#quay" transform="translate({W},0) scale(-1,1)"/>')
o.append(tower_windows("L", LIT_L, UNSURE) + tower_windows("R", LIT_R, set()))
o.append(flag_uk(TX + 21 + 2, FLAG_Y))
o.append(flag_eu(W - TX - 21 - 2 - FW, FLAG_Y))      # hoist on the mirrored mast, flying outward

# the water between the two quays, widening toward the viewer
wl, wr = CX - 25, CX + 25
o.append(f'<path d="M{wl} {GY} H{wr} L{CX+118} {H} H{CX-118} Z" fill="{C["deep"]}"/>')
o.append(f'<path d="M{wl} {GY} L{CX-118} {H} M{wr} {GY} L{CX+118} {H}" stroke="{C["mint"]}" stroke-opacity="0.55" stroke-width="2" fill="none"/>')
for k, y in enumerate([GY + 20, GY + 44, GY + 72, GY + 104, GY + 132]):
    half = 14 + (y - GY) * 0.56
    n = max(2, int(half * 2 / 20))
    seg = half * 2 / n
    d = f'M{CX-half:.1f} {y} q{seg/4:.1f} -4 {seg/2:.1f} 0 ' + f't{seg/2:.1f} 0 ' * (n * 2 - 1)
    o.append(f'<path d="{d}" fill="none" stroke="{C["mint"]}" stroke-opacity="{0.5-k*0.06:.2f}" stroke-width="1.8"/>')
# a small ferry mid-water
by = GY + 92
o.append(f'<path d="M{CX-30} {by-12} H{CX+30} L{CX+22} {by} H{CX-22} Z" fill="{C["paper"]}"/>'
         + rect(CX - 14, by - 24, 26, 12, C["paper"]) + rect(CX - 10, by - 21, 5, 5, C["mid"]) + rect(CX - 2, by - 21, 5, 5, C["mid"])
         + rect(CX + 6, by - 21, 5, 5, C["mid"]) + rect(CX + 3, by - 32, 5, 8, C["mint"]))

defs = f'''<defs>
<linearGradient id="bg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="500" y2="{H}">
<stop offset="0" stop-color="{C["ground"]}"/><stop offset="1" stop-color="{C["deep"]}"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="{CX}" cy="250" r="760">
<stop offset="0" stop-color="{C["sage"]}" stop-opacity="0.46"/><stop offset="0.55" stop-color="{C["sage"]}" stop-opacity="0.09"/>
<stop offset="1" stop-color="{C["sage"]}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="2" fill="{C["mint"]}"/></pattern>
<pattern id="hatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V12" stroke="{C["mint"]}" stroke-width="2"/></pattern>
<clipPath id="sky"><rect width="{W}" height="{GY}"/></clipPath>
<clipPath id="uk-s"><path d="M0,0 v30 h60 v-30 z"/></clipPath>
<clipPath id="uk-t"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath>
<filter id="grain" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4" stitchTiles="stitch"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.5 -0.6"/></filter>
</defs>'''
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n{defs}\n'
       + "\n".join(o) + f'\n<rect width="{W}" height="{H}" filter="url(#grain)" opacity="0.16"/>\n</svg>\n')
out = ROOT / "charts/cover_concept.svg"
out.write_text(svg)
print("wrote", out)

chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
if chrome.exists():
    png = ROOT / "charts/cover_concept.png"
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "wrap.html"
        page.write_text(f'<html><body style="margin:0;overflow:hidden"><img src="{out.as_uri()}" style="display:block"></body></html>')
        subprocess.run([str(chrome), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={W},{H}", f"--screenshot={png}", page.as_uri()], check=True, capture_output=True)
    print("wrote", png)
