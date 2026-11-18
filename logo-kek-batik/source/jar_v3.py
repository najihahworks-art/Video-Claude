"""One-piece jar sticker: Ø62 lid circle + 22 mm tab that folds over the lid edge (1.5 mm),
runs down the lid skirt (12 mm) and onto the body (42 mm). Usage: python3 jar_v3.py OUTDIR"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
M = {"__name__": "jar2", "__file__": os.path.join(HERE, "jar_v2.py")}
exec(open(os.path.join(HERE, "jar_v2.py")).read(), M)
globals().update({k: v for k, v in M.items() if not k.startswith("__")})
OUT = sys.argv[1]
M["STRIP_H"] = 54.0  # strip_art reads its height from the jar_v2 namespace

R = 31.0            # lid sticker radius
TAB_W = 22.0
EDGE = 1.5          # sticker edge to lid edge
TAB_H = 54.0        # 12 mm skirt + 42 mm body
TOTAL_H = 2 * R + EDGE + TAB_H   # 117.5 mm
CORNER = 2.0

def shape_path(cx, cy):
    hw = TAB_W / 2
    yj = cy + math.sqrt(R * R - hw * hw)
    yb = cy + R + EDGE + TAB_H
    c = CORNER
    return (f"M{cx+hw:.3f},{yj:.3f} A{R},{R} 0 1 0 {cx-hw:.3f},{yj:.3f} "
            f"L{cx-hw:.3f},{yb-c:.3f} Q{cx-hw:.3f},{yb:.3f} {cx-hw+c:.3f},{yb:.3f} "
            f"L{cx+hw-c:.3f},{yb:.3f} Q{cx+hw:.3f},{yb:.3f} {cx+hw:.3f},{yb-c:.3f} Z")

def combo_art(cx, cy, bleed):
    d = shape_path(cx, cy)
    o = [f'<path d="{d}" fill="{BROWN}" stroke="{BROWN}" stroke-width="{2*bleed}" stroke-linejoin="round"/>']
    o.append(strip_art(cx - TAB_W / 2, cy + R + EDGE, 0))
    o.append(lid_art(cx, cy, bleed))
    return "".join(o)

def cut(cx, cy):
    return f'<path d="{shape_path(cx, cy)}" fill="none" stroke="{CUT}" stroke-width="0.15"/>'

def single():
    b = 2.0
    w, h = 2 * R + 2 * b, TOTAL_H + 2 * b
    cx, cy = w / 2, b + R
    return svg_mm(combo_art(cx, cy, b) + cut(cx, cy), w, h)

def a4():
    o = ['<rect width="210" height="297" fill="#FFFFFF"/>']
    gx, gy = 7.0, 8.0
    x0 = (210 - (3 * 2 * R + 2 * gx)) / 2
    y0 = 12.0
    for row in range(2):
        for col in range(3):
            cx = x0 + R + col * (2 * R + gx)
            cy = y0 + R + row * (TOTAL_H + gy)
            o.append(combo_art(cx, cy, 1.5) + cut(cx, cy))
    o.append(t("dmsans", "Stiker penutup + seal (Ø 62 mm + jalur 22 × 55.5 mm)  ·  6 keping  ·  Garisan pink = garisan potong, jangan cetak  ·  Cetak 100%",
               2.3, 105, 289, "#999999", anchor="middle"))
    return svg_mm("".join(o), 210, 297)

def mockup():
    k = 3.4
    W, H = 700, 470
    o = [f'<rect width="{W}" height="{H}" fill="#EADCC6"/>']
    jx, jy, jw, jh = 80, 95, 65 * k, 90 * k
    o.append(f'<ellipse cx="{jx+jw/2}" cy="{jy+jh+8}" rx="{jw*0.6}" ry="10" fill="#000" opacity="0.12"/>')
    o.append(f'<rect x="{jx}" y="{jy}" width="{jw}" height="{jh}" rx="16" fill="#FFFFFF" opacity="0.35" stroke="#CFC6B8" stroke-width="2"/>')
    for i in range(4):
        sy = jy + 10 + i * 74
        o.append(f'<rect x="{jx+8}" y="{sy}" width="{jw-16}" height="68" rx="10" fill="{BROWN}"/>')
        for j in range(5):
            o.append(f'<rect x="{jx+18+j*36}" y="{sy+12+(j%2)*24}" width="27" height="9" rx="2" fill="{CREAM}" opacity="0.9" transform="rotate({(-8,6,-4,9,-6)[j]} {jx+30+j*36} {sy+20})"/>')
    lid_h = SKIRT * k
    o.append(f'<rect x="{jx-4}" y="{jy-lid_h}" width="{jw+8}" height="{lid_h+4}" rx="5" fill="#F4F1EC" opacity="0.85" stroke="#CFC6B8" stroke-width="2"/>')
    o.append(f'<rect x="{jx-4}" y="{jy-lid_h-4}" width="{jw+8}" height="6" rx="3" fill="{BROWN}"/>')
    sx = jx + jw / 2 - TAB_W * k / 2
    o.append(f'<g transform="translate({sx},{jy-lid_h-4}) scale({k})">{strip_art(0, 0, 0)}</g>')
    # flat sticker on the right, to show the one-piece shape
    o.append(f'<g transform="translate(400,40) scale(2.6)">{combo_art(R + 2, R + 2, 0)}</g>')
    o.append(t("dmsans", "Pada balang (depan)", 15, jx + jw / 2, H - 14, BROWN, anchor="middle"))
    o.append(t("dmsans", "Stiker sebelum ditampal", 15, 400 + (R + 2) * 2.6, H - 14, BROWN, anchor="middle"))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(o)}</svg>'

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "stiker-penutup-seal-satu.svg"), "w").write(single())
    open(os.path.join(OUT, "A4-stiker-penutup-seal.svg"), "w").write(a4())
    open(os.path.join(HERE, "mockup-v3.svg"), "w").write(mockup())
    print("ok")
