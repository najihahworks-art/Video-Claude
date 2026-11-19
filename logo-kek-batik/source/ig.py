"""Instagram plan for @batikrollbites_brb: profile mockup, 5 highlight covers, 9-post grid (branded graphics + photo briefs).
Usage: python3 ig.py OUTDIR"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = sys.argv[1]
M = {"__name__": "mascot", "__file__": os.path.join(HERE, "mascot.py")}
_argv = sys.argv
exec(open(os.path.join(HERE, "mascot.py")).read(), M)
sys.argv = _argv
globals().update({k: v for k, v in M.items() if not k.startswith("__")})
OUTDIR = sys.argv[1]

INK = "#262626"
GREY = "#737373"
LINE = "#DBDBDB"
TAN2 = "#D9B68F"

def svg_px(body, w, h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'

def para_c(font, text, size, cx, y, maxw, fill, lead=1.3):
    out = []
    for i, ln in enumerate(wrap(font, text, size, maxw)):
        out.append(t(font, ln, size, cx, y + i * size * lead, fill, anchor="middle"))
    return "".join(out)

# ---------------- branded posts (1080 x 1350) ----------------
W, H = 1080, 1350

def post_why():
    o = [f'<rect width="{W}" height="{H}" fill="{CREAM}"/>']
    o.append(t("dmsansbold", "KENAPA KEK BATIK GULUNG?", 30, W / 2, 170, MID, tracking=0.25, anchor="middle"))
    o.append(t("fraunces", "Sekali gigit,", 104, W / 2, 330, BROWN, anchor="middle"))
    o.append(t("fraunces", "terus escape.", 104, W / 2, 450, BROWN, anchor="middle"))
    pts = [("Saiz bites", "Dipotong kecil, tak perlu pisau, tak bersepah."),
           ("Tanpa telur", "Resepi tanpa telur, rasa coklat pekat macam selalu."),
           ("Simpan sejuk", "Keluar dari peti sejuk, terus makan. Paling sedap sejuk.")]
    for i, (h, d) in enumerate(pts):
        y = 600 + i * 210
        o.append(batik_slice(220, y + 40, 110, BROWN, CREAM))
        o.append(t("fraunces", h, 54, 320, y + 35, BROWN))
        for j, ln in enumerate(wrap("dmsans", d, 30, 640)):
            o.append(t("dmsans", ln, 30, 320, y + 85 + j * 40, BROWN))
    o.append(t("dmsans", "brb, on a sweet escape", 30, W / 2, 1270, MID, anchor="middle"))
    return svg_px("".join(o), W, H)

def post_menu():
    o = [f'<rect width="{W}" height="{H}" fill="{BROWN}"/>']
    o.append(t("dmsansbold", "MENU", 32, W / 2, 170, TAN2, tracking=0.4, anchor="middle"))
    o.append(t("fraunces", "Tiga perisa,", 110, W / 2, 320, CREAM, anchor="middle"))
    o.append(t("fraunces", "satu sweet escape.", 96, W / 2, 445, CREAM, anchor="middle"))
    items = [("Classic", "Coklat pekat & biskut Marie, macam resepi rumah."),
             ("Magnum", "Bersalut coklat tebal. Rangup di luar, lembut di dalam."),
             ("Hazelnut", "Coklat hazelnut dengan kacang hazelnut rangup.")]
    for i, (n, d) in enumerate(items):
        y = 590 + i * 200
        o.append(f'<rect x="120" y="{y}" width="840" height="170" rx="24" fill="{CREAM}"/>')
        o.append(t("fraunces", n, 60, 170, y + 78, BROWN))
        o.append(t("dmsans", d, 27, 170, y + 128, BROWN))
        o.append(t("dmsansbold", "RM __", 40, 910, y + 80, MID, anchor="start") if False else t("dmsansbold", "RM __", 40, 910 - width("dmsansbold", "RM __", 40), y + 78, MID))
    o.append(t("dmsans", "Balang 6.5 cm · tanpa telur · simpan sejuk", 28, W / 2, 1250, TAN2, anchor="middle"))
    return svg_px("".join(o), W, H)

def post_rolly():
    o = [f'<rect width="{W}" height="{H}" fill="{CREAM}"/>', f'<defs>{sticker_filter("pr", 14)}</defs>']
    o.append(t("dmsansbold", "KENALKAN", 32, W / 2, 170, MID, tracking=0.4, anchor="middle"))
    o.append(t("fraunces", "Rolly", 150, W / 2, 330, BROWN, anchor="middle"))
    o.append(f'<g filter="url(#pr)">{p_wave(W / 2 - 50, 800, 360)}</g>')
    o.append(para_c("dmsans", "Keratan kek batik yang selalu cakap “brb” bila nak lari sekejap dari stress. Nampak dia, maksudnya masa untuk sweet escape.", 34, W / 2, 1110, 820, BROWN))
    return svg_px("".join(o), W, H)

def post_order():
    o = [f'<rect width="{W}" height="{H}" fill="{BROWN}"/>']
    o.append(t("dmsansbold", "CARA ORDER", 32, W / 2, 170, TAN2, tracking=0.4, anchor="middle"))
    o.append(t("fraunces", "Senang je.", 120, W / 2, 330, CREAM, anchor="middle"))
    steps = [("1", "DM atau WhatsApp", "Klik link di bio."),
             ("2", "Pilih perisa & kuantiti", "Classic, Magnum atau Hazelnut."),
             ("3", "COD Perlis / Pos", "Pos seluruh Malaysia, dibungkus sejuk.")]
    for i, (n, h, d) in enumerate(steps):
        y = 500 + i * 220
        o.append(f'<circle cx="190" cy="{y+60}" r="62" fill="{CREAM}"/>')
        o.append(t("dmsansbold", n, 64, 190, y + 83, BROWN, anchor="middle"))
        o.append(t("fraunces", h, 54, 290, y + 55, CREAM))
        o.append(t("dmsans", d, 30, 290, y + 105, TAN2))
    o.append(f'<rect x="300" y="1170" width="480" height="90" rx="45" fill="{CREAM}"/>')
    o.append(t("dmsansbold", "Order sekarang", 36, W / 2, 1228, BROWN, anchor="middle"))
    return svg_px("".join(o), W, H)

PHOTOS = {
    1: ("Lifestyle", "Tangan ambil satu bite dari balang, sebelah kopi. Cahaya pagi dari tingkap."),
    3: ("Close-up keratan", "Dekat-dekat pada corak biskut. Latar krim atau kain linen."),
    5: ("3 perisa", "Tiga balang sebaris, satu keratan setiap perisa di depan."),
    7: ("Behind the scenes", "Tangan menggulung kek batik dalam plastik. Dapur bersih."),
    9: ("Hero launch", "Satu balang berstiker di tengah, beberapa bites di sekeliling."),
}

def photo_tile(n):
    # stand-in for a real product photo: warm backdrop, stacked roll slices, brief text
    title, brief = PHOTOS[n]
    o = [f'<rect width="{W}" height="{H}" fill="#E7D3B8"/>',
         f'<rect y="{H*0.62}" width="{W}" height="{H*0.38}" fill="#D8BE9C"/>']
    import random
    rnd = random.Random(n)
    for i in range(5):
        cx, cy, s = 260 + i * 140 + rnd.randint(-30, 30), 760 + rnd.randint(-80, 60), rnd.randint(170, 260)
        o.append(f'<ellipse cx="{cx+10}" cy="{cy+s*0.46}" rx="{s*0.45}" ry="{s*0.1}" fill="#000" opacity="0.12"/>')
        o.append(batik_slice(cx, cy, s, BROWN, CREAM))
    o.append(f'<rect x="60" y="60" width="{W-120}" height="200" rx="24" fill="#FFFFFF" opacity="0.85"/>')
    o.append(t("dmsansbold", f"FOTO #{n} · {title.upper()}", 32, 100, 130, BROWN, tracking=0.12))
    for i, ln in enumerate(wrap("dmsans", brief, 30, W - 200)[:2]):
        o.append(t("dmsans", ln, 30, 100, 185 + i * 40, BROWN))
    return svg_px("".join(o), W, H)

GRID = {1: lambda: photo_tile(1), 2: post_order, 3: lambda: photo_tile(3),
        4: post_rolly, 5: lambda: photo_tile(5), 6: post_menu,
        7: lambda: photo_tile(7), 8: post_why, 9: lambda: photo_tile(9)}

# ---------------- highlight covers (1080 x 1920, art in centre circle) ----------------
HL = [("MENU", None), ("ORDER", p_sign), ("TESTI", p_yum), ("POS", p_parcel), ("BTS", p_run)]

def hl_art(cx, cy, r, name, fn):
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}"/>']
    if fn is None:
        o.append(batik_slice(cx, cy, r * 1.15, BROWN, CREAM))
    else:
        o.append(fn(cx, cy + r * 0.12, r * 0.95))
    return f'<clipPath id="hl{name}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#hl{name})">{"".join(o)}</g>'

def hl_cover(name, fn):
    return svg_px(f'<rect width="1080" height="1920" fill="{CREAM}"/>' + hl_art(540, 960, 420, name, fn), 1080, 1920)

# ---------------- profile mockup ----------------
def profile():
    PW = 1080
    o = []
    y = 0
    o.append(f'<rect width="{PW}" height="2350" fill="#FFFFFF"/>')
    o.append(t("dmsansbold", "batikrollbites_brb", 46, PW / 2, 120, INK, anchor="middle"))
    # avatar
    o.append(f'<circle cx="170" cy="300" r="118" fill="{BROWN}"/>')
    o.append(batik_slice(170, 300, 180, BROWN, CREAM, outline=CREAM))
    # name + stats
    o.append(t("dmsansbold", "Kek Batik Gulung | Batik Roll Bites", 34, 330, 250, INK))
    for i, (n, l) in enumerate([("9", "posts"), ("8", "followers"), ("14", "following")]):
        x = 330 + i * 230
        o.append(t("dmsansbold", n, 44, x, 330, INK))
        o.append(t("dmsans", l, 32, x, 375, INK))
    bio = ["Kek batik gulung mini. Sekali gigit, terus escape.",
           "Tanpa telur  ·  Classic | Magnum | Hazelnut",
           "Perlis  ·  COD & pos seluruh Malaysia",
           "Order di WhatsApp, klik link bawah",
           "brb, on a sweet escape."]
    by = 480
    for i, ln in enumerate(bio):
        o.append(t("dmsans", ln, 34, 60, by + i * 50, INK))
    o.append(t("dmsansbold", "wa.me/60XXXXXXXXX", 32, 60, by + 5 * 50 + 10, "#00376B"))
    by += 5 * 50 + 70
    for i, lab in enumerate(["Edit profile", "Share profile"]):
        o.append(f'<rect x="{60+i*490}" y="{by}" width="470" height="84" rx="16" fill="#EFEFEF"/>')
        o.append(t("dmsansbold", lab, 32, 60 + i * 490 + 235, by + 54, INK, anchor="middle"))
    # highlights
    hy = by + 220
    for i, (name, fn) in enumerate(HL):
        cx = 140 + i * 200
        o.append(f'<circle cx="{cx}" cy="{hy}" r="86" fill="none" stroke="{LINE}" stroke-width="3"/>')
        o.append(hl_art(cx, hy, 78, name + "p", fn))
        o.append(t("dmsans", name.capitalize() if name != "BTS" else "BTS", 28, cx, hy + 135, INK, anchor="middle"))
    # grid (3:4 tiles)
    gy = hy + 210
    o.append(f'<line x1="0" y1="{gy-20}" x2="{PW}" y2="{gy-20}" stroke="{LINE}" stroke-width="2"/>')
    tw, th, gap = (PW - 6) / 3, (PW - 6) / 3 * 4 / 3, 3
    for i in range(9):
        r, c = i // 3, i % 3
        x, yy = c * (tw + gap), gy + r * (th + gap)
        inner = GRID[i + 1]()
        inner = inner[inner.index(">") + 1: inner.rindex("</svg>")]
        # IG profile grid shows 4:5 posts cropped to 3:4 (sides trimmed)
        sc = th / H
        ox = (W * sc - tw) / 2
        o.append(f'<clipPath id="g{i}"><rect x="{x}" y="{yy}" width="{tw}" height="{th}"/></clipPath>'
                 f'<g clip-path="url(#g{i})"><g transform="translate({x-ox},{yy}) scale({sc})">{inner}</g></g>')
    total = gy + 3 * (th + gap)
    return svg_px("".join(o).replace('height="2350"', f'height="{total}"'), PW, int(total))

if __name__ == "__main__":
    os.makedirs(os.path.join(OUTDIR, "post"), exist_ok=True)
    os.makedirs(os.path.join(OUTDIR, "highlight"), exist_ok=True)
    for n, fn in GRID.items():
        kind = "foto" if n in PHOTOS else "grafik"
        open(os.path.join(OUTDIR, "post", f"post-{n}-{kind}.svg"), "w").write(fn())
    for name, fn in HL:
        open(os.path.join(OUTDIR, "highlight", f"highlight-{name.lower()}.svg"), "w").write(hl_cover(name, fn))
    open(os.path.join(OUTDIR, "profil-mockup.svg"), "w").write(profile())
    print("ok")
