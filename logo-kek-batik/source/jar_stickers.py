"""Stickers for the round PET jar (lid Ø65, body Ø65, straight wall 90 mm).
Lid sticker Ø62, body label 150 x 70, seal 60 x 15. Units mm. Usage: python3 jar_stickers.py OUTDIR"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
G = {"__name__": "pkg", "__file__": os.path.join(HERE, "packaging.py")}
_argv = sys.argv
sys.argv = [sys.argv[0], os.path.join(HERE, "pack_unused")]
exec(open(os.path.join(HERE, "packaging.py")).read(), G)
sys.argv = _argv
globals().update({k: v for k, v in G.items() if not k.startswith("__")})
OUT = sys.argv[1]

BLEED = 2.0
CUT = "#E0457B"
LID_D, BODY_W, BODY_H, SEAL_W, SEAL_H = 62.0, 150.0, 70.0, 60.0, 15.0
f = U

# ---------- artwork, drawn with the trim box at (x, y) ----------
def lid_art(cx, cy, bleed=BLEED):
    r = LID_D / 2
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r+bleed}" fill="{CREAM}"/>']
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r-2.2}" fill="none" stroke="{BROWN}" stroke-width="0.35"/>')
    o.append(batik_slice(cx, cy - 11.5, 21, BROWN, CREAM))
    o.append(t("fraunces", "Batik Roll Bites", fit("fraunces", "Batik Roll Bites", 5.8, 45), cx, cy + 5.8, BROWN, anchor="middle"))
    row, rw = checkbox_row(cx, cy + 13, 2.6, "dmsans", 2.45, BROWN, 2.2)
    o.append(row)
    o.append(t("dmsans", "brb, on a sweet escape", 2.1, cx, cy + 20.5, MID, anchor="middle"))
    return "".join(o)

def body_art(x, y, bleed=BLEED):
    W, H = BODY_W, BODY_H
    o = [f'<rect x="{x-bleed}" y="{y-bleed}" width="{W+2*bleed}" height="{H+2*bleed}" fill="{CREAM}"/>']
    # brown wave band along the bottom, like chocolate
    band = (f'<g transform="translate({x-bleed},{y+H+bleed}) scale(1,-1)">'
            f'{wave(9 + bleed, 1.3, W + 2 * bleed, 10, BROWN)}</g>')
    o.append(band)
    o.append(t("dmsans", "@batikrollbites_brb  ·  IG  ·  TikTok  ·  FB  ·  Threads", 2.2, x + W / 2, y + H - 2.6, CREAM, tracking=0.08, anchor="middle"))
    # panel guides (front is the middle 50 mm)
    for px in (50, 100):
        o.append(f'<line x1="{x+px}" y1="{y+5}" x2="{x+px}" y2="{y+H-14}" stroke="{MID}" stroke-width="0.2" stroke-dasharray="0.6 0.9" opacity="0.6"/>')
    # front
    fx = x + 75
    o.append(batik_slice(fx, y + 17, 20, BROWN, CREAM))
    o.append(t("fraunces", "Batik Roll", 8.2, fx, y + 36, BROWN, tracking=-0.01, anchor="middle"))
    o.append(t("fraunces", "Bites", 8.2, fx, y + 43.5, BROWN, tracking=-0.01, anchor="middle"))
    o.append(t("dmsans", "KEK BATIK  ·  HOMEMADE", 1.9, fx, y + 48.5, MID, tracking=0.3, anchor="middle"))
    row, rw = checkbox_row(fx, y + 54.5, 2.3, "dmsans", 2.15, BROWN, 1.8)
    o.append(row)
    # left: product info
    blk, yend = info_block(f, x + 4, y + 7.5, 42, 1.62, BROWN, MID)
    o.append(t("dmsansbold", "MAKLUMAT PRODUK", 1.9, x + 4, y + 4.6, BROWN, tracking=0.15))
    o.append(blk)
    if yend > y + H - 12:
        print("WARNING body info overflow", round(yend - (y + H - 12), 1))
    # right: dates, weight, origin
    rx, rw2 = x + 104, 42
    o.append(t("fraunces", "be right back,", 3.6, rx + rw2 / 2, y + 8, BROWN, anchor="middle"))
    o.append(t("fraunces", "on a sweet escape.", 3.6, rx + rw2 / 2, y + 12.5, BROWN, anchor="middle"))
    o.append(date_box(rx, y + 16, rw2, 9.5, "GUNA SEBELUM / BEST BY", BROWN, 1.7))
    o.append(date_box(rx, y + 27.5, rw2, 9.5, "NO. KELOMPOK / BATCH", BROWN, 1.7))
    o.append(t("dmsansbold", "BERAT BERSIH / NET WT", 1.7, rx, y + 42, MID, tracking=0.06))
    o.append(t("fraunces", INFO["net_weight"], 4.2, rx, y + 47.5, BROWN))
    o.append(f'<rect x="{rx+22}" y="{y+40}" width="20" height="8" rx="4" fill="{BROWN}"/>')
    o.append(t("dmsansbold", "BUATAN", 1.6, rx + 32, y + 43.4, CREAM, tracking=0.1, anchor="middle"))
    o.append(t("dmsansbold", "MALAYSIA", 1.6, rx + 32, y + 46.0, CREAM, tracking=0.1, anchor="middle"))
    o.append(t("dmsans", "Simpan sejuk 0–4°C", 1.8, rx, y + 53, BROWN))
    return "".join(o)

def seal_art(x, y, bleed=BLEED):
    W, H = SEAL_W, SEAL_H
    o = [f'<rect x="{x-bleed}" y="{y-bleed}" width="{W+2*bleed}" height="{H+2*bleed}" fill="{BROWN}"/>']
    o.append(batik_slice(x + 8, y + H / 2, 10, BROWN, CREAM, outline=CREAM))
    o.append(t("dmsansbold", "SEALED WITH LOVE", 2.3, x + 15, y + 6.6, CREAM, tracking=0.2))
    o.append(t("fraunces", "brb, on a sweet escape", 2.9, x + 15, y + 10.8, "#D9B68F"))
    return "".join(o)

def cut_circle(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{CUT}" stroke-width="0.15"/>'

def cut_rect(x, y, w, h, rx):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{CUT}" stroke-width="0.15"/>'

def clip(id_, shape, body):
    return f'<clipPath id="{id_}">{shape}</clipPath><g clip-path="url(#{id_})">{body}</g>'

# ---------- single files (trim + 2 mm bleed, magenta cut line) ----------
def single_lid(cutline=True):
    s = LID_D + 2 * BLEED
    c = s / 2
    body = lid_art(c, c) + (cut_circle(c, c, LID_D / 2) if cutline else "")
    return svg_mm(body, s, s)

def single_body(cutline=True):
    w, h = BODY_W + 2 * BLEED, BODY_H + 2 * BLEED
    body = body_art(BLEED, BLEED) + (cut_rect(BLEED, BLEED, BODY_W, BODY_H, 3) if cutline else "")
    return svg_mm(body, w, h)

def single_seal(cutline=True):
    w, h = SEAL_W + 2 * BLEED, SEAL_H + 2 * BLEED
    body = seal_art(BLEED, BLEED) + (cut_rect(BLEED, BLEED, SEAL_W, SEAL_H, 2) if cutline else "")
    return svg_mm(body, w, h)

# ---------- A4 sheets (kiss-cut layout, 1.5 mm bleed into 4 mm gaps) ----------
def sheet_body_seal():
    o = ['<rect width="210" height="297" fill="#FFFFFF"/>']
    n = 0
    for i in range(3):
        x, y = 10, 12 + i * (BODY_H + 6)
        n += 1
        o.append(clip(f"cb{n}", f'<rect x="{x-1.5}" y="{y-1.5}" width="{BODY_W+3}" height="{BODY_H+3}" rx="4"/>', body_art(x, y, 1.5)))
        o.append(cut_rect(x, y, BODY_W, BODY_H, 3))
    for i in range(8):
        col, row = i % 2, i // 2
        x, y = 166 + col * 20, 12 + row * 64
        art = seal_art(0, 0, 1.5)
        g = f'<g transform="translate({x+SEAL_H},{y}) rotate(90)">{art}{cut_rect(0, 0, SEAL_W, SEAL_H, 2)}</g>'
        o.append(g)
    o.append(t("dmsans", "Label badan 150 × 70 mm  ·  Seal 60 × 15 mm  ·  Garisan pink = garisan potong (jangan cetak)", 2.4, 105, 290, "#999999", anchor="middle"))
    return svg_mm("".join(o), 210, 297)

def sheet_lids():
    o = ['<rect width="210" height="297" fill="#FFFFFF"/>']
    for i in range(12):
        col, row = i % 3, i // 3
        cx, cy = 37 + col * 68, 42 + row * 68
        o.append(lid_art(cx, cy, 1.5))
        o.append(cut_circle(cx, cy, LID_D / 2))
    o.append(t("dmsans", "Stiker penutup Ø 62 mm  ·  Garisan pink = garisan potong (jangan cetak)", 2.4, 105, 290, "#999999", anchor="middle"))
    return svg_mm("".join(o), 210, 297)

# ---------- mockup: front view of the jar + top view of the lid ----------
def mockup():
    k = 3.2  # px per mm
    W, H = 640, 440
    o = [f'<rect width="{W}" height="{H}" fill="#EADCC6"/>']
    # jar front
    jx, jy, jw, jh = 70, 70, 65 * k, 90 * k * 0.95
    o.append(f'<ellipse cx="{jx+jw/2}" cy="{jy+jh+22}" rx="{jw*0.6}" ry="10" fill="#000" opacity="0.12"/>')
    o.append(f'<rect x="{jx-4}" y="{jy-34}" width="{jw+8}" height="38" rx="6" fill="#F4F1EC" stroke="#CFC6B8" stroke-width="2"/>')
    o.append(f'<rect x="{jx}" y="{jy}" width="{jw}" height="{jh+20}" rx="16" fill="#FFFFFF" opacity="0.35" stroke="#CFC6B8" stroke-width="2"/>')
    for i in range(4):  # stacked roll slices inside
        sy = jy + 20 + i * 70
        o.append(f'<rect x="{jx+8}" y="{sy}" width="{jw-16}" height="64" rx="10" fill="{BROWN}"/>')
        for j in range(5):
            o.append(f'<rect x="{jx+18+j*34}" y="{sy+10+(j%2)*22}" width="26" height="9" rx="2" fill="{CREAM}" opacity="0.9" transform="rotate({(-8,6,-4,9,-6)[j]} {jx+30+j*34} {sy+20})"/>')
    # label: front 65 mm of the 150 mm label is visible, centred on the front panel
    lab_h = 70 * k * 0.95
    ly = jy + (jh + 20 - lab_h) / 2
    lab = body_art(0, 0, 0)
    o.append(f'<clipPath id="mfront"><rect x="{jx}" y="{ly}" width="{jw}" height="{lab_h}"/></clipPath>'
             f'<g clip-path="url(#mfront)"><g transform="translate({jx - (75 - 32.5) * k},{ly}) scale({k},{k*0.95})">{lab}</g></g>')
    o.append(f'<rect x="{jx}" y="{ly}" width="{jw}" height="{lab_h}" fill="url(#shade)"/>')
    o.append('<defs><linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0.18"/>'
             '<stop offset="0.25" stop-color="#000" stop-opacity="0"/><stop offset="0.75" stop-color="#000" stop-opacity="0"/>'
             '<stop offset="1" stop-color="#000" stop-opacity="0.18"/></linearGradient></defs>')
    # lid top view
    cx, cy, r = 470, 190, 34 * k * 0.9
    o.append(f'<circle cx="{cx+6}" cy="{cy+8}" r="{r+10}" fill="#000" opacity="0.12"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r+10}" fill="#F4F1EC" stroke="#CFC6B8" stroke-width="2"/>')
    o.append(f'<g transform="translate({cx},{cy}) scale({k*0.9}) translate(0,0)">{lid_art(0, 0, 0)}</g>')
    o.append(t("dmsans", "Depan", 15, jx + jw / 2, H - 16, BROWN, anchor="middle"))
    o.append(t("dmsans", "Penutup (atas)", 15, cx, H - 16, BROWN, anchor="middle"))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(o)}</svg>'

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = {
        "stiker-penutup-62mm.svg": single_lid(),
        "label-badan-150x70mm.svg": single_body(),
        "seal-60x15mm.svg": single_seal(),
        "A4-label-badan-dan-seal.svg": sheet_body_seal(),
        "A4-stiker-penutup.svg": sheet_lids(),
    }
    for k, v in files.items():
        open(os.path.join(OUT, k), "w").write(v)
    open(os.path.join(OUT, "mockup-balang.svg"), "w").write(mockup())
    print("ok")
