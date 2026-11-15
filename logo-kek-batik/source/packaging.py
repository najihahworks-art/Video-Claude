"""Batik Roll Bites packaging: one sleeve + one sticker sheet for all flavours (tick-box flavour).
All units are millimetres. Text is converted to outlines so printing needs no fonts.
Usage: python3 packaging.py OUTDIR
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
_argv = sys.argv
sys.argv = [sys.argv[0], os.path.join(HERE, "_unused")]
exec(open(os.path.join(HERE, "make_logos.py")).read().split("files = {")[0])
sys.argv = _argv
OUT = sys.argv[1]

# ---------------- business details (edit these) ----------------
INFO = {
    "company": "[NAMA SYARIKAT / PERNIAGAAN]",
    "ssm": "[No. SSM]",
    "address": "[Alamat penuh, poskod, negeri]",
    "phone": "[No. telefon]",
    "handle": "@batikrollbites_brb",
    "net_weight": "_____ g",
}
BASE_ING = ("Biskut Marie (tepung gandum, gula, minyak sayuran, agen penaik), coklat masakan, "
            "mentega, susu pekat manis, serbuk koko, gula, perisa vanila")
FLAVOURS = {
    "classic": dict(
        name="Classic", bg=CREAM, ink=BROWN, band=BROWN, band_ink=CREAM, accent=MID, ring=None,
        desc="Kek batik klasik: coklat pekat dan biskut Marie, macam resepi rumah.",
        ingredients=BASE_ING + ".",
        allergens="Mengandungi gandum (gluten), susu dan soya.",
    ),
    "magnum": dict(
        name="Magnum", bg="#2B1810", ink=CREAM, band="#C9A45C", band_ink="#2B1810", accent="#C9A45C", ring="#C9A45C",
        desc="Bersalut coklat tebal. Rangup di luar, lembut di dalam.",
        ingredients=BASE_ING + ", coklat salutan (gula, lemak sayuran, serbuk koko, susu tepung, lesitin soya).",
        allergens="Mengandungi gandum (gluten), susu dan soya.",
    ),
    "hazelnut": dict(
        name="Hazelnut", bg="#D9B68F", ink=BROWN, band=BROWN, band_ink="#D9B68F", accent="#6B3E22", ring=None,
        desc="Coklat hazelnut dengan kacang hazelnut rangup dalam setiap gigitan.",
        ingredients=BASE_ING + ", kacang hazelnut, sapuan coklat hazelnut.",
        allergens="Mengandungi gandum (gluten), susu, soya dan kacang hazelnut.",
    ),
}
FLAVOUR_NAMES = ["Classic", "Magnum", "Hazelnut"]
U = dict(
    bg=CREAM, ink=BROWN, band=BROWN, band_ink=CREAM, accent=MID, ring=None,
    ingredients=BASE_ING + ". Magnum: + coklat salutan (gula, lemak sayuran, serbuk koko, susu tepung, lesitin soya). "
                "Hazelnut: + kacang hazelnut, sapuan coklat hazelnut.",
    allergens="Mengandungi gandum (gluten), susu dan soya. Perisa Hazelnut juga mengandungi kacang hazelnut.",
)
STORAGE = "Simpan dalam peti sejuk (0-4°C). Paling sedap dimakan sejuk."

# ---------------- helpers ----------------
def t(font_name, text, size, x, y, fill, tracking=0.0, anchor="start"):
    el, w = text_el(font_name, text, size, x, y, fill, tracking=tracking, anchor=anchor)
    return el

def width(font_name, text, size, tracking=0.0):
    return text_path(font_name, text, size, tracking)[1]

def fit(font_name, text, size, maxw, tracking=0.0):
    w = width(font_name, text, size, tracking)
    return size if w <= maxw else size * maxw / w

def wrap(font_name, text, size, maxw):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if width(font_name, trial, size) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    return lines

def para(font_name, text, size, x, y, maxw, fill, lead=1.32):
    out, lines = [], wrap(font_name, text, size, maxw)
    for i, ln in enumerate(lines):
        out.append(t(font_name, ln, size, x, y + i * size * lead, fill))
    return "".join(out), y + len(lines) * size * lead

def labelled(label, body, size, x, y, maxw, ink, accent):
    out = [t("dmsansbold", label, size * 0.92, x, y, accent, tracking=0.08)]
    p, y2 = para("dmsans", body, size, x, y + size * 1.35, maxw, ink)
    out.append(p)
    return "".join(out), y2 + size * 0.55

def checkbox(x, y, s, label, font_name, size, ink, gap=1.4):
    """box with top-left at (x, y-s), label baseline at y; returns (svg, total width)"""
    box = f'<rect x="{x:.2f}" y="{y-s:.2f}" width="{s:.2f}" height="{s:.2f}" rx="{s*0.18:.2f}" fill="none" stroke="{ink}" stroke-width="{max(0.25, s*0.08):.2f}"/>'
    lw = width(font_name, label, size)
    return box + t(font_name, label, size, x + s + gap, y - (s - size * 0.72) / 2, ink), s + gap + lw

def checkbox_row(cx, y, s, font_name, size, ink, spacing):
    parts = [checkbox(0, 0, s, n, font_name, size, ink) for n in FLAVOUR_NAMES]
    total = sum(w for _, w in parts) + spacing * (len(parts) - 1)
    x = cx - total / 2
    out = []
    for el, w in parts:
        out.append(f'<g transform="translate({x:.2f},{y:.2f})">{el}</g>')
        x += w + spacing
    return "".join(out), total

def svg_mm(body, w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" '
            f'viewBox="0 0 {w} {h}">{body}</svg>')

def info_block(f, x, y, maxw, size, ink, accent):
    out = []
    for label, body in [
        ("RAMUAN / INGREDIENTS", f["ingredients"]),
        ("ALERGEN / ALLERGENS", f["allergens"]),
        ("SIMPANAN / STORAGE", STORAGE),
        ("DIBUAT OLEH / MANUFACTURED BY",
         f'{INFO["company"]} ({INFO["ssm"]}), {INFO["address"]}. Tel: {INFO["phone"]}'),
    ]:
        b, y = labelled(label, body, size, x, y, maxw, ink, accent)
        out.append(b)
    return "".join(out), y

def date_box(x, y, w, h, title, ink, size):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.2" fill="none" stroke="{ink}" stroke-width="0.3"/>'
            + t("dmsansbold", title, size, x + 2, y + size + 1.4, ink, tracking=0.06)
            + f'<line x1="{x+2}" y1="{y+h-2.2}" x2="{x+w-2}" y2="{y+h-2.2}" stroke="{ink}" stroke-width="0.2" stroke-dasharray="0.8 0.8"/>')

# ---------------- sleeve ----------------
# Container wrap: TOP 70 | FRONT 60 | BOTTOM 70 | BACK 60 | GLUE 10  (sleeve width 120 along the container)
B = 3.0
SW = 120.0
PANELS = [("TOP", 70), ("FRONT", 60), ("BOTTOM", 70), ("BACK", 60), ("GLUE", 10)]
SH = sum(h for _, h in PANELS)
W, H = SW + 2 * B, SH + 2 * B

def panel_y(name):
    y = B
    for n, h in PANELS:
        if n == name:
            return y, h
        y += h

def sleeve(f, guides=False):
    cx = B + SW / 2
    o = [f'<rect width="{W}" height="{H}" fill="{f["bg"]}"/>']

    # TOP: wave band + slice mark + flavour
    y0, h = panel_y("TOP")
    o.append(f'<g>{wave(y0 + 18, 2.2, W, 6, f["band"])}</g>')
    o.append(f'<rect x="0" y="0" width="{W}" height="{y0}" fill="{f["band"]}"/>')
    o.append(t("dmsans", "KEK BATIK GULUNG  ·  HOMEMADE", 2.6, cx, y0 + 10.5, f["band_ink"], tracking=0.3, anchor="middle"))
    o.append(batik_slice(B + 26, y0 + 44, 30, BROWN, CREAM, outline=f["ring"] or (CREAM if f["bg"] == BROWN else None)))
    o.append(t("dmsansbold", "PERISA / FLAVOUR", 2.4, B + 50, y0 + 30.5, f["accent"], tracking=0.2))
    for i, n in enumerate(FLAVOUR_NAMES):
        el, _ = checkbox(B + 50, y0 + 39.5 + i * 8.5, 5.2, n, "fraunces", 6.2, f["ink"], gap=3)
        o.append(el)

    # FRONT: wordmark
    y0, h = panel_y("FRONT")
    o.append(t("dmsans", "KEK BATIK  ·  HOMEMADE", 2.8, cx, y0 + 15, f["accent"], tracking=0.32, anchor="middle"))
    s = fit("fraunces", "Batik Roll Bites", 15, SW - 16)
    o.append(t("fraunces", "Batik Roll Bites", s, cx, y0 + 34, f["ink"], tracking=-0.01, anchor="middle"))
    o.append(f'<rect x="{cx-14}" y="{y0+40}" width="28" height="0.4" fill="{f["accent"]}"/>')
    o.append(t("dmsans", "brb, on a sweet escape", 3.6, cx, y0 + 48, f["ink"], tracking=0.03, anchor="middle"))

    # BOTTOM: product info (read by tipping the container forward)
    y0, h = panel_y("BOTTOM")
    lx, lw = B + 6, 72
    o.append(t("dmsansbold", "MAKLUMAT PRODUK", 2.6, lx, y0 + 8, f["ink"], tracking=0.15))
    blk, yend = info_block(f, lx, y0 + 13.5, lw, 2.1, f["ink"], f["accent"])
    if yend > y0 + h - 2:
        print("WARNING sleeve bottom overflow", round(yend - (y0 + h - 2), 1))
    o.append(blk)
    rx, rw = B + 84, 30
    o.append(date_box(rx, y0 + 5, rw, 12, "GUNA SEBELUM / BEST BY", f["ink"], 1.9))
    o.append(date_box(rx, y0 + 20, rw, 12, "NO. KELOMPOK / BATCH", f["ink"], 1.9))
    o.append(t("dmsansbold", "BERAT BERSIH", 2.0, rx, y0 + 39, f["accent"], tracking=0.08))
    o.append(t("dmsansbold", "NET WEIGHT", 2.0, rx, y0 + 41.8, f["accent"], tracking=0.08))
    o.append(t("fraunces", INFO["net_weight"], 5, rx, y0 + 48.5, f["ink"]))
    o.append(f'<rect x="{rx}" y="{y0+53}" width="{rw}" height="9.5" rx="4.75" fill="{f["ink"]}"/>')
    o.append(t("dmsansbold", "BUATAN MALAYSIA", 2.2, rx + rw / 2, y0 + 57.2, f["bg"], tracking=0.1, anchor="middle"))
    o.append(t("dmsans", "Made in Malaysia", 1.9, rx + rw / 2, y0 + 60.4, f["bg"], anchor="middle"))

    # BACK: rotated 180° so it reads upright when the container is turned around
    y0, h = panel_y("BACK")
    back = []
    back.append(t("fraunces", "be right back,", 7, cx, y0 + 17, f["ink"], anchor="middle"))
    back.append(t("fraunces", "on a sweet escape.", 7, cx, y0 + 26, f["ink"], anchor="middle"))
    p, yy = para("dmsans", "Kek batik gulung, dipotong saiz sekali gigit. Sejukkan, buka, dan nikmati rehat manis awak.",
                 3.0, B + 22, y0 + 34, SW - 44, f["ink"])
    back.append(p)
    back.append(t("dmsansbold", INFO["handle"], 3.0, cx, y0 + 50, f["accent"], anchor="middle"))
    back.append(t("dmsans", "Instagram  ·  TikTok  ·  Facebook  ·  Threads", 2.3, cx, y0 + 54, f["ink"], tracking=0.05, anchor="middle"))
    o.append(f'<g transform="rotate(180 {cx} {y0 + h/2})">{"".join(back)}</g>')

    if guides:
        g = []
        y = B
        for n, ph in PANELS:
            g.append(t("dmsansbold", n, 2.4, W + 3, y + ph / 2 + 1, "#E0457B"))
            y += ph
            if y < B + SH:
                g.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#E0457B" stroke-width="0.3" stroke-dasharray="1.5 1"/>')
        g.append(f'<rect x="{B}" y="{B}" width="{SW}" height="{SH}" fill="none" stroke="#2D9CDB" stroke-width="0.3"/>')
        gy, _ = panel_y("GLUE")
        g.append(f'<rect x="{B}" y="{gy}" width="{SW}" height="10" fill="#E0457B" fill-opacity="0.12"/>')
        g.append(t("dmsansbold", "GAM / GLUE", 2.4, B + SW / 2, gy + 6, "#E0457B", anchor="middle"))
        g.append(t("dmsans", "↻ dipusing 180°", 2.0, W + 3, panel_y("BACK")[0] + 35, "#E0457B"))
        return svg_mm("".join(o) + "".join(g), W + 30, H)
    return svg_mm("".join(o), W, H)

# ---------------- sticker sheet (A4) ----------------
def round_sticker(f, cx, cy, d=60):
    r = d / 2
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f["bg"]}"/>']
    o.append(batik_slice(cx, cy - 11, 21, BROWN, CREAM))
    o.append(t("fraunces", "Batik Roll Bites", fit("fraunces", "Batik Roll Bites", 5.6, d * 0.74), cx, cy + 6.5, f["ink"], anchor="middle"))
    row, rw = checkbox_row(cx, cy + 13.5, 2.6, "dmsans", 2.5, f["ink"], 2.4)
    if rw > 2 * (r * r - 15.5 ** 2) ** 0.5:
        print("WARNING round sticker row too wide", round(rw, 1))
    o.append(row)
    o.append(t("dmsans", "brb, on a sweet escape", 2.1, cx, cy + 20.5, f["accent"], anchor="middle"))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#BBBBBB" stroke-width="0.15"/>')
    return "".join(o)

def info_sticker(f, x, y, w=85, h=55):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{LIGHT}"/>']
    ink, acc = BROWN, MID
    o.append(t("fraunces", "Batik Roll Bites", 3.6, x + 4, y + 6.5, ink))
    for i, n in enumerate(FLAVOUR_NAMES):
        el, _ = checkbox(x + 36 + i * 15.5, y + 6.3, 2.4, n, "dmsans", 2.1, ink, gap=1.0)
        o.append(el)
    blk, yy = info_block(f, x + 4, y + 10.5, w - 8, 1.7, ink, acc)
    o.append(blk)
    by = y + h - 9.5
    o.append(date_box(x + 4, by, 25, 7.5, "BEST BY", ink, 1.6))
    o.append(date_box(x + 31, by, 22, 7.5, "BATCH", ink, 1.6))
    o.append(t("dmsansbold", f'Berat bersih: {INFO["net_weight"]}', 1.75, x + 56, by + 2.6, ink))
    o.append(t("dmsansbold", "BUATAN MALAYSIA", 1.75, x + 56, by + 5.4, ink, tracking=0.06))
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="none" stroke="#BBBBBB" stroke-width="0.15"/>')
    return "".join(o), yy

def sticker_sheet(f):
    o = ['<rect width="210" height="297" fill="#FFFFFF"/>']
    for row in range(2):
        for col in range(3):
            o.append(round_sticker(f, 37 + col * 68, 42 + row * 66))
    overflow = 0
    for row in range(2):
        for col in range(2):
            s, yy = info_sticker(f, 15 + col * 95, 150 + row * 62)
            overflow = max(overflow, yy - (150 + row * 62 + 55 - 10))
            o.append(s)
    o.append(t("dmsans", "Garisan kelabu = garisan potong. Cetak 100% (jangan 'fit to page').", 2.6, 105, 290, "#999999", anchor="middle"))
    if overflow > 0:
        print("WARNING info sticker overflow", f["name"], round(overflow, 1))
    return svg_mm("".join(o), 210, 297)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "sleeve.svg"), "w").write(sleeve(U))
    open(os.path.join(OUT, "sleeve-guide.svg"), "w").write(sleeve(U, guides=True))
    open(os.path.join(OUT, "stiker.svg"), "w").write(sticker_sheet(U))
    print("ok")
