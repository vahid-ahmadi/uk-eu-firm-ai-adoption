"""Conceptual cover illustration (1456x816), in the screen-print style of the website's
paper-cover series (deep teal ground, paper and mint ink, fine grain, one terracotta mark).

Light fills each building from the ground up to the share of firms using AI (March 2026,
see METHODS.md): 10-49 employees UK 30% / EU 29%; 50-249 UK about 41% / EU 46%;
250+ UK 45% / EU 71%. Terracotta floors are the 23% of large UK firms answering "not sure".

Variants (python scripts/cover_concept.py [a|b|c|3a|3b]; no argument writes the chosen one
to charts/cover_concept.svg/.png, a name writes charts/cover_concept_v2<letter>.* or _v3a/_v3b):
  a   two mirrored streets, small building at the outer edge, towers side by side
  b   one street rising left to right; every building split down the middle, UK half and EU half
  c   a single tower split down the middle, floors standing for firm size
  3a  the rising street of twins, with the two flags as kites flown from the tower roofs
  3b  two streets facing each other across the water, two big flags billowing toward each other
PNG is rendered with headless Google Chrome so the grain filter shows.
"""
from pathlib import Path
import math
import random
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CHOSEN = "4a"
W, H = 1456, 816
C = dict(deep="#0b352e", ground="#12493f", mid="#2c7564", mid2="#24695a", sage="#6fa594",
         mint="#bcd9cd", paper="#f5f0e4", warm="#e07b4c")
GY = 690
FW, FH = 102, 68


def rect(x, y, w, h, fill, op=None, extra=""):
    o = f' opacity="{op}"' if op is not None else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{o}{extra}/>'


def person(x, y, s, fill):
    return (f'<circle cx="{x:.1f}" cy="{y-16*s:.1f}" r="{3.8*s:.1f}" fill="{fill}"/>'
            f'<path d="M{x-5.5*s:.1f} {y} V{y-7*s:.1f} Q{x-5.5*s:.1f} {y-11.5*s:.1f} {x:.1f} {y-11.5*s:.1f} '
            f'Q{x+5.5*s:.1f} {y-11.5*s:.1f} {x+5.5*s:.1f} {y-7*s:.1f} V{y} Z" fill="{fill}"/>')


def crowd(x0, x1, n, seed):
    rr = random.Random(seed)
    slots = [x0 + k * 17 for k in range(int((x1 - x0) / 17) + 1)]
    xs = sorted(rr.sample(slots, min(n, len(slots))))
    return "".join(person(x, GY, rr.choice([1.2, 1.3, 1.38]), C["mint"] if k % 5 == 4 else C["paper"]) for k, x in enumerate(xs))


def half(x, w, floors, cols, lit, unsure=0, fh=22, base=34, mirror=False):
    """One half-building (or building): `lit` floors glow from the ground up, then `unsure`
    terracotta floors, the rest dark. Returns svg and the y of the roof."""
    h = base + floors * fh + 10
    top = GY - h
    o = [rect(x, top, w, h, C["mid2"])]
    mx = 12
    ww = (w - 2 * mx) / (cols * 1.5 - 0.5)
    wh = fh * 0.56
    for f in range(floors):
        y = GY - base - (f + 1) * fh
        state = "lit" if f < lit else "unsure" if f < lit + unsure else "dark"
        if state == "lit":
            o.append(rect(x, y, w, fh, C["sage"], 0.55))
        elif state == "dark":
            o.append(rect(x, y, w, fh, C["deep"], 0.6))
        else:
            o.append(rect(x, y, w, fh, C["warm"], 0.16))
        for c in range(cols):
            wx = x + mx + c * ww * 1.5
            wy = y + (fh - wh) / 2
            if state == "lit":
                o.append(rect(wx, wy, ww, wh, C["paper"]))
            elif state == "unsure":       # blind half drawn: neither lit nor dark
                o.append(rect(wx, wy, ww, wh, C["warm"]) + rect(wx, wy, ww, wh * 0.3, C["deep"], 0.75))
            else:
                o.append(rect(wx, wy, ww, wh, C["mint"], 0.1))
    o.append(rect(x - 2, top - 5, w + 4, 6, C["sage"]))            # parapet
    return "".join(o), top


def star(cx, cy, r):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rad = r if k % 2 == 0 else r * 0.382
        pts.append(f"{cx + rad * math.cos(a):.2f},{cy + rad * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="#e8c35a"/>'


def mast(x, roof, y):
    return (f'<path d="M{x} {roof} V{y-6}" stroke="{C["paper"]}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y-9}" r="4.5" fill="{C["paper"]}"/>')


def flag_uk(x, y):
    """Union Flag with the correct counterchange, slightly muted (60x30 grid, scaled)."""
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
        out.append(star(x + FW / 2 + FH / 3 * math.sin(a), y + FH / 2 - FH / 3 * math.cos(a), 5))
    out.append(f'<rect x="{x}" y="{y}" width="{FW}" height="{FH}" fill="none" stroke="{C["paper"]}" stroke-opacity="0.55" stroke-width="1.5"/>')
    return "".join(out)


def backdrop(gx, gy):
    o = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>']
    for k, rad in enumerate([190, 290, 400, 530, 680]):
        o.append(f'<circle cx="{gx}" cy="{gy}" r="{rad}" fill="none" stroke="{C["mint"]}" stroke-opacity="{0.24-k*0.04:.2f}" stroke-width="1.6" clip-path="url(#sky)"/>')
    return o


def ground(o):
    o.append(rect(0, GY, W, H - GY, C["deep"], 0.55))
    o.append(rect(60, GY, W - 120, 7, C["mid"], 0.9))
    o.append(f'<path d="M60 {GY} H{W-60}" stroke="{C["mint"]}" stroke-opacity="0.7" stroke-width="2.5"/>')
    o.append(f'<path d="M90 {GY+52} H{W-90}" stroke="{C["mint"]}" stroke-opacity="0.26" stroke-width="2" stroke-dasharray="24 18"/>')
    o.append(rect(60, GY + 78, W - 120, 48, "url(#hatch)", 0.08))


# ------------------------------------------------------------------ variant b (chosen)
def variant_b():
    """One street rising left to right. Each building is split by a seam: UK half, EU half."""
    seam = 10
    # (left edge, half width, floors, cols per half, UK lit, UK unsure, EU lit, floor height, people)
    spec = [(176, 86, 3, 2, 1, 0, 1, 30, 3),        # 10-49:  30% / 29%  -> 1 of 3 each
            (452, 128, 12, 3, 5, 0, 6, 22, 9),      # 50-249: ~41% / 46% -> 5 and 6 of 12
            (826, 172, 22, 4, 10, 5, 16, 21, 20)]   # 250+:   45% (+23% not sure) / 71% -> 10 (+5) and 16 of 22
    gx = spec[2][0] + spec[2][1] + seam / 2
    o = backdrop(gx, 250)
    # a few flat far blocks for depth, kept faint
    for fx, fw, fh in [(70, 70, 96), (330, 80, 150), (386, 50, 210), (716, 76, 250), (1196, 84, 330), (1262, 70, 220), (1326, 60, 130)]:
        o.append(rect(fx, GY - fh, fw, fh, C["mid"], 0.24))
    for cx, cy, cw in [(120, 150, 170), (176, 172, 100), (470, 96, 140), (430, 118, 80), (1250, 176, 110)]:
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="14" rx="7" fill="{C["mint"]}" opacity="0.16"/>')
    for i, (x, hw, floors, cols, ukl, uku, eul, fh, n) in enumerate(spec):
        l, top = half(x, hw, floors, cols, ukl, uku, fh)
        r, _ = half(x + hw + seam, hw, floors, cols, eul, 0, fh)
        o.append(rect(x + hw, top, seam, GY - top, C["deep"]))          # the seam
        o.append(l + r)
        full = 2 * hw + seam
        # entrance spanning the seam, canopy
        if i:
            o.append(rect(x + full / 2 - 26, GY - 30, 52, 30, C["deep"], 0.7) + rect(x + full / 2 - 34, GY - 36, 68, 6, C["mint"]))
        else:
            o.append(rect(x + hw - 24, GY - 28, 18, 28, C["deep"], 0.7) + rect(x + hw + seam + 6, GY - 28, 18, 28, C["deep"], 0.7))
        if i == 0:      # shop: awning scallops
            for hx in (x, x + hw + seam):          # striped awnings
                for k in range(6):
                    o.append(rect(hx - 3 + k * (hw + 6) / 6, GY - 38, (hw + 6) / 6, 10, C["paper"] if k % 2 == 0 else C["sage"]))
            o.append(rect(x + 132, top - 26, 14, 22, C["mid2"]))
        if i == 1:      # water tank and vent
            tx = x + 30
            o.append(f'<path d="M{tx+3} {top-4} V{top-16} M{tx+27} {top-4} V{top-16}" stroke="{C["sage"]}" stroke-width="3"/>'
                     + rect(tx, top - 42, 30, 28, C["sage"]) + f'<path d="M{tx-3} {top-42} L{tx+15} {top-55} L{tx+33} {top-42} Z" fill="{C["mint"]}"/>'
                     + rect(x + full - 70, top - 20, 34, 16, C["mid"]))
        if i == 2:      # plant rooms, then the two flags at the same height on the same masts
            for hx in (x, x + hw + seam):
                o.append(rect(hx + hw - 78, top - 22, 60, 18, C["mid"]))
                o.append(mast(hx + 26, top - 4, 92))
            o.append(flag_uk(x + 28, 92) + flag_eu(x + hw + seam + 28, 92))
        o.append(crowd(x - 14, x + full / 2 - 40, n // 2, 30 + i) + crowd(x + full / 2 + 40, x + full + 14, n - n // 2, 60 + i))
    ground(o)
    return o, (gx, 250), [(i, GY - 36) for i in range(1)]


# ------------------------------------------------------------------ variant a
def variant_a():
    """Two mirrored streets; small building at the outer edge, the two towers side by side."""
    o = backdrop(W / 2, 250)
    L = [(150, 150, 3, 3, 1, 0, 30, 2), (336, 172, 12, 4, 5, 0, 22, 5), (544, 172, 22, 4, 10, 5, 21, 9)]
    R = [(150, 150, 3, 3, 1, 0, 30, 2), (336, 172, 12, 4, 6, 0, 22, 5), (544, 172, 22, 4, 16, 0, 21, 9)]
    for side, spec in (("L", L), ("R", R)):
        for i, (x, w, floors, cols, lit, uns, fh, n) in enumerate(spec):
            xx = x if side == "L" else W - x - w
            s, top = half(xx, w, floors, cols, lit, uns, fh)
            o.append(s + rect(xx + w / 2 - 16, GY - 30, 32, 30, C["deep"], 0.7))
            o.append(crowd(xx + 6, xx + w / 2 - 26, n // 2, 5 + i) + crowd(xx + w / 2 + 26, xx + w - 6, n - n // 2, 9 + i))
            if i == 2:
                o.append(mast(xx + 30, top - 4, 92) + (flag_uk if side == "L" else flag_eu)(xx + 32, 92))
    ground(o)
    return o, (W / 2, 250), []


# ------------------------------------------------------------------ variant c
def variant_c():
    """A single tower split down the middle; light spreads outward from the seam on each floor,
    the same on both halves low down and further on the EU half at the top."""
    o = backdrop(W / 2, 250)
    floors, cols, fh, hw, seam = 22, 10, 23, 250, 12
    h = floors * fh + 44
    top = GY - h
    for side in ("L", "R"):
        x0 = W / 2 - seam / 2 - hw if side == "L" else W / 2 + seam / 2
        o.append(rect(x0, top, hw, h, C["mid2"]) + rect(x0 - 2, top - 5, hw + 4, 6, C["sage"]))
        ww = (hw - 24) / (cols * 1.5 - 0.5)
        for f in range(floors):
            if f < 10:   lit, uns = 3, 0
            elif f < 16: lit, uns = (4, 0) if side == "L" else (5, 0)
            else:        lit, uns = ((4 if f % 2 else 5), 2) if side == "L" else (7, 0)
            y = GY - 34 - (f + 1) * fh
            for c in range(cols):       # c counts outward from the seam
                wx = x0 + 12 + (cols - 1 - c if side == "L" else c) * ww * 1.5
                if c < lit:
                    o.append(rect(wx, y + 5, ww, 13, C["paper"]))
                elif c < lit + uns:
                    o.append(rect(wx, y + 5, ww, 13, C["warm"]) + rect(wx, y + 5, ww, 5, C["deep"], 0.75))
                else:
                    o.append(rect(wx, y + 5, ww, 13, C["mint"], 0.1))
        o.append(mast(x0 + 30, top - 4, 62) + (flag_uk if side == "L" else flag_eu)(x0 + 32, 62))
    o.append(rect(W / 2 - 30, GY - 30, 60, 30, C["deep"], 0.7))
    o.append(crowd(300, 690, 8, 3) + crowd(766, 1156, 8, 4))
    ground(o)
    return o, (W / 2, 250), []

# ------------------------------------------------------------------ v3: flags in a friendly contest
BW, BH, NS = 300, 180, 100       # flat flag size (5:3, both flags) and number of vertical strips
SW = BW / NS


def flat_flags():
    """Both flags drawn flat at 300x180 in <defs>, plus one clip strip per fold.
    The Union Flag is built on a 50x30 grid and scaled uniformly, so its cross arms are equal."""
    blue, red, white = "#1d2f6f", "#c23b34", C["paper"]
    uk = (f'<clipPath id="uk5-s"><path d="M0,0 v30 h50 v-30 z"/></clipPath>'
          f'<clipPath id="uk5-t"><path d="M25,15 h25 v15 z v15 h-25 z h-25 v-15 z v-15 h25 z"/></clipPath>'
          f'<g id="uk-flat"><g transform="scale({BW/50})" clip-path="url(#uk5-s)">'
          f'<path d="M0,0 v30 h50 v-30 z" fill="{blue}"/>'
          f'<path d="M0,0 L50,30 M50,0 L0,30" stroke="{white}" stroke-width="6"/>'
          f'<path d="M0,0 L50,30 M50,0 L0,30" clip-path="url(#uk5-t)" stroke="{red}" stroke-width="4"/>'
          f'<path d="M25,0 v30 M0,15 h50" stroke="{white}" stroke-width="10"/>'
          f'<path d="M25,0 v30 M0,15 h50" stroke="{red}" stroke-width="6"/></g></g>')
    eu = [f'<g id="eu-flat">', rect(0, 0, BW, BH, "#24479c")]
    for k in range(12):
        a = k * math.pi / 6
        eu.append(star(BW / 2 + BH / 3 * math.sin(a), BH / 2 - BH / 3 * math.cos(a), 12.5))
    eu.append("</g>")
    strips = "".join(f'<clipPath id="strip{k}"><rect x="{k*SW:.2f}" y="-2" width="{SW+5:.2f}" height="{BH+4}"/></clipPath>' for k in range(NS))
    return uk + "".join(eu) + strips


def wavy(ref, x, y, w, amp0, amp1, waves, phase, free="right"):
    """A flag that ripples: vertical strips of the flat flag shifted along a sine wave,
    with flat screen-print shading in the folds. `free` is the end away from the hoist."""
    sc = w / BW
    out = []
    for k in range(NS):
        t = k / (NS - 1)
        u = t if free == "right" else 1 - t
        amp = amp0 + (amp1 - amp0) * u
        ang = phase + u * waves * 2 * math.pi
        dy = amp * math.sin(ang)
        v = math.cos(ang) * min(1, amp / max(amp1, amp0, 1) + 0.25)
        shade = ""
        if v < -0.55:
            shade = rect(k * SW, 0, SW + 5, BH, C["deep"], 0.34)
        elif v < -0.15:
            shade = rect(k * SW, 0, SW + 5, BH, C["deep"], 0.16)
        elif v > 0.6:
            shade = rect(k * SW, 0, SW + 5, BH, C["paper"], 0.16)
        out.append(f'<g transform="translate({x:.1f},{y+dy:.1f}) scale({sc:.4f})"><g clip-path="url(#strip{k})"><use href="#{ref}"/>{shade}</g></g>')
    return "".join(out)


def kite(ref, x, y, w):
    """A taut flag kite: the flat flag with two flat bands of shade and light where the
    sail bellies, and a fine paper edge. Kept flat so the flag's geometry stays exact."""
    sc = w / BW
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({sc:.4f})"><use href="#{ref}"/>'
            + rect(0, 0, BW * 0.2, BH, C["deep"], 0.2) + rect(BW * 0.2, 0, BW * 0.12, BH, C["deep"], 0.09)
            + rect(BW * 0.62, 0, BW * 0.14, BH, C["paper"], 0.13) + rect(BW * 0.9, 0, BW * 0.1, BH, C["deep"], 0.14)
            + f'<rect width="{BW}" height="{BH}" fill="none" stroke="{C["paper"]}" stroke-opacity="0.6" stroke-width="2.4"/></g>')


def pennant(ref, x, roof, sc=0.15):
    """A small flat flag on a short pole, so each building shows which side it is."""
    hgt = BH * sc
    return (f'<path d="M{x} {roof} V{roof-hgt-16:.1f}" stroke="{C["paper"]}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<use href="#{ref}" transform="translate({x+1.5},{roof-hgt-15:.1f}) scale({sc})"/>')


def wind(o, lines):
    for x, y, n, op in lines:
        d = f"M{x} {y} q14 -7 28 0 " + "t28 0 " * (n - 1)
        o.append(f'<path d="{d}" fill="none" stroke="{C["mint"]}" stroke-opacity="{op}" stroke-width="2.4" stroke-linecap="round"/>')


def tail(x, y, n, colour, drop=10):
    """A kite tail streaming down-wind (to the left) with small bows."""
    d = f"M{x} {y} q-12 {drop+10} -26 {drop} " + f"t-26 {drop} " * (n - 1)
    bows = ""
    for k in range(1, n + 1):
        bx, by = x - 26 * k, y + drop * k
        bows += f'<path d="M{bx} {by} l-8 -7 v14 Z M{bx} {by} l8 -7 v14 Z" fill="{colour}"/>'
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="3" stroke-linecap="round"/>' + bows


def block(x, w, floors, cols, n_lit, n_maybe=0, fh=20, base=34, inner="right", seed=0):
    """A building lit window by window from the ground up, so the lit share is exact.
    `n_maybe` further windows are a muted in-between state (the "not sure" answers).
    The part-filled row starts from the `inner` side. Returns svg, roof y, (top, bottom) of the maybe rows."""
    h = base + floors * fh + 10
    top = GY - h
    rr = random.Random(seed)
    o = [rect(x, top, w, h, C["mid2"])]
    mx = 11
    ww = (w - 2 * mx) / (cols * 1.5 - 0.5)
    wh = fh * 0.56
    span = [None, None]
    for f in range(floors):
        y = GY - base - (f + 1) * fh
        states = []
        for k in range(cols):
            idx = f * cols + k
            states.append("lit" if idx < n_lit else "maybe" if idx < n_lit + n_maybe else "dark")
        if states[0] == "lit" and states[-1] == "lit":
            o.append(rect(x, y, w, fh, C["sage"], 0.55))
        elif states[0] == "maybe" or (states[0] == "lit" and states[-1] == "maybe"):
            o.append(rect(x, y, w, fh, C["sage"], 0.2))
        elif states[0] == "lit":
            o.append(rect(x, y, w, fh, C["sage"], 0.24))
        else:
            o.append(rect(x, y, w, fh, C["deep"], 0.6))
        for k, st in enumerate(states):
            c = cols - 1 - k if inner == "right" else k
            wx = x + mx + c * ww * 1.5
            wy = y + (fh - wh) / 2
            if st == "lit":
                o.append(rect(wx, wy, ww, wh, C["paper"]))
                if rr.random() < 0.12:      # someone at a desk
                    o.append(rect(wx + ww * rr.choice([0.2, 0.55]), wy + wh * 0.4, ww * 0.16, wh * 0.6, C["mid"]))
            elif st == "maybe":             # checkerboard of half-lit windows: neither lit nor dark
                o.append(rect(wx, wy, ww, wh, C["paper"], 0.6) if (f + c) % 2 == 0 else rect(wx, wy, ww, wh, C["mint"], 0.3))
                span[0] = y if span[0] is None or y < span[0] else span[0]
                span[1] = y + fh if span[1] is None or y + fh > span[1] else span[1]
            else:
                o.append(rect(wx, wy, ww, wh, C["mint"], 0.1))
    o.append(rect(x - 2, top - 5, w + 4, 6, C["sage"]))
    return "".join(o), top, span


def not_sure_mark(x, y0, y1, side="left"):
    """The one terracotta mark: a bracket beside the in-between windows and a question mark."""
    d = -1 if side == "left" else 1
    return (f'<path d="M{x-d*7} {y0+3} H{x} V{y1-3} H{x-d*7}" fill="none" stroke="{C["warm"]}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="{x+d*20}" y="{(y0+y1)/2+13:.1f}" text-anchor="middle" font-size="38" font-weight="700" font-family="Georgia, serif" fill="{C["warm"]}">?</text>')


def scenery(o, far, moon=(150, 118)):
    """Faint blocks in both margins, a moon, flat clouds."""
    mx, my = moon
    o.append(f'<circle cx="{mx}" cy="{my}" r="34" fill="{C["mint"]}" opacity="0.32"/><circle cx="{mx+13}" cy="{my-9}" r="30" fill="{C["ground"]}" opacity="0.9"/>')
    for fx, fw, fh in far:
        for sx in (fx, W - fx - fw):
            o.append(rect(sx, GY - fh, fw, fh, C["mid"], 0.24))
            for r in range(int((fh - 30) / 30)):
                o.append(rect(sx + 10, GY - fh + 14 + r * 30, fw - 20, 10, C["mint"], 0.05))


def street_furniture(o, trees=(), lamps=()):
    for tx in trees:
        o.append(rect(tx - 2, GY - 26, 4, 26, C["sage"]) + f'<circle cx="{tx}" cy="{GY-38}" r="15" fill="{C["sage"]}"/>'
                 f'<circle cx="{tx-5}" cy="{GY-43}" r="6" fill="{C["mint"]}" opacity="0.5"/>')
    for lx in lamps:
        o.append(f'<path d="M{lx} {GY} V{GY-46} H{lx+10}" fill="none" stroke="{C["mint"]}" stroke-width="2.2" stroke-linecap="round"/>'
                 f'<circle cx="{lx+11}" cy="{GY-43}" r="3.4" fill="{C["paper"]}"/>')


def aerial(x, roof):
    return (f'<path d="M{x} {roof} V{roof-34} M{x-8} {roof-26} H{x+8} M{x-5} {roof-18} H{x+5}" stroke="{C["mint"]}" stroke-width="2" fill="none" stroke-linecap="round"/>')


def variant_3a():
    """The rising street of twins, UK always the left twin. The flags are two kites flown from
    the tower roofs, jostling in the same wind; the EU kite flies higher, as its tower is lit higher."""
    seam = 8
    # (left edge, half width, floors, cols, UK lit, UK maybe, EU lit, floor height, people)
    spec = [(330, 70, 3, 2, 2, 0, 2, 28, 4),          # 10-49:   6 windows each, 2 lit (30% / 29%)
            (538, 104, 12, 3, 15, 0, 17, 20, 9),      # 50-249: 36 windows, 15 (about 41%) and 17 (46%)
            (814, 150, 22, 4, 40, 20, 62, 19, 18)]    # 250+:   88 windows, 40 (45%) + 20 not sure (23%), 62 (71%)
    o = backdrop(W / 2, 270)
    scenery(o, [(40, 64, 110), (112, 70, 190), (190, 60, 140), (252, 66, 250)])
    for cx, cy, cw in [(236, 196, 120), (1010, 88, 150), (1060, 110, 90), (1250, 190, 120)]:
        o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="14" rx="7" fill="{C["mint"]}" opacity="0.15"/>')
    wind(o, [(96, 300, 4, 0.26), (150, 420, 3, 0.2), (250, 96, 3, 0.22), (800, 120, 4, 0.26), (1190, 300, 3, 0.2), (930, 176, 2, 0.2)])
    roofs = {}
    for i, (x, hw, floors, cols, ukl, ukm, eul, fh, n) in enumerate(spec):
        l, top, span = block(x, hw, floors, cols, ukl, ukm, fh, inner="right", seed=i)
        r, _, _ = block(x + hw + seam, hw, floors, cols, eul, 0, fh, inner="left", seed=10 + i)
        o.append(rect(x + hw, top, seam, GY - top, C["deep"]))
        o.append(l + r)
        full = 2 * hw + seam
        roofs[i] = (x, hw, top, span)
        if i:
            o.append(rect(x + full / 2 - 26, GY - 30, 52, 30, C["deep"], 0.7) + rect(x + full / 2 - 34, GY - 36, 68, 6, C["mint"]))
        else:
            o.append(rect(x + hw - 22, GY - 28, 16, 28, C["deep"], 0.7) + rect(x + hw + seam + 6, GY - 28, 16, 28, C["deep"], 0.7))
            for hx in (x, x + hw + seam):
                for k in range(6):
                    o.append(rect(hx - 3 + k * (hw + 6) / 6, GY - 38, (hw + 6) / 6, 10, C["paper"] if k % 2 == 0 else C["sage"]))
        if i < 2:       # the same small flag on each twin
            o.append(pennant("uk-flat", x + 12, top - 5) + pennant("eu-flat", x + hw + seam + 12, top - 5))
        if i == 1:
            o.append(rect(x + hw - 40, top - 20, 28, 16, C["mid"]) + rect(x + full - 44, top - 20, 30, 16, C["mid"]))
            o.append(aerial(x + hw - 14, top - 5) + aerial(x + full - 10, top - 5))
        if i == 2:
            o.append(rect(x + hw - 62, top - 22, 48, 18, C["mid"]) + rect(x + hw + seam + hw - 70, top - 16, 56, 12, C["mid"]))
            o.append(aerial(x + full - 22, top - 16))
        o.append(crowd(x - 10, x + full / 2 - 38, n // 2, 30 + i) + crowd(x + full / 2 + 38, x + full + 10, n - n // 2, 60 + i))
    street_furniture(o, trees=(292, 508, 1160), lamps=(488, 770, 1136))
    # the kite flyers on the two tower roofs, their lines, and the kites
    tx, thw, ttop, span = roofs[2]
    o.append(not_sure_mark(tx - 12, span[0], span[1], "left"))
    uk_hand, eu_hand = (tx + 44, ttop - 27), (tx + thw + seam + 44, ttop - 27)
    KW, KH = 204, 204 * BH / BW
    uk_c, eu_c = (446, 268), (668, 152)
    for (hx, hy), (kx, ky), sag in ((uk_hand, uk_c, 40), (eu_hand, eu_c, 24)):
        ax, ay = kx + 34, ky + 30
        o.append(f'<path d="M{hx} {hy} Q{(hx+ax)/2} {(hy+ay)/2+sag} {ax} {ay}" fill="none" stroke="{C["paper"]}" stroke-opacity="0.85" stroke-width="1.8"/>')
        o.append(person(hx - 8, ttop - 5, 1.35, C["paper"]))
        o.append(f'<path d="M{hx-6} {ttop-22} L{hx} {hy}" stroke="{C["paper"]}" stroke-width="3" stroke-linecap="round"/>')
    for ref, (kx, ky), rot, ph in (("uk-flat", uk_c, -9, 0.4), ("eu-flat", eu_c, 7, 2.2)):
        o.append(f'<g transform="rotate({rot} {kx} {ky})">'
                 + tail(kx - KW / 2 + 6, ky + KH / 2 - 8, 4, C["paper"]) + tail(kx - KW / 2 + 6, ky - KH / 2 + 20, 3, C["mint"], 13)
                 + kite(ref, kx - KW / 2, ky - KH / 2, KW) + '</g>')
    ground(o)
    return o, (W / 2, 270), []


def variant_3b():
    """Two streets face each other across the water, UK on the left; two flags of the same size
    billow toward each other from the towers and almost touch above the water."""
    o = backdrop(W / 2, 250)
    scenery(o, [(40, 64, 120), (112, 70, 210), (190, 60, 150), (252, 66, 270)])
    #      x, w, floors, cols, lit, maybe, floor height, people
    L = [(336, 92, 3, 2, 2, 0, 26, 2), (436, 104, 12, 3, 15, 0, 17, 3), (548, 130, 22, 4, 40, 20, 16, 5)]
    R = [(336, 92, 3, 2, 2, 0, 26, 2), (436, 104, 12, 3, 17, 0, 17, 3), (548, 130, 22, 4, 62, 0, 16, 5)]
    wind(o, [(110, 300, 4, 0.26), (200, 90, 3, 0.2), (1180, 110, 4, 0.26), (1260, 320, 3, 0.2), (660, 56, 4, 0.2)])
    FWB = 160
    FHB = FWB * BH / BW
    for side, spec in (("L", L), ("R", R)):
        ref = "uk-flat" if side == "L" else "eu-flat"
        for i, (x, w, floors, cols, lit, mb, fh, n) in enumerate(spec):
            xx = x if side == "L" else W - x - w
            s_, top, span = block(xx, w, floors, cols, lit, mb, fh, inner="right" if side == "L" else "left", seed=i if side == "L" else 10 + i)
            o.append(s_ + rect(xx + w / 2 - 14, GY - 30, 28, 30, C["deep"], 0.7))
            o.append(crowd(xx + 6, xx + w / 2 - 24, n // 2, 5 + i) + crowd(xx + w / 2 + 24, xx + w - 6, n - n // 2, 9 + i))
            if i < 2:
                o.append(pennant(ref, xx + 14 if side == "L" else xx + w - 60, top - 5))
            else:
                mx = xx + 12 if side == "L" else xx + w - 12
                o.append(f'<path d="M{mx} {top-4} V98" stroke="{C["paper"]}" stroke-width="3.6" stroke-linecap="round"/><circle cx="{mx}" cy="94" r="5" fill="{C["paper"]}"/>')
                if side == "L":
                    o.append(wavy(ref, mx + 2, 108, FWB, 0, 11, 1.5, 0.3, "right"))
                    o.append(not_sure_mark(xx + w + 12, span[0], span[1], "right"))
                else:
                    o.append(wavy(ref, mx - 2 - FWB, 108, FWB, 0, 11, 1.5, 1.4, "left"))
    street_furniture(o, trees=(300, W - 300), lamps=(316, W - 328))
    ground(o)
    wl, wr = 684, W - 684
    o.append(f'<path d="M{wl} {GY} H{wr} L{wr+70} {H} H{wl-70} Z" fill="{C["deep"]}"/>')
    for k, y in enumerate([GY + 22, GY + 50, GY + 82, GY + 112]):
        x0 = wl - (y - GY) * 0.55 + 12
        nseg = int((W - 2 * x0) / 28)
        o.append(f'<path d="M{x0:.1f} {y} q7 -5 14 0 ' + 't14 0 ' * (nseg * 2 - 1) + f'" fill="none" stroke="{C["mint"]}" stroke-opacity="{0.45-k*0.07:.2f}" stroke-width="1.8"/>')
    cx, by = W / 2, GY + 74
    o.append(f'<path d="M{cx-30} {by-12} H{cx+30} L{cx+22} {by} H{cx-22} Z" fill="{C["paper"]}"/>' + rect(cx - 13, by - 23, 24, 11, C["paper"])
             + rect(cx - 9, by - 20, 4, 4, C["mid"]) + rect(cx - 2, by - 20, 4, 4, C["mid"]) + rect(cx + 5, by - 20, 4, 4, C["mid"]))
    return o, (W / 2, 250), []


# ------------------------------------------------------------------ v4: metaphors, not buildings
def sparkle(cx, cy, r, fill, op=1.0):
    """A four-point spark of light."""
    k = r * 0.22
    return (f'<path d="M{cx} {cy-r} L{cx+k:.1f} {cy-k:.1f} L{cx+r} {cy} L{cx+k:.1f} {cy+k:.1f} L{cx} {cy+r} L{cx-k:.1f} {cy+k:.1f} '
            f'L{cx-r} {cy} L{cx-k:.1f} {cy-k:.1f} Z" fill="{fill}" opacity="{op}"/>')


def fog(o, bars):
    for x, y, w, h, fill, op in bars:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" opacity="{op}"/>')


def wave_band(y, fill, op, amp=6, wl=56, shift=0):
    d = f"M{-wl+shift} {y} " + f"q{wl/4} {-amp} {wl/2} 0 t{wl/2} 0 " * int(W / wl + 3) + f"V{H} H{-wl} Z"
    return f'<path d="{d}" fill="{fill}" opacity="{op}"/>'


def boat(o, cx, wy, s, ref, crew=1):
    """A sailing boat heading right. Its mainsail is the flag (flat, so the flag stays exact)."""
    deck = wy - 15 * s
    top = deck - 150 * s
    # wake
    for k in range(3):
        o.append(f'<path d="M{cx-150*s-k*34*s:.1f} {wy+4+k*5*s:.1f} q{9*s:.1f} {-5*s:.1f} {18*s:.1f} 0 t{18*s:.1f} 0" fill="none" stroke="{C["mint"]}" stroke-opacity="{0.6-k*0.15:.2f}" stroke-width="{max(1.6, 1.4*s):.1f}" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx-140*s:.1f} {deck:.1f} H{cx+96*s:.1f} Q{cx+70*s:.1f} {wy+9*s:.1f} {cx+44*s:.1f} {wy+10*s:.1f} H{cx-118*s:.1f} Z" fill="{C["paper"]}"/>')
    o.append(f'<path d="M{cx-136*s:.1f} {deck+7*s:.1f} H{cx+86*s:.1f}" stroke="{C["sage"]}" stroke-width="{3.2*s:.1f}"/>')
    o.append(f'<path d="M{cx:.1f} {deck:.1f} V{top:.1f}" stroke="{C["paper"]}" stroke-width="{max(2.4, 2.6*s):.1f}" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx+5*s:.1f} {top+10*s:.1f} L{cx+84*s:.1f} {deck-7*s:.1f} H{cx+5*s:.1f} Z" fill="{C["mint"]}"/>')                 # jib
    o.append(f'<path d="M{cx+5*s:.1f} {top+10*s:.1f} L{cx+38*s:.1f} {deck-7*s:.1f} H{cx+5*s:.1f} Z" fill="{C["paper"]}" opacity="0.55"/>')
    sw = 130 * s
    sy = top + 14 * s
    o.append(kite(ref, cx - 4 * s - sw, sy, sw))                                                                                        # the flag mainsail
    for yy in (sy, sy + sw * BH / BW):                                                                                                  # yard and boom
        o.append(f'<path d="M{cx-8*s-sw:.1f} {yy:.1f} H{cx:.1f}" stroke="{C["paper"]}" stroke-width="{max(2, 2*s):.1f}" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx-4*s-sw:.1f} {sy+sw*BH/BW:.1f} L{cx-132*s:.1f} {deck:.1f}" stroke="{C["paper"]}" stroke-opacity="0.7" stroke-width="{max(1.2, 0.9*s):.1f}"/>')
    o.append(f'<path d="M{cx:.1f} {top:.1f} l{22*s:.1f} {5*s:.1f} l{-22*s:.1f} {5*s:.1f} Z" fill="{C["mint"]}"/>')
    for k in range(crew):
        o.append(person(cx - 126 * s + 26 + k * 17, deck, 1.05 if s < 1.2 else 1.25, C["paper"]))
    # water lapping at the hull
    o.append(f'<path d="M{cx-150*s:.1f} {wy+9*s:.1f} ' + f'q{8*s:.1f} {-5*s:.1f} {16*s:.1f} 0 t{16*s:.1f} 0 ' * 8 + f'" fill="none" stroke="{C["mint"]}" stroke-opacity="0.55" stroke-width="{max(1.6, 1.3*s):.1f}"/>')


def variant_4a():
    """Regatta. Two dinghies sail neck and neck; of the two big ships, one is clear ahead
    and the other is half inside a fog bank, so its place in the race is hard to read."""
    gx, gy = W / 2, 250
    o = backdrop(gx, gy)
    o.append(f'<circle cx="238" cy="118" r="34" fill="{C["mint"]}" opacity="0.3"/><circle cx="251" cy="109" r="30" fill="{C["ground"]}" opacity="0.92"/>')
    fog(o, [(1010, 96, 170, 14, C["mint"], 0.15), (1070, 118, 96, 14, C["mint"], 0.15), (420, 84, 120, 14, C["mint"], 0.13)])
    wind(o, [(120, 250, 4, 0.24), (1180, 210, 4, 0.24), (690, 110, 3, 0.2), (1240, 330, 3, 0.18)])
    # far shore, then the sea in flat bands
    o.append(rect(0, 376, W, H - 376, C["mid2"], 0.55))
    o.append(f'<path d="M0 376 H{W}" stroke="{C["mint"]}" stroke-opacity="0.35" stroke-width="2"/>')
    o.append(wave_band(434, C["mid2"], 0.75, 5, 64))
    boat(o, 530, 420, 1.45, "uk-flat", crew=5)     # the big UK ship
    boat(o, 990, 420, 1.45, "eu-flat", crew=5)     # the big EU ship, ahead
    # a fog bank across the UK ship's bow: how far behind it really is cannot be read off.
    # One terracotta lantern glows where the bow should be.
    fog(o, [(640, 176, 110, 18, C["mint"], 0.45), (600, 202, 160, 22, C["paper"], 0.6), (626, 232, 144, 24, C["mint"], 0.72),
            (584, 264, 186, 26, C["paper"], 0.72), (612, 298, 160, 26, C["mint"], 0.8), (572, 332, 200, 28, C["paper"], 0.78),
            (604, 368, 170, 28, C["mint"], 0.86), (566, 402, 206, 28, C["paper"], 0.84), (598, 436, 160, 22, C["mint"], 0.8),
            (520, 318, 70, 16, C["mint"], 0.4), (500, 386, 80, 16, C["mint"], 0.4)])
    o.append(f'<circle cx="672" cy="397" r="30" fill="{C["warm"]}" opacity="0.22"/><circle cx="672" cy="397" r="17" fill="{C["warm"]}" opacity="0.35"/><circle cx="672" cy="397" r="8.5" fill="{C["warm"]}"/>')
    o.append(wave_band(506, "#1b5a4d", 1, 6, 72, 20))
    boat(o, 728, 574, 0.72, "uk-flat", crew=1)     # the two dinghies, level
    o.append(wave_band(626, C["ground"], 1, 6, 80, 40))
    boat(o, 728, 716, 0.72, "eu-flat", crew=1)
    o.append(wave_band(748, C["deep"], 1, 7, 92, 10))
    bx = 728 + 96 * 0.72 + 10                      # a fine dotted line across both bows: level
    o.append(f'<path d="M{bx:.0f} 520 V770" stroke="{C["paper"]}" stroke-opacity="0.55" stroke-width="2" stroke-dasharray="2 8" stroke-linecap="round"/>')
    for x, y, n, op in [(120, 560, 3, 0.3), (1080, 580, 3, 0.3), (300, 680, 4, 0.26), (1120, 690, 3, 0.26), (480, 780, 4, 0.22), (980, 786, 4, 0.22), (150, 470, 2, 0.3), (1260, 480, 3, 0.3)]:
        wind(o, [(x, y, n, op)])
    return o, (gx, gy), []


def doll(o, cx, base, h, ref, lid=0, tilt=0):
    """A nesting doll: paper body, mint scarf, the flag as a round medallion.
    `lid` lifts the top half by that many pixels (an opened doll)."""
    def sil(dy=0):
        b = base + dy
        return (f"M{cx-0.21*h:.1f} {b:.1f} C{cx-0.36*h:.1f} {b-0.22*h:.1f} {cx-0.31*h:.1f} {b-0.6*h:.1f} {cx-0.16*h:.1f} {b-0.67*h:.1f} "
                f"C{cx-0.27*h:.1f} {b-0.76*h:.1f} {cx-0.2*h:.1f} {b-h:.1f} {cx:.1f} {b-h:.1f} "
                f"C{cx+0.2*h:.1f} {b-h:.1f} {cx+0.27*h:.1f} {b-0.76*h:.1f} {cx+0.16*h:.1f} {b-0.67*h:.1f} "
                f"C{cx+0.31*h:.1f} {b-0.6*h:.1f} {cx+0.36*h:.1f} {b-0.22*h:.1f} {cx+0.21*h:.1f} {b:.1f} Z")
    uid = f"d{int(cx)}{int(h)}"
    cut = base - 0.5 * h
    o.append(f'<clipPath id="{uid}b"><rect x="{cx-h}" y="{cut:.1f}" width="{2*h}" height="{h}"/></clipPath>'
             f'<clipPath id="{uid}t"><rect x="{cx-h}" y="{base-2*h:.1f}" width="{2*h}" height="{1.5*h:.1f}"/></clipPath>'
             f'<clipPath id="{uid}m"><circle cx="{cx:.1f}" cy="{base-0.26*h:.1f}" r="{0.15*h:.1f}"/></clipPath>')
    # bottom half with the medallion
    o.append(f'<g clip-path="url(#{uid}b)"><path d="{sil()}" fill="{C["paper"]}"/>'
             f'<path d="{sil()}" fill="{C["sage"]}" opacity="0.28" transform="translate({0.2*h:.1f},0)" clip-path="url(#{uid}b)"/></g>')
    r = 0.15 * h
    sc = 2 * r * 1.02 / BH
    o.append(f'<circle cx="{cx:.1f}" cy="{base-0.26*h:.1f}" r="{r+0.022*h:.1f}" fill="{C["mid"]}"/>'
             f'<g clip-path="url(#{uid}m)"><use href="#{ref}" transform="translate({cx-BW*sc/2:.1f},{base-0.26*h-BH*sc/2:.1f}) scale({sc:.4f})"/></g>')
    if lid:   # light inside the opened doll
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cut:.1f}" rx="{0.3*h:.1f}" ry="{0.045*h:.1f}" fill="{C["mid"]}"/>')
        o.append(f'<path d="M{cx-0.27*h:.1f} {cut:.1f} L{cx-0.5*h:.1f} {cut-lid-0.2*h:.1f} H{cx+0.5*h:.1f} L{cx+0.27*h:.1f} {cut:.1f} Z" fill="{C["paper"]}" opacity="0.2"/>')
    # top half: head, face, scarf
    g = f'<g transform="translate(0,{-lid}) rotate({tilt} {cx+0.3*h:.1f} {cut:.1f})" clip-path="url(#{uid}t)">'
    g += f'<path d="{sil()}" fill="{C["paper"]}"/>'
    g += f'<path d="M{cx-0.3*h:.1f} {cut-0.02*h:.1f} Q{cx:.1f} {cut-0.12*h:.1f} {cx+0.3*h:.1f} {cut-0.02*h:.1f} V{cut:.1f} H{cx-0.3*h:.1f} Z" fill="{C["mint"]}"/>'
    g += f'<circle cx="{cx:.1f}" cy="{base-0.8*h:.1f}" r="{0.13*h:.1f}" fill="{C["mid"]}"/>'
    g += f'<circle cx="{cx-0.05*h:.1f}" cy="{base-0.81*h:.1f}" r="{max(1.6, 0.016*h):.1f}" fill="{C["paper"]}"/><circle cx="{cx+0.05*h:.1f}" cy="{base-0.81*h:.1f}" r="{max(1.6, 0.016*h):.1f}" fill="{C["paper"]}"/>'
    g += f'<path d="M{cx-0.04*h:.1f} {base-0.755*h:.1f} Q{cx:.1f} {base-0.73*h:.1f} {cx+0.04*h:.1f} {base-0.755*h:.1f}" fill="none" stroke="{C["paper"]}" stroke-width="{max(1.4, 0.012*h):.1f}" stroke-linecap="round"/>'
    g += f'<path d="M{cx-0.19*h:.1f} {base-0.66*h:.1f} Q{cx:.1f} {base-0.6*h:.1f} {cx+0.19*h:.1f} {base-0.66*h:.1f} L{cx+0.17*h:.1f} {base-0.61*h:.1f} Q{cx:.1f} {base-0.55*h:.1f} {cx-0.17*h:.1f} {base-0.61*h:.1f} Z" fill="{C["mint"]}"/>'
    o.append(g + '</g>')


def variant_4b():
    """Nesting dolls. The small dolls on each side match and each holds a spark; the biggest
    EU doll is open and full of light, the biggest UK doll is shut with a cloud over its head."""
    gx, gy = W / 2, 300
    o = backdrop(gx, gy)
    base = 668
    o.append(rect(0, base, W, H - base, C["deep"], 0.6))
    o.append(f'<path d="M70 {base} H{W-70}" stroke="{C["mint"]}" stroke-opacity="0.6" stroke-width="2.5"/>')
    o.append(rect(70, base + 34, W - 140, 60, "url(#hatch)", 0.08))
    sizes = [(330, 92), (410, 150)]          # (centre x on the UK side, height); the EU side mirrors
    for i, (cx, h) in enumerate(sizes):
        for side, ref in (("L", "uk-flat"), ("R", "eu-flat")):
            x = cx if side == "L" else W - cx
            o.append(f'<ellipse cx="{x}" cy="{base+4}" rx="{0.3*h:.1f}" ry="6" fill="{C["deep"]}" opacity="0.6"/>')
            if i < 2:
                doll(o, x, base, h, ref)
                for k in range(i + 1):          # the same sparks over the matching dolls
                    o.append(sparkle(x - 12 * i + k * 26, base - h - 26 - (k % 2) * 14, 10 + 2 * i, C["paper"]))
    # the big UK doll: shut, with a cloud over its head and the one terracotta mark
    doll(o, 590, base, 372, "uk-flat")
    fog(o, [(540, 246, 190, 30, C["mint"], 0.94), (580, 280, 180, 30, C["paper"], 0.92), (520, 312, 170, 28, C["mint"], 0.92), (610, 222, 110, 26, C["paper"], 0.9)])
    o.append(f'<text x="560" y="214" text-anchor="middle" font-size="54" font-weight="700" font-family="Georgia, serif" fill="{C["warm"]}">?</text>')
    for sx, sy, r in [(700, 250, 10), (742, 300, 8)]:
        o.append(sparkle(sx, sy, r, C["paper"], 0.9))
    # the big EU doll: open, light and sparks pouring out
    doll(o, W - 590, base, 372, "eu-flat", lid=70, tilt=9)
    for sx, sy, r in [(770, 330, 12), (800, 262, 18), (846, 300, 10), (880, 236, 14), (760, 214, 9), (838, 190, 22), (900, 304, 9), (792, 150, 11), (886, 150, 13), (744, 280, 7), (850, 110, 8)]:
        o.append(sparkle(sx, sy, r, C["paper"]))
    o.append(f'<circle cx="150" cy="130" r="34" fill="{C["mint"]}" opacity="0.26"/><circle cx="163" cy="121" r="30" fill="{C["ground"]}" opacity="0.92"/>')
    return o, (gx, gy), []


def variant_4c():
    """Constellations. Two stargazers on facing shores; the Union Flag's crosses and the ring of
    twelve stars are drawn in the sky. The small stars are alike; a cloud hides the UK's brightest."""
    gx, gy = W / 2, 300
    o = backdrop(gx, gy)
    rr = random.Random(5)
    for _ in range(70):
        o.append(f'<circle cx="{rr.uniform(30, W-30):.0f}" cy="{rr.uniform(30, 520):.0f}" r="{rr.choice([1.2, 1.6, 2.2]):.1f}" fill="{C["mint"]}" opacity="{rr.uniform(0.2, 0.55):.2f}"/>')
    # UK: the flag's geometry as a constellation
    ux, uy, uw, uh = 344, 150, 320, 192
    P = lambda a, b: (ux + a * uw, uy + b * uh)
    lines = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0)), ((0, 0), (1, 1)), ((1, 0), (0, 1)), ((.5, 0), (.5, 1)), ((0, .5), (1, .5))]
    for a, b in lines:
        (x1, y1), (x2, y2) = P(*a), P(*b)
        o.append(f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{C["mint"]}" stroke-opacity="0.6" stroke-width="1.8" stroke-dasharray="2 7" stroke-linecap="round"/>')
    small_uk = [(0, 1), (.5, 1), (1, 1), (0, .5), (1, .5), (.25, .75), (.75, .75), (.25, .25), (.75, .25)]
    big_uk = [(0, 0), (.5, 0), (1, 0), (.5, .5)]
    for a, b in small_uk:
        x, y = P(a, b); o.append(sparkle(x, y, 9, C["paper"]))
    for a, b in big_uk:
        x, y = P(a, b); o.append(sparkle(x, y, 24, C["paper"], 0.5))
    fog(o, [(300, 122, 260, 30, C["mint"], 0.93), (372, 154, 330, 32, C["paper"], 0.9), (318, 190, 250, 28, C["mint"], 0.9), (430, 222, 200, 26, C["paper"], 0.86), (560, 126, 150, 24, C["mint"], 0.8)])
    o.append(f'<text x="676" y="118" text-anchor="middle" font-size="50" font-weight="700" font-family="Georgia, serif" fill="{C["warm"]}">?</text>')
    # EU: the ring of twelve
    ex, ey, er = 952, 246, 112
    o.append(f'<circle cx="{ex}" cy="{ey}" r="{er}" fill="none" stroke="{C["mint"]}" stroke-opacity="0.6" stroke-width="1.8" stroke-dasharray="2 7" stroke-linecap="round"/>')
    for k in range(12):
        a = k * math.pi / 6
        x, y = ex + er * math.sin(a), ey - er * math.cos(a)
        if k in (11, 0, 1, 2):
            o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="{C["paper"]}" opacity="0.12"/>' + sparkle(round(x), round(y), 24, C["paper"]))
        else:
            o.append(sparkle(round(x), round(y), 9, C["paper"]))
    # two shores, water between, a stargazer and a small flag on each
    o.append(wave_band(690, C["deep"], 1, 5, 70))
    for side in ("L", "R"):
        m = (lambda x: x) if side == "L" else (lambda x: W - x)
        o.append(f'<path d="M{m(0)} {H} V640 Q{m(300)} 560 {m(560)} 640 Q{m(640)} 668 {m(676)} {H} Z" fill="{C["mid2"]}"/>')
        o.append(f'<path d="M{m(0)} 640 Q{m(300)} 560 {m(560)} 640 Q{m(640)} 668 {m(676)} {H}" fill="none" stroke="{C["sage"]}" stroke-width="3"/>')
        px = m(470)
        o.append(person(px, 618, 2.0, C["paper"]))
        tx, d = m(505), (1 if side == "L" else -1)
        o.append(f'<path d="M{tx} 618 L{tx-d*10} 588 L{tx+d*10} 618 M{tx-d*10} 588 L{tx-d*18} 618" stroke="{C["mint"]}" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M{tx-d*26} 596 L{tx+d*22} 566" stroke="{C["paper"]}" stroke-width="9" stroke-linecap="round"/>')
        fx = m(400) if side == "L" else m(400) - 46
        o.append(pennant("uk-flat" if side == "L" else "eu-flat", fx if side == "L" else m(400), 604, 0.15))
    for k, y in enumerate([720, 750, 784]):
        o.append(f'<path d="M{640-k*10} {y} ' + 'q7 -5 14 0 t14 0 ' * (6 + k) + f'" fill="none" stroke="{C["mint"]}" stroke-opacity="{0.4-k*0.08:.2f}" stroke-width="1.8"/>')
    return o, (gx, gy), []


def build(variant, stem):
    o, (gx, gy), _ = {"a": variant_a, "b": variant_b, "c": variant_c, "3a": variant_3a, "3b": variant_3b, "4a": variant_4a, "4b": variant_4b, "4c": variant_4c}[variant]()
    defs = f'''<defs>
<linearGradient id="bg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="500" y2="{H}">
<stop offset="0" stop-color="{C["ground"]}"/><stop offset="1" stop-color="{C["deep"]}"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="{gx}" cy="{gy}" r="760">
<stop offset="0" stop-color="{C["sage"]}" stop-opacity="0.42"/><stop offset="0.55" stop-color="{C["sage"]}" stop-opacity="0.08"/>
<stop offset="1" stop-color="{C["sage"]}" stop-opacity="0"/></radialGradient>
<pattern id="hatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V12" stroke="{C["mint"]}" stroke-width="2"/></pattern>
<clipPath id="sky"><rect width="{W}" height="{GY}"/></clipPath>
<clipPath id="below0"><rect y="{GY-36}" width="{W}" height="40"/></clipPath>
<clipPath id="uk-s"><path d="M0,0 v30 h60 v-30 z"/></clipPath>
<clipPath id="uk-t"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath>
{flat_flags()}
<filter id="grain" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4" stitchTiles="stitch"/>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.5 -0.6"/></filter>
</defs>'''
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n{defs}\n'
           + "\n".join(o) + f'\n<rect width="{W}" height="{H}" filter="url(#grain)" opacity="0.16"/>\n</svg>\n')
    out = ROOT / f"charts/{stem}.svg"
    out.write_text(svg)
    print("wrote", out)
    chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if chrome.exists():
        png = ROOT / f"charts/{stem}.png"
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "wrap.html"
            page.write_text(f'<html><body style="margin:0;overflow:hidden"><img src="{out.as_uri()}" style="display:block"></body></html>')
            subprocess.run([str(chrome), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            f"--window-size={W},{H}", f"--screenshot={png}", page.as_uri()], check=True, capture_output=True)
        print("wrote", png)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        v = sys.argv[1]
        build(v, f"cover_concept_v{v}" if v[0] in "34" else f"cover_concept_v2{v}")
    else:
        build(CHOSEN, "cover_concept")
