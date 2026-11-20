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

def s4():
    o = [img(S(4))]
    o.append(t("fraunces", "Gulung, potong, simpan sejuk.", 58, W / 2, 130, BROWN, anchor="middle"))
    o.append(t("dmsans", "CLASSIC  ·  TANPA TELUR  ·  SAIZ BITES", 24, W / 2, 185, MID, tracking=0.3, anchor="middle"))
    o.append(brand_row(W / 2, 1300, 34))
    return svg("".join(o))

os.makedirs(OUTDIR, exist_ok=True)
for name, fn in [("studio-1-hero", s1), ("studio-2-sweet-escape", s2), ("studio-3-dari-atas", s4)]:
    open(os.path.join(OUTDIR, name + ".svg"), "w").write(fn())
print("ok")
