"""Batik Roll Bites brand board (828 x 1035 px layout)."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
OUTFILE = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], os.path.join(HERE, "pack_unused")]
G = {"__name__": "pkg", "__file__": os.path.join(HERE, "packaging.py")}
exec(open(os.path.join(HERE, "packaging.py")).read(), G)
sys.argv = _argv
globals().update({k: v for k, v in G.items() if not k.startswith("__")})
M = {"__name__": "mascot", "__file__": os.path.join(HERE, "mascot.py")}
exec(open(os.path.join(HERE, "mascot.py")).read(), M)
POSES, p_wave, sticker_filter = M["POSES"], M["p_wave"], M["sticker_filter"]
M["slice2"].__globals__["_clip_n"] = 10000  # keep clipPath ids unique across both modules

W, H = 828, 1035
TAN = "#D9A866"
o = []

def label(txt, x, y, fill):
    o.append(t("dmsans", txt, 10.5, x, y, fill, tracking=0.08))

# ---------- row 1: primary ----------
o.append(f'<rect x="0" y="0" width="{W}" height="292" fill="{BROWN}"/>')
label("PRIMARY LOGO", 34, 42, CREAM)
o.append(t("fraunces", "Batik Roll", 80, W / 2, 158, CREAM, tracking=-0.02, anchor="middle"))
o.append(t("fraunces", "Bites", 80, W / 2, 236, CREAM, tracking=-0.02, anchor="middle"))
o.append(t("dmsans", "BRB, ON A SWEET ESCAPE", 10, W / 2, 268, "#C9A98A", tracking=0.35, anchor="middle"))

# ---------- row 2 ----------
y2 = 292
o.append(f'<rect x="0" y="{y2}" width="276" height="276" fill="{CREAM}"/>')
label("SECONDARY LOGO", 34, y2 + 34, BROWN)
tw = width("fraunces", "Batik Roll", 30, -0.02)
total = 66 + 12 + tw
sx = (276 - total) / 2
o.append(batik_slice(sx + 33, y2 + 150, 66, BROWN, CREAM))
o.append(t("fraunces", "Batik Roll", 30, sx + 78, y2 + 146, BROWN, tracking=-0.02))
o.append(t("fraunces", "Bites", 30, sx + 78, y2 + 176, BROWN, tracking=-0.02))

o.append(f'<rect x="276" y="{y2}" width="276" height="276" fill="{MID}"/>')
label("SUBMARK LOGO", 310, y2 + 34, CREAM)
o.append(t("fraunces", "BRB", 76, 414, y2 + 162, CREAM, tracking=0.1, anchor="middle"))
o.append(f'<rect x="384" y="{y2+180}" width="60" height="2" fill="{CREAM}"/>')
o.append(t("dmsans", "BATIK ROLL BITES", 9, 414, y2 + 200, CREAM, tracking=0.35, anchor="middle"))

o.append(f'<rect x="552" y="{y2}" width="276" height="276" fill="{LIGHT}"/>')
label("MASCOT", 586, y2 + 34, BROWN)
o.append(f'<defs>{sticker_filter("stkm", 4)}</defs><g filter="url(#stkm)">{p_wave(675, y2 + 160, 110)}</g>')

# ---------- row 3: palette ----------
y3 = 568
for i, (c, ink) in enumerate([(BROWN, CREAM), (MID, CREAM), (CREAM, BROWN), (LIGHT, BROWN)]):
    o.append(f'<rect x="{i*207}" y="{y3}" width="207" height="84" fill="{c}"/>')
    o.append(t("dmsans", c.upper(), 12, i * 207 + 103.5, y3 + 47, ink, tracking=0.05, anchor="middle"))

# ---------- row 4a: icon / sticker set ----------
y4 = 652
o.append(f'<rect x="0" y="{y4}" width="276" height="383" fill="{CREAM}"/>')

def ic_slice(cx, cy, s):
    return batik_slice(cx, cy, s, BROWN, CREAM)

def ic_biscuit(cx, cy, s):
    r = s * 0.42
    g = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TAN}"/>']
    for k in range(16):
        a = k * math.pi / 8
        g.append(f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="{s*0.06:.1f}" fill="{TAN}"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.78}" fill="none" stroke="{MID}" stroke-width="1.4"/>')
    for dx, dy in [(-0.4, -0.3), (0.4, -0.3), (0, 0), (-0.4, 0.3), (0.4, 0.3), (0, -0.55), (0, 0.55)]:
        g.append(f'<circle cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" r="1.8" fill="{MID}"/>')
    return "".join(g)

def ic_choc(cx, cy, s):
    w, h = s * 0.62, s * 0.86
    x, y = cx - w / 2, cy - h / 2
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{BROWN}"/>']
    for i in range(2):
        for j in range(3):
            g.append(f'<rect x="{x+4+i*(w-8)/2+1.5}" y="{y+4+j*(h-8)/3+1.5}" width="{(w-8)/2-3}" height="{(h-8)/3-3}" rx="2.5" fill="{MID}"/>')
    return "".join(g)

def ic_roll(cx, cy, s):
    h = s * 0.5
    g = [f'<rect x="{cx-s*0.5}" y="{cy-h/2}" width="{s*0.75}" height="{h}" rx="{h/2}" fill="{BROWN}"/>']
    g.append(batik_slice(cx + s * 0.25, cy, h * 1.02, BROWN, CREAM))
    g.append(f'<line x1="{cx-s*0.3}" y1="{cy-h*0.2}" x2="{cx+s*0.05}" y2="{cy-h*0.2}" stroke="{MID}" stroke-width="2" stroke-linecap="round"/>')
    return "".join(g)

def ic_bubble(cx, cy, s):
    w, h = s * 0.95, s * 0.6
    x, y = cx - w / 2, cy - h / 2 - 4
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{BROWN}"/>',
         f'<path d="M{x+w*0.25},{y+h-2} L{x+w*0.18},{y+h+11} L{x+w*0.42},{y+h-2} Z" fill="{BROWN}"/>']
    g.append(t("fraunces", "brb", 20, cx, cy + 3, CREAM, anchor="middle"))
    return "".join(g)

def ic_snow(cx, cy, s):
    r = s * 0.4
    g = []
    for k in range(3):
        a = k * 60
        g.append(f'<g transform="rotate({a} {cx} {cy})"><line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{BROWN}" stroke-width="4" stroke-linecap="round"/>'
                 + "".join(f'<path d="M{cx-6},{cy+sgn*(r-10)-sgn*6} L{cx},{cy+sgn*(r-10)} L{cx+6},{cy+sgn*(r-10)-sgn*6}" fill="none" stroke="{BROWN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' for sgn in (1, -1))
                 + '</g>')
    return f'<circle cx="{cx}" cy="{cy}" r="{r+6}" fill="{LIGHT}"/>' + "".join(g)

def ic_heart(cx, cy, s):
    k = s / 56
    d = (f"M{cx},{cy+18*k} C{cx-30*k},{cy-2*k} {cx-22*k},{cy-26*k} {cx},{cy-12*k} "
         f"C{cx+22*k},{cy-26*k} {cx+30*k},{cy-2*k} {cx},{cy+18*k} Z")
    return f'<path d="{d}" fill="{BROWN}"/><path d="M{cx-14*k},{cy-8*k} q4,-6 10,-3" fill="none" stroke="{CREAM}" stroke-width="2.5" stroke-linecap="round"/>'

def ic_clock(cx, cy, s):
    r = s * 0.4
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{LIGHT}" stroke="{BROWN}" stroke-width="4"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r*0.6}" stroke="{BROWN}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.45}" y2="{cy+r*0.2}" stroke="{MID}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="3" fill="{BROWN}"/>')

def ic_gift(cx, cy, s):
    w = s * 0.7
    x, y = cx - w / 2, cy - s * 0.18
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{s*0.5}" rx="3" fill="{MID}"/>'
            f'<rect x="{x-4}" y="{y-12}" width="{w+8}" height="14" rx="3" fill="{BROWN}"/>'
            f'<rect x="{cx-4}" y="{y-12}" width="8" height="{s*0.5+12}" fill="{CREAM}"/>'
            f'<path d="M{cx},{y-12} C{cx-18},{y-30} {cx-22},{y-10} {cx},{y-12} M{cx},{y-12} C{cx+18},{y-30} {cx+22},{y-10} {cx},{y-12}" fill="none" stroke="{CREAM}" stroke-width="4" stroke-linecap="round"/>')

def ic_parcel(cx, cy, s):
    w, h = s * 0.8, s * 0.6
    x, y = cx - w / 2, cy - h / 2
    arrows = "".join(f'<path d="M{x+10+i*9},{y+h-10} v-12 m-4,4 l4,-4 l4,4" fill="none" stroke="{BROWN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(2))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{TAN}"/>'
            f'<rect x="{cx-6}" y="{y}" width="12" height="{h}" fill="{CREAM}" opacity="0.8"/>' + arrows +
            f'<rect x="{x+w-22}" y="{y+h-18}" width="16" height="10" rx="1.5" fill="{LIGHT}"/>')

def ic_badge(cx, cy, s):
    r = s * 0.44
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BROWN}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-4}" fill="none" stroke="{CREAM}" stroke-width="1" stroke-dasharray="2 2"/>'
            + t("fraunces", "sweet", 9.5, cx, cy - 1, CREAM, anchor="middle")
            + t("fraunces", "escape!", 9.5, cx, cy + 9.5, CREAM, anchor="middle"))

def ic_tick(cx, cy, s):
    w, h = s * 0.8, s * 0.82
    x, y = cx - w / 2, cy - h / 2
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{LIGHT}" stroke="{BROWN}" stroke-width="2.5"/>']
    for i in range(3):
        yy = y + 11 + i * 13
        g.append(f'<rect x="{x+7}" y="{yy-4}" width="8" height="8" rx="1.5" fill="none" stroke="{BROWN}" stroke-width="1.8"/>')
        g.append(f'<line x1="{x+20}" y1="{yy}" x2="{x+w-7}" y2="{yy}" stroke="{MID}" stroke-width="2.5" stroke-linecap="round"/>')
    g.append(f'<path d="M{x+6},{y+10} l3.5,3.5 l7,-9" fill="none" stroke="{BROWN}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(g)

icons = [ic_slice, ic_bubble, ic_roll, ic_biscuit, ic_choc, ic_heart,
         ic_snow, ic_clock, ic_badge, ic_gift, ic_parcel, ic_tick]
o.append('<defs><filter id="stk" x="-30%" y="-30%" width="160%" height="160%">'
         '<feMorphology in="SourceAlpha" operator="dilate" radius="3.5" result="d"/>'
         '<feFlood flood-color="#FFFFFF"/><feComposite in2="d" operator="in" result="w"/>'
         '<feMerge><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
o.append(f'<defs>{sticker_filter("stks", 2.5)}</defs>')
for i, (name, fn) in enumerate(POSES):
    c, r = i % 3, i // 3
    cx, cy = 46 + c * 92, y4 + 52 + r * 94
    o.append(f'<g filter="url(#stks)">{fn(cx, cy, 40)}</g>')

# ---------- row 4b: sleeve container mockup ----------
o.append(f'<rect x="276" y="{y4}" width="276" height="383" fill="#E7D3B8"/>')
L, HH, dx, dy = 178, 66, 50, -36
x0, y0 = 300, 838
D = 60
front = f"{x0},{y0} {x0+L},{y0} {x0+L},{y0+HH} {x0},{y0+HH}"
top = f"{x0},{y0} {x0+L},{y0} {x0+L+dx},{y0+dy} {x0+dx},{y0+dy}"
end = f"{x0+L},{y0} {x0+L+dx},{y0+dy} {x0+L+dx},{y0+dy+HH} {x0+L},{y0+HH}"
o.append(f'<ellipse cx="{x0+L/2+dx/2+10}" cy="{y0+HH+4}" rx="{L/2+40}" ry="16" fill="#000" opacity="0.10"/>')
o.append(f'<polygon points="{front}" fill="{BROWN}"/><polygon points="{top}" fill="#5B3725"/><polygon points="{end}" fill="#3F2517"/>')
# biscuit bits on front and end (cake visible through plastic)
TOPM = f"matrix(1,0,{-dx/D:.4f},{-dy/D:.4f},{x0+dx},{y0+dy})"
ENDM = f"matrix({dx/D:.4f},{dy/D:.4f},0,1,{x0+L},{y0})"
def bits(wid, hei, col, seed_shift=0):
    g = []
    for (x, y, w, h, r, k) in SHARDS:
        g.append(f'<rect x="{x*wid-w*wid/2:.1f}" y="{y*hei-5:.1f}" width="{w*wid:.1f}" height="{hei*0.1:.1f}" rx="1" fill="{col}" transform="rotate({r:.0f} {x*wid:.1f} {y*hei:.1f})"/>')
    return "".join(g)
o.append(f'<g transform="{ENDM}"><clipPath id="endc"><rect width="{D}" height="{HH}"/></clipPath><g clip-path="url(#endc)">{bits(D, HH, CREAM)}</g></g>')
o.append(f'<g transform="translate({x0},{y0})"><clipPath id="frc"><rect width="{L}" height="{HH}"/></clipPath><g clip-path="url(#frc)" opacity="0.9">{bits(L, HH, CREAM)}</g></g>')
# sleeve
s0, s1 = 42, 146
o.append(f'<rect x="{x0+s0}" y="{y0}" width="{s1-s0}" height="{HH}" fill="{CREAM}"/>')
o.append(t("dmsans", "KEK BATIK · HOMEMADE", 3.6, x0 + (s0 + s1) / 2, y0 + 17, MID, tracking=0.3, anchor="middle"))
fs = fit("fraunces", "Batik Roll Bites", 15, s1 - s0 - 12)
o.append(t("fraunces", "Batik Roll Bites", fs, x0 + (s0 + s1) / 2, y0 + 38, BROWN, anchor="middle"))
o.append(f'<rect x="{x0+(s0+s1)/2-10}" y="{y0+44}" width="20" height="0.8" fill="{MID}"/>')
o.append(t("dmsans", "brb, on a sweet escape", 5, x0 + (s0 + s1) / 2, y0 + 54, BROWN, anchor="middle"))
topcontent = (f'<rect x="{s0}" y="0" width="{s1-s0}" height="{D}" fill="{CREAM}"/>'
              f'<g>{wave(16, 2, s1, 6, BROWN)}</g><rect x="0" y="0" width="{s0}" height="{D}" fill="#5B3725"/>'
              + batik_slice(s0 + 24, 37, 26, BROWN, CREAM)
              + "".join(f'<rect x="{s0+46}" y="{27+i*8}" width="5" height="5" rx="1" fill="none" stroke="{BROWN}" stroke-width="0.9"/>'
                        f'<rect x="{s0+55}" y="{28.8+i*8}" width="{[22,24,26][i]}" height="1.6" fill="{BROWN}"/>' for i in range(3))
              + f'<path d="M{s0+46.5},{29} l2,2 l4,-5" fill="none" stroke="{BROWN}" stroke-width="1.2"/>')
o.append(f'<g transform="{TOPM}"><clipPath id="tpc"><rect x="{s0}" width="{s1-s0}" height="{D}"/></clipPath><g clip-path="url(#tpc)">{topcontent}</g></g>')
# sleeve top shade + container plastic
o.append(f'<polygon points="{front}" fill="#FFFFFF" opacity="0.06"/>')
o.append(f'<polygon points="{top}" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="1.2" stroke-linejoin="round"/>')
o.append(f'<polygon points="{end}" fill="#FFFFFF" opacity="0.10" stroke="#FFFFFF" stroke-opacity="0.45" stroke-width="1"/>')
o.append(f'<line x1="{x0+4}" y1="{y0+6}" x2="{x0+30}" y2="{y0+6}" stroke="#FFFFFF" stroke-opacity="0.5" stroke-width="2" stroke-linecap="round"/>')
# loose slices
for (cx, cy, s) in [(330, 968, 54), (398, 984, 44), (470, 972, 36)]:
    o.append(f'<ellipse cx="{cx+4}" cy="{cy+s*0.45}" rx="{s*0.48}" ry="{s*0.12}" fill="#000" opacity="0.12"/>')
    o.append(batik_slice(cx, cy, s, BROWN, CREAM))

# ---------- row 4c: round tin with sticker ----------
o.append(f'<rect x="552" y="{y4}" width="276" height="383" fill="#CDB091"/>')
o.append('<defs><radialGradient id="tin" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#F4F1EC"/>'
         '<stop offset="0.6" stop-color="#C9C3BA"/><stop offset="1" stop-color="#8F887E"/></radialGradient></defs>')
tcx, tcy = 690, 830
o.append(f'<circle cx="{tcx+8}" cy="{tcy+10}" r="104" fill="#000" opacity="0.13"/>')
o.append(f'<circle cx="{tcx}" cy="{tcy}" r="104" fill="url(#tin)"/>')
o.append(f'<circle cx="{tcx}" cy="{tcy}" r="94" fill="none" stroke="#FFFFFF" stroke-opacity="0.5" stroke-width="2"/>')
st = round_sticker(U, 0, 0, 60).replace('stroke="#BBBBBB"', 'stroke="none"')
o.append(f'<g transform="translate({tcx},{tcy}) scale({170/60:.4f})">{st}</g>')
o.append(f'<g filter="url(#stk)">{ic_bubble(600, 990, 48)}</g>')
for (cx, cy, s) in [(770, 978, 50), (712, 1000, 38)]:
    o.append(f'<ellipse cx="{cx+4}" cy="{cy+s*0.45}" rx="{s*0.48}" ry="{s*0.12}" fill="#000" opacity="0.12"/>')
    o.append(batik_slice(cx, cy, s, BROWN, CREAM))

open(OUTFILE, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(o)}</svg>')
print("ok")
