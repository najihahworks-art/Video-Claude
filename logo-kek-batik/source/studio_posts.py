"""Text/brand overlays on the studio (background-removed) photos. Usage: python3 studio_posts.py OUTDIR"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = sys.argv[1]
P = {"__name__": "pp", "__file__": os.path.join(HERE, "product_posts.py")}
exec(open(os.path.join(HERE, "product_posts.py")).read(), P)
img, fade, brand_row, svg, t, MID, BROWN, CREAM, seal_on_jar = (P[k] for k in
    ["img", "fade", "brand_row", "svg", "t", "MID", "BROWN", "CREAM", "seal_on_jar"])
W, H = 1080, 1350
S = lambda n: os.path.join(HERE, "bgrm/studio", f"studio-{n}.jpg")

def s1():
    o = [img(S(1))]
    o.append(brand_row(W / 2, 120, 46))
    o.append(t("dmsans", "KEK BATIK GULUNG  ·  TANPA TELUR", 24, W / 2, 175, MID, tracking=0.3, anchor="middle"))
    o.append(t("fraunces", "Sekali gigit, terus escape.", 54, W / 2, 1185, CREAM, anchor="middle"))
    o.append(t("dmsans", "@batikrollbites_brb", 26, W / 2, 1255, "#D9B68F", tracking=0.08, anchor="middle"))
    return svg("".join(o))

def s2():
    o = [img(S(2))]
    o.append(t("dmsansbold", "BRB,", 26, W / 2, 130, MID, tracking=0.4, anchor="middle"))
    o.append(t("fraunces", "on a sweet escape.", 84, W / 2, 225, BROWN, anchor="middle"))
    o.append(P["brand_row"](W / 2, 1230, 40, col=CREAM))
    return svg("".join(o))

LIDS = [(345, 590, 190), (733, 600, 195), (502, 945, 205)]  # jar centre x, y, outer radius px

def lid_stickers():
    out = []
    for i, (cx, cy, r) in enumerate(LIDS):
        k = (2 * r) / 65.0          # px per mm (jar Ø65 mm)
        art = P["lid_art"](0, 0, 0)
        out.append(f'<g transform="translate({cx+4},{cy+6}) scale({k})" opacity="0.18"><circle r="31" fill="#000"/></g>')
        out.append(f'<g transform="translate({cx},{cy}) scale({k})">{art}</g>')
        out.append(f'<defs><radialGradient id="gl{i}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity="0.22"/>'
                   f'<stop offset="0.5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.12"/></radialGradient></defs>'
                   f'<circle cx="{cx}" cy="{cy}" r="{31*k}" fill="url(#gl{i})"/>')
    return "".join(out)

def s4():
    o = [img(S(4)), lid_stickers()]
    o.append(t("fraunces", "Gulung, potong, simpan sejuk.", 58, W / 2, 130, BROWN, anchor="middle"))
    o.append(t("dmsans", "CLASSIC  ·  TANPA TELUR  ·  SAIZ BITES", 24, W / 2, 185, MID, tracking=0.3, anchor="middle"))
    o.append(brand_row(W / 2, 1300, 34))
    return svg("".join(o))

def s3():
    o = [img(S("3-tangan"))]
    x = 640
    o.append(t("dmsansbold", "BRB,", 26, x, 360, MID, tracking=0.4))
    o.append(t("fraunces", "Sekali gigit,", 66, x, 450, BROWN))
    o.append(t("fraunces", "terus escape.", 66, x, 530, BROWN))
    o.append(t("dmsans", "Kek batik gulung mini", 28, x, 600, MID))
    o.append(t("dmsans", "tanpa telur, simpan sejuk.", 28, x, 642, MID))
    o.append(brand_row(W - 230, 1290, 34))
    o.append(t("dmsans", "@batikrollbites_brb", 24, W - 230, 1330, MID, anchor="middle"))
    return svg("".join(o))

os.makedirs(OUTDIR, exist_ok=True)
for name, fn in [("studio-1-hero", s1), ("studio-2-sweet-escape", s2), ("studio-3-dari-atas", s4), ("studio-4-tangan", s3)]:
    open(os.path.join(OUTDIR, name + ".svg"), "w").write(fn())
print("ok")
