"""Minimal jar stickers: lid Ø62, vertical seal strip 22 x 58 (12 mm on the lid skirt, 46 mm on the body),
bottom info label Ø55. Units mm. Usage: python3 jar_v2.py OUTDIR"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
G = {"__name__": "pkg", "__file__": os.path.join(HERE, "packaging.py")}
_argv = sys.argv
sys.argv = [sys.argv[0], os.path.join(HERE, "pack_unused")]
exec(open(os.path.join(HERE, "packaging.py")).read(), G)
sys.argv = _argv
globals().update({k: v for k, v in G.items() if not k.startswith("__")})
OUT = sys.argv[1]

BLEED = 2.0
CUT = "#E0457B"
LID_D, STRIP_W, STRIP_H, SKIRT, BOT_D = 62.0, 22.0, 58.0, 12.0, 55.0
FLAV = ["Classic", "Magnum", "Hazelnut"]

def lid_art(cx, cy, bleed=BLEED):
    r = LID_D / 2
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r+bleed}" fill="{BROWN}"/>']
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r-2.4}" fill="none" stroke="{CREAM}" stroke-width="0.3" opacity="0.7"/>')
    o.append(batik_slice(cx, cy - 8.5, 22, BROWN, CREAM, outline=CREAM))
    o.append(t("fraunces", "Batik Roll Bites", fit("fraunces", "Batik Roll Bites", 6.2, 46), cx, cy + 9.5, CREAM, anchor="middle"))
    o.append(t("dmsans", "KEK BATIK  ·  HOMEMADE", 1.9, cx, cy + 14.5, "#D9B68F", tracking=0.3, anchor="middle"))
    o.append(t("dmsans", "brb, on a sweet escape", 2.2, cx, cy + 21.5, CREAM, anchor="middle"))
    return "".join(o)

def strip_art(x, y, bleed=BLEED):
    W, H = STRIP_W, STRIP_H
    o = [f'<rect x="{x-bleed}" y="{y-bleed}" width="{W+2*bleed}" height="{H+2*bleed}" fill="{BROWN}"/>']
    # lid skirt zone: small mark + fold hint (not printed: the hint is the colour change)
    o.append(t("fraunces", "brb", 5.2, x + W / 2, y + 7.6, CREAM, anchor="middle"))
    o.append(f'<line x1="{x+3}" y1="{y+SKIRT}" x2="{x+W-3}" y2="{y+SKIRT}" stroke="{CREAM}" stroke-width="0.25" stroke-dasharray="0.6 0.8" opacity="0.6"/>')
    # body zone: cream card like the inspo
    by = y + SKIRT + 2.5
    o.append(f'<rect x="{x+2}" y="{by}" width="{W-4}" height="{H-SKIRT-4.5}" rx="1.2" fill="{CREAM}"/>')
    o.append(t("dmsansbold", "PERISA", 1.6, x + 4, by + 3.6, MID, tracking=0.25))
    for i, n in enumerate(FLAV):
        el, _ = checkbox(x + 4, by + 8.4 + i * 4.6, 2.5, n, "dmsans", 2.3, BROWN, gap=1.2)
        o.append(el)
    o.append(f'<line x1="{x+4}" y1="{by+20.5}" x2="{x+W-4}" y2="{by+20.5}" stroke="{MID}" stroke-width="0.2"/>')
    o.append(t("dmsansbold", "BEST BY", 1.6, x + 4, by + 24, MID, tracking=0.25))
    o.append(f'<line x1="{x+4}" y1="{by+30.5}" x2="{x+W-4}" y2="{by+30.5}" stroke="{BROWN}" stroke-width="0.2" stroke-dasharray="0.6 0.6"/>')
    o.append(t("dmsans", "Simpan sejuk", 1.7, x + 4, by + 35, BROWN))
    return "".join(o)

BOTTOM_TEXT = [
    ("RAMUAN", "Biskut Marie (tepung gandum), coklat masakan, mentega, susu pekat manis, serbuk koko, gula, perisa vanila. "
               "Magnum: + coklat salutan. Hazelnut: + kacang hazelnut, sapuan coklat hazelnut."),
    ("ALERGEN", "Gandum (gluten), susu, soya. Hazelnut: kacang hazelnut."),
    ("SIMPANAN", "Simpan sejuk 0–4°C."),
    ("DIBUAT OLEH", f'{INFO["company"]} ({INFO["ssm"]}), {INFO["address"]}. Tel: {INFO["phone"]}'),
]

def bottom_art(cx, cy, bleed=BLEED):
    r = BOT_D / 2
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r+bleed}" fill="{CREAM}"/>']
    x, w = cx - 21, 42
    y = cy - 15.5
    o.append(t("fraunces", "Batik Roll Bites", 3.2, cx, y, BROWN, anchor="middle"))
    y += 3.6
    size = 1.42
    for label, body in BOTTOM_TEXT:
        lines = wrap("dmsans", label + ": " + body, size, w)
        for i, ln in enumerate(lines):
            if i == 0:
                lw = width("dmsansbold", label + ":", size)
                o.append(t("dmsansbold", label + ":", size, x, y, MID))
                o.append(t("dmsans", ln[len(label) + 1:], size, x + lw, y, BROWN))
            else:
                o.append(t("dmsans", ln, size, x, y, BROWN))
            y += size * 1.3
        y += 0.5
    o.append(t("dmsansbold", f'Berat bersih: {INFO["net_weight"]}  ·  BUATAN MALAYSIA', 1.5, cx, y + 1.6, BROWN, anchor="middle"))
    if y + 1.6 > cy + r - 4:
        print("WARNING bottom text overflow", round(y + 1.6 - (cy + r - 4), 1))
    return "".join(o)

def cut_circle(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{CUT}" stroke-width="0.15"/>'

def cut_rect(x, y, w, h, rx):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{CUT}" stroke-width="0.15"/>'

def single(art_fn, w, h, cut):
    return svg_mm(art_fn() + cut, w, h)

def sheet(title, body):
    return svg_mm('<rect width="210" height="297" fill="#FFFFFF"/>' + body
                  + t("dmsans", title + "  ·  Garisan pink = garisan potong (jangan cetak)", 2.4, 105, 290, "#999999", anchor="middle"), 210, 297)

def sheet_lids():
    o = []
    for i in range(12):
        cx, cy = 37 + (i % 3) * 68, 42 + (i // 3) * 68
        o.append(lid_art(cx, cy, 1.5) + cut_circle(cx, cy, LID_D / 2))
    return sheet("Stiker penutup Ø 62 mm", "".join(o))

def sheet_strips():
    o = []
    for i in range(28):
        x, y = 12 + (i % 7) * 27, 14 + (i // 7) * 66
        o.append(f'<clipPath id="sc{i}"><rect x="{x-1.5}" y="{y-1.5}" width="{STRIP_W+3}" height="{STRIP_H+3}" rx="2.5"/></clipPath>'
                 f'<g clip-path="url(#sc{i})">{strip_art(x, y, 1.5)}</g>' + cut_rect(x, y, STRIP_W, STRIP_H, 1.5))
    return sheet("Seal 22 × 58 mm", "".join(o))

def sheet_bottoms():
    o = []
    for i in range(12):
        cx, cy = 37 + (i % 3) * 68, 42 + (i // 3) * 68
        o.append(bottom_art(cx, cy, 1.5) + cut_circle(cx, cy, BOT_D / 2))
    return sheet("Stiker bawah balang Ø 55 mm", "".join(o))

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
    o.append(f'<rect x="{jx-4}" y="{jy-lid_h}" width="{jw+8}" height="5" rx="2" fill="#FFFFFF" opacity="0.8"/>')
    sx = jx + jw / 2 - STRIP_W * k / 2
    o.append(f'<g transform="translate({sx},{jy-lid_h}) scale({k})">{strip_art(0, 0, 0)}</g>')
    cx, cy, r = 520, 210, 31 * k
    o.append(f'<circle cx="{cx+6}" cy="{cy+8}" r="{r+9}" fill="#000" opacity="0.12"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r+8}" fill="#F4F1EC" stroke="#CFC6B8" stroke-width="2"/>')
    o.append(f'<g transform="translate({cx},{cy}) scale({k})">{lid_art(0, 0, 0)}</g>')
    o.append(t("dmsans", "Depan", 15, jx + jw / 2, H - 16, BROWN, anchor="middle"))
    o.append(t("dmsans", "Penutup (atas)", 15, cx, H - 16, BROWN, anchor="middle"))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(o)}</svg>'

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    s = LID_D + 2 * BLEED
    b = BOT_D + 2 * BLEED
    files = {
        "stiker-penutup-62mm.svg": single(lambda: lid_art(s / 2, s / 2), s, s, cut_circle(s / 2, s / 2, LID_D / 2)),
        "seal-22x58mm.svg": single(lambda: strip_art(BLEED, BLEED), STRIP_W + 2 * BLEED, STRIP_H + 2 * BLEED, cut_rect(BLEED, BLEED, STRIP_W, STRIP_H, 1.5)),
        "stiker-bawah-55mm.svg": single(lambda: bottom_art(b / 2, b / 2), b, b, cut_circle(b / 2, b / 2, BOT_D / 2)),
        "A4-stiker-penutup.svg": sheet_lids(),
        "A4-seal.svg": sheet_strips(),
        "A4-stiker-bawah.svg": sheet_bottoms(),
    }
    for k, v in files.items():
        open(os.path.join(OUT, k), "w").write(v)
    open(os.path.join(HERE, "mockup-v2.svg"), "w").write(mockup())
    print("ok")
