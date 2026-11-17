"""BRB mascot: a round kek batik slice character, plus a sticker set of poses."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
_argv = sys.argv
sys.argv = [sys.argv[0], os.path.join(HERE, "pack_unused")]
G = {"__name__": "pkg", "__file__": os.path.join(HERE, "packaging.py")}
exec(open(os.path.join(HERE, "packaging.py")).read(), G)
sys.argv = _argv
globals().update({k: v for k, v in G.items() if not k.startswith("__")})

PINK = "#E8938F"
TAN = "#D9A866"
DARK = "#2E1A10"

def P(x, y):
    return f"{x:.1f},{y:.1f}"

def limb(x1, y1, x2, y2, w, col=BROWN):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round"/>'

def dstroke(d, w, outer=BROWN, inner=LIGHT):
    return (f'<path d="{d}" fill="none" stroke="{outer}" stroke-width="{w*2.2:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{inner}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

def sparkle(x, y, r, col=TAN):
    k = r * 0.28
    return f'<path d="M{x},{y-r} Q{x+k},{y-k} {x+r},{y} Q{x+k},{y+k} {x},{y+r} Q{x-k},{y+k} {x-r},{y} Q{x-k},{y-k} {x},{y-r} Z" fill="{col}"/>'

def heart(x, y, k, col=PINK):
    return (f'<path d="M{x},{y+18*k} C{x-30*k},{y-2*k} {x-22*k},{y-26*k} {x},{y-12*k} '
            f'C{x+22*k},{y-26*k} {x+30*k},{y-2*k} {x},{y+18*k} Z" fill="{col}" stroke="{BROWN}" stroke-width="{2.2*k:.1f}"/>')

def bubble(x, y, text, size, tail="left", font="dmsansbold"):
    tw = width(font, text, size)
    w, h = tw + size * 1.3, size * 1.75
    bx, by = x - w / 2, y - h / 2
    tx = bx + w * (0.25 if tail == "left" else 0.75)
    td = -size * 0.35 if tail == "left" else size * 0.35
    return (f'<rect x="{bx:.1f}" y="{by:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{BROWN}"/>'
            f'<path d="M{tx-size*0.3:.1f},{by+h-1:.1f} L{tx+td:.1f},{by+h+size*0.55:.1f} L{tx+size*0.3:.1f},{by+h-1:.1f} Z" fill="{BROWN}"/>'
            + t(font, text, size, x, y + size * 0.36, LIGHT, anchor="middle"))

# ---------- face parts ----------
def eye(x, y, s, look=(0, 0.25)):
    rx, ry = s * 0.085, s * 0.1
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{LIGHT}" stroke="{BROWN}" stroke-width="{s*0.022:.1f}"/>'
            f'<circle cx="{x+look[0]*rx:.1f}" cy="{y+look[1]*ry:.1f}" r="{s*0.052:.1f}" fill="{DARK}"/>'
            f'<circle cx="{x+look[0]*rx-s*0.018:.1f}" cy="{y+look[1]*ry-s*0.022:.1f}" r="{s*0.016:.1f}" fill="#FFFFFF"/>')

def closed_eye(x, y, s, happy=True):
    r = s * 0.065
    d = (f"M{x-r:.1f},{y+r*0.3:.1f} Q{x:.1f},{y-r*1.1:.1f} {x+r:.1f},{y+r*0.3:.1f}" if happy
         else f"M{x-r:.1f},{y-r*0.1:.1f} Q{x:.1f},{y+r*0.9:.1f} {x+r:.1f},{y-r*0.1:.1f}")
    return dstroke(d, s * 0.03)

def heart_eye(x, y, s):
    return heart(x, y + s * 0.01, s * 0.0042, PINK)

def mouth(cx, y, s, kind="smile"):
    if kind == "smile":
        r = s * 0.07
        return dstroke(f"M{cx-r:.1f},{y:.1f} Q{cx:.1f},{y+r*1.2:.1f} {cx+r:.1f},{y:.1f}", s * 0.028)
    if kind == "open":
        r = s * 0.085
        d = f"M{cx-r:.1f},{y-r*0.15:.1f} L{cx+r:.1f},{y-r*0.15:.1f} Q{cx+r:.1f},{y+r*1.25:.1f} {cx:.1f},{y+r*1.25:.1f} Q{cx-r:.1f},{y+r*1.25:.1f} {cx-r:.1f},{y-r*0.15:.1f} Z"
        return (f'<path d="{d}" fill="{DARK}" stroke="{LIGHT}" stroke-width="{s*0.02:.1f}" stroke-linejoin="round"/>'
                f'<ellipse cx="{cx:.1f}" cy="{y+r*0.85:.1f}" rx="{r*0.5:.1f}" ry="{r*0.32:.1f}" fill="{PINK}"/>')
    if kind == "o":
        return f'<ellipse cx="{cx:.1f}" cy="{y+s*0.02:.1f}" rx="{s*0.035:.1f}" ry="{s*0.045:.1f}" fill="{DARK}" stroke="{LIGHT}" stroke-width="{s*0.02:.1f}"/>'
    if kind == "wobble":
        r = s * 0.07
        return dstroke(f"M{cx-r:.1f},{y+s*0.02:.1f} q{r/2:.1f},{-r*0.5:.1f} {r:.1f},0 t{r:.1f},0", s * 0.025)
    return ""

def face(cx, cy, s, eyes="open", m="smile", look=(0, 0.25), blush=True):
    ex, ey = s * 0.16, cy - s * 0.04
    o = []
    if blush:
        o += [f'<ellipse cx="{cx+sx*s*0.27:.1f}" cy="{cy+s*0.1:.1f}" rx="{s*0.06:.1f}" ry="{s*0.035:.1f}" fill="{PINK}" opacity="0.9"/>' for sx in (-1, 1)]
    for sx in (-1, 1):
        x = cx + sx * ex
        kind = eyes if isinstance(eyes, str) else eyes[0 if sx < 0 else 1]
        if kind == "open":
            o.append(eye(x, ey, s, look))
        elif kind == "happy":
            o.append(closed_eye(x, ey, s, True))
        elif kind == "sleep":
            o.append(closed_eye(x, ey, s, False))
        elif kind == "heart":
            o.append(heart_eye(x, ey, s))
    o.append(mouth(cx, cy + s * 0.11, s, m))
    return "".join(o)

def _in_face(x, y, w):
    # drop biscuits that would sit right under the eyes or mouth
    for fx, fy, rx, ry in [(0.31, 0.45, 0.17, 0.1), (0.69, 0.45, 0.17, 0.1), (0.5, 0.66, 0.13, 0.11)]:
        for xx in (x - w / 2, x, x + w / 2):
            if ((xx - fx) / rx) ** 2 + ((y - fy) / ry) ** 2 < 1:
                return True
    return False

FACE_SHARDS = [sh for sh in SHARDS if not _in_face(sh[0], sh[1], sh[2])]

def body(cx, cy, s):
    # biscuits kept round the edge, face sits on plain chocolate
    return slice2(cx, cy, s, BROWN, CREAM, FACE_SHARDS)

def legs(cx, cy, s, spread=0.16, run=False):
    R = s / 2
    w = s * 0.075
    o = []
    for i, sx in enumerate((-1, 1)):
        x1, y1 = cx + sx * s * spread, cy + R * 0.85
        if run:
            x2, y2 = x1 + (-s * 0.24 if i == 0 else s * 0.22), y1 + s * (0.12 if i == 0 else 0.2)
        else:
            x2, y2 = x1 + sx * s * 0.02, y1 + s * 0.22
        o.append(limb(x1, y1, x2, y2, w))
        o.append(f'<ellipse cx="{x2+sx*s*0.04:.1f}" cy="{y2+s*0.02:.1f}" rx="{s*0.085:.1f}" ry="{s*0.05:.1f}" fill="{BROWN}"/>')
    return "".join(o)

def arm(cx, cy, s, ang, hx, hy):
    R = s / 2
    a = math.radians(ang)
    x1, y1 = cx + R * 0.85 * math.cos(a), cy + R * 0.85 * math.sin(a)
    return limb(x1, y1, cx + hx * s, cy + hy * s, s * 0.07)

def hand(cx, cy, s, hx, hy):
    return f'<circle cx="{cx+hx*s:.1f}" cy="{cy+hy*s:.1f}" r="{s*0.07:.1f}" fill="{BROWN}" stroke="{LIGHT}" stroke-width="{s*0.012:.1f}"/>'

def character(cx, cy, s, larm, rarm, eyes="open", m="smile", look=(0, 0.25), run=False, front="", back="", hands=True):
    """larm/rarm: (shoulder_angle_deg, hand_x, hand_y) relative to body size."""
    o = [back, legs(cx, cy, s, run=run), arm(cx, cy, s, *larm), arm(cx, cy, s, *rarm), body(cx, cy, s),
         face(cx, cy, s, eyes, m, look), front]
    if hands:
        o += [hand(cx, cy, s, larm[1], larm[2]), hand(cx, cy, s, rarm[1], rarm[2])]
    return "".join(o)

# ---------- poses (each draws centred at cx, cy with body size s) ----------
def p_wave(cx, cy, s):
    return (character(cx, cy, s, (200, -0.6, 0.18), (-30, 0.62, -0.42), m="open")
            + bubble(cx + s * 0.62, cy - s * 0.85, "brb!", s * 0.2, tail="left")
            + f'<path d="M{P(cx+s*0.78, cy-s*0.5)} q{s*0.06:.1f},{s*0.05:.1f} 0,{s*0.12:.1f}" fill="none" stroke="{BROWN}" stroke-width="{s*0.025:.1f}" stroke-linecap="round"/>')

def p_heart(cx, cy, s):
    return character(cx, cy, s, (160, -0.18, 0.28), (20, 0.18, 0.28), eyes="happy", m="smile",
                     front=heart(cx, cy + s * 0.3, s * 0.0085))

def p_float(cx, cy, s):
    ring = (f'<ellipse cx="{cx:.1f}" cy="{cy+s*0.46:.1f}" rx="{s*0.62:.1f}" ry="{s*0.2:.1f}" fill="none" stroke="{LIGHT}" stroke-width="{s*0.16:.1f}"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy+s*0.46:.1f}" rx="{s*0.62:.1f}" ry="{s*0.2:.1f}" fill="none" stroke="{PINK}" stroke-width="{s*0.16:.1f}" stroke-dasharray="{s*0.22:.1f} {s*0.22:.1f}"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy+s*0.46:.1f}" rx="{s*0.62:.1f}" ry="{s*0.2:.1f}" fill="none" stroke="{BROWN}" stroke-width="{s*0.02:.1f}" opacity="0.5"/>')
    water = "".join(f'<path d="M{P(cx-s*0.75+i*s*0.5, cy+s*0.76)} q{s*0.12:.1f},{-s*0.07:.1f} {s*0.25:.1f},0 t{s*0.25:.1f},0" fill="none" stroke="{MID}" stroke-width="{s*0.025:.1f}" stroke-linecap="round"/>' for i in range(3))
    glasses = (f'<rect x="{cx-s*0.27:.1f}" y="{cy-s*0.12:.1f}" width="{s*0.22:.1f}" height="{s*0.13:.1f}" rx="{s*0.05:.1f}" fill="{DARK}" stroke="{LIGHT}" stroke-width="{s*0.015:.1f}"/>'
               f'<rect x="{cx+s*0.05:.1f}" y="{cy-s*0.12:.1f}" width="{s*0.22:.1f}" height="{s*0.13:.1f}" rx="{s*0.05:.1f}" fill="{DARK}" stroke="{LIGHT}" stroke-width="{s*0.015:.1f}"/>'
               f'<line x1="{cx-s*0.05:.1f}" y1="{cy-s*0.08:.1f}" x2="{cx+s*0.05:.1f}" y2="{cy-s*0.08:.1f}" stroke="{DARK}" stroke-width="{s*0.025:.1f}"/>')
    o = [arm(cx, cy, s, 210, -0.55, -0.35), arm(cx, cy, s, -30, 0.55, -0.35), body(cx, cy, s),
         face(cx, cy, s, "open", "smile"), glasses, ring, water,
         hand(cx, cy, s, -0.55, -0.35), hand(cx, cy, s, 0.55, -0.35), sparkle(cx + s * 0.7, cy - s * 0.55, s * 0.08)]
    return "".join(o)

def p_run(cx, cy, s):
    lines = "".join(limb(cx - s * (0.7 + i * 0.05), cy - s * 0.15 + i * s * 0.15, cx - s * (0.95 + i * 0.05), cy - s * 0.15 + i * s * 0.15, s * 0.035, MID) for i in range(3))
    return lines + character(cx, cy, s, (190, -0.55, 0.05), (10, 0.5, 0.28), m="open", look=(0.6, 0.1), run=True)

def p_wink(cx, cy, s):
    return (character(cx, cy, s, (200, -0.55, 0.25), (-20, 0.55, -0.25), eyes=("open", "happy"), m="smile")
            + sparkle(cx + s * 0.62, cy - s * 0.55, s * 0.09) + sparkle(cx - s * 0.62, cy - s * 0.45, s * 0.06))

def p_cold(cx, cy, s):
    scarf = (f'<path d="M{P(cx-s*0.42, cy+s*0.26)} Q{P(cx, cy+s*0.42)} {P(cx+s*0.42, cy+s*0.26)}" fill="none" stroke="{PINK}" stroke-width="{s*0.12:.1f}" stroke-linecap="round"/>'
             f'<rect x="{cx+s*0.18:.1f}" y="{cy+s*0.3:.1f}" width="{s*0.12:.1f}" height="{s*0.3:.1f}" rx="{s*0.03:.1f}" fill="{PINK}" transform="rotate(-12 {cx+s*0.24:.1f} {cy+s*0.3:.1f})"/>')
    flakes = "".join(
        "".join(limb(x - r * math.cos(a), y - r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), s * 0.02, MID) for a in (0, math.pi / 3, 2 * math.pi / 3))
        for x, y, r in [(cx - s * 0.68, cy - s * 0.5, s * 0.07), (cx + s * 0.7, cy - s * 0.3, s * 0.05), (cx + s * 0.55, cy - s * 0.7, s * 0.04)])
    return flakes + character(cx, cy, s, (160, -0.22, 0.22), (20, 0.22, 0.22), m="wobble", front=scarf)

def p_gift(cx, cy, s):
    gx, gy, gw = cx - s * 0.2, cy + s * 0.12, s * 0.4
    gift = (f'<rect x="{gx:.1f}" y="{gy:.1f}" width="{gw:.1f}" height="{s*0.32:.1f}" rx="{s*0.03:.1f}" fill="{MID}" stroke="{BROWN}" stroke-width="{s*0.02:.1f}"/>'
            f'<rect x="{cx-s*0.04:.1f}" y="{gy:.1f}" width="{s*0.08:.1f}" height="{s*0.32:.1f}" fill="{LIGHT}"/>'
            f'<path d="M{P(cx, gy)} C{P(cx-s*0.18, gy-s*0.2)} {P(cx-s*0.2, gy)} {P(cx, gy)} M{P(cx, gy)} C{P(cx+s*0.18, gy-s*0.2)} {P(cx+s*0.2, gy)} {P(cx, gy)}" fill="none" stroke="{LIGHT}" stroke-width="{s*0.045:.1f}"/>')
    return character(cx, cy - s * 0.05, s, (150, -0.22, 0.32), (30, 0.22, 0.32), eyes="happy", m="open", front=gift)

def p_sign(cx, cy, s):
    sign = (limb(cx + s * 0.55, cy - s * 0.2, cx + s * 0.55, cy + s * 0.45, s * 0.04, MID)
            + f'<rect x="{cx+s*0.3:.1f}" y="{cy-s*0.62:.1f}" width="{s*0.5:.1f}" height="{s*0.36:.1f}" rx="{s*0.05:.1f}" fill="{LIGHT}" stroke="{BROWN}" stroke-width="{s*0.025:.1f}"/>'
            + t("dmsansbold", "ORDER", s * 0.1, cx + s * 0.55, cy - s * 0.46, BROWN, anchor="middle")
            + t("dmsansbold", "NOW!", s * 0.1, cx + s * 0.55, cy - s * 0.34, BROWN, anchor="middle"))
    return character(cx - s * 0.1, cy, s, (200, -0.55, 0.2), (-10, 0.62, 0.0), m="open", back=sign)

def p_parcel(cx, cy, s):
    box = (f'<rect x="{cx-s*0.28:.1f}" y="{cy+s*0.02:.1f}" width="{s*0.56:.1f}" height="{s*0.38:.1f}" rx="{s*0.03:.1f}" fill="{TAN}" stroke="{BROWN}" stroke-width="{s*0.02:.1f}"/>'
           f'<rect x="{cx-s*0.05:.1f}" y="{cy+s*0.02:.1f}" width="{s*0.1:.1f}" height="{s*0.38:.1f}" fill="{LIGHT}" opacity="0.85"/>')
    tag = bubble(cx + s * 0.55, cy - s * 0.78, "dah pos!", s * 0.15, tail="left")
    return character(cx, cy - s * 0.08, s, (160, -0.3, 0.24), (20, 0.3, 0.24), m="smile", front=box) + tag

def p_yum(cx, cy, s):
    return (character(cx, cy, s, (160, -0.38, 0.12), (20, 0.38, 0.12), eyes="heart", m="open")
            + bubble(cx - s * 0.4, cy - s * 0.82, "sedapnya!", s * 0.15, tail="right"))

def p_suitcase(cx, cy, s):
    case = (f'<rect x="{cx+s*0.42:.1f}" y="{cy+s*0.05:.1f}" width="{s*0.42:.1f}" height="{s*0.5:.1f}" rx="{s*0.05:.1f}" fill="{MID}" stroke="{BROWN}" stroke-width="{s*0.025:.1f}"/>'
            f'<path d="M{P(cx+s*0.53, cy+s*0.05)} v{-s*0.08:.1f} h{s*0.2:.1f} v{s*0.08:.1f}" fill="none" stroke="{BROWN}" stroke-width="{s*0.03:.1f}"/>'
            f'<rect x="{cx+s*0.42:.1f}" y="{cy+s*0.22:.1f}" width="{s*0.42:.1f}" height="{s*0.06:.1f}" fill="{PINK}"/>'
            + "".join(f'<circle cx="{cx+s*x:.1f}" cy="{cy+s*0.6:.1f}" r="{s*0.035:.1f}" fill="{BROWN}"/>' for x in (0.5, 0.76)))
    hat = (f'<ellipse cx="{cx-s*0.05:.1f}" cy="{cy-s*0.42:.1f}" rx="{s*0.36:.1f}" ry="{s*0.08:.1f}" fill="{TAN}" stroke="{BROWN}" stroke-width="{s*0.02:.1f}"/>'
           f'<path d="M{P(cx-s*0.22, cy-s*0.43)} Q{P(cx-s*0.2, cy-s*0.66)} {P(cx-s*0.03, cy-s*0.66)} Q{P(cx+s*0.14, cy-s*0.66)} {P(cx+s*0.14, cy-s*0.43)} Z" fill="{TAN}" stroke="{BROWN}" stroke-width="{s*0.02:.1f}"/>'
           f'<rect x="{cx-s*0.21:.1f}" y="{cy-s*0.5:.1f}" width="{s*0.34:.1f}" height="{s*0.06:.1f}" fill="{PINK}"/>')
    return character(cx - s * 0.12, cy, s, (200, -0.5, 0.3), (0, 0.55, 0.05), m="open", look=(0.5, 0.2), back=case) + hat

def p_sleep(cx, cy, s):
    zz = (t("fraunces", "z", s * 0.16, cx + s * 0.5, cy - s * 0.45, MID) + t("fraunces", "z", s * 0.22, cx + s * 0.62, cy - s * 0.62, MID)
          + t("fraunces", "Z", s * 0.28, cx + s * 0.78, cy - s * 0.82, BROWN))
    return character(cx, cy, s, (150, -0.15, 0.32), (30, 0.15, 0.32), eyes="sleep", m="o") + zz

POSES = [("Hai, brb!", p_wave), ("Sayang", p_heart), ("Sweet escape", p_float), ("Be right back", p_run),
         ("Wink", p_wink), ("Simpan sejuk", p_cold), ("Hadiah", p_gift), ("Order now", p_sign),
         ("Dah pos!", p_parcel), ("Sedapnya!", p_yum), ("Cuti jap", p_suitcase), ("Food coma", p_sleep)]

def sticker_filter(fid, r):
    return (f'<filter id="{fid}" x="-40%" y="-40%" width="180%" height="180%">'
            f'<feMorphology in="SourceAlpha" operator="dilate" radius="{r}" result="d"/>'
            f'<feFlood flood-color="#FFFFFF"/><feComposite in2="d" operator="in" result="w"/>'
            f'<feMerge><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    # sticker sheet
    W, H = 1200, 1560
    o = [f'<rect width="{W}" height="{H}" fill="{CREAM}"/>', f'<defs>{sticker_filter("stk", 7)}</defs>']
    o.append(t("dmsans", "MASCOT", 18, 60, 70, BROWN, tracking=0.1))
    o.append(t("fraunces", "Rolly", 64, 60, 140, BROWN))
    o.append(t("dmsans", "si keratan kek batik yang selalu 'brb' untuk sweet escape", 20, 60, 178, MID))
    for i, (name, fn) in enumerate(POSES):
        c, r = i % 3, i // 3
        cx, cy = 200 + c * 400, 400 + r * 330
        o.append(f'<g filter="url(#stk)">{fn(cx, cy, 150)}</g>')
        o.append(t("dmsans", name.upper(), 15, cx, cy + 150, MID, tracking=0.15, anchor="middle"))
    open(os.path.join(out, "mascot-stickers.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(o)}</svg>')
    # individual transparent stickers
    for i, (name, fn) in enumerate(POSES):
        slug = name.lower().replace(" ", "-").replace(",", "").replace("!", "")
        body_svg = f'<defs>{sticker_filter("stk", 10)}</defs><g filter="url(#stk)">{fn(300, 320, 260)}</g>'
        open(os.path.join(out, f"{i+1:02d}-{slug}.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">{body_svg}</svg>')
    print("ok")
