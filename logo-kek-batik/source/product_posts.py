"""Branded IG product posts (1080x1350) from the enhanced photos. Usage: python3 product_posts.py OUTDIR"""
import os, sys, base64
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
OUT_DIR = sys.argv[1]
M = {"__name__": "jar2", "__file__": os.path.join(HERE, "jar_v2.py")}
_argv = sys.argv
sys.argv = [sys.argv[0], os.path.join(HERE, "pack_unused")]
exec(open(os.path.join(HERE, "jar_v2.py")).read(), M)
sys.argv = _argv
g = {k: v for k, v in M.items() if not k.startswith("__")}
globals().update(g)
OUT = OUT_DIR

W, H = 1080, 1350

def img(path):
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    return f'<image href="data:image/jpeg;base64,{b64}" x="0" y="0" width="{W}" height="{H}"/>'

def fade(y0, y1, top=True, col=CREAM, op=0.97):
    gid = f"f{y0}{y1}{int(top)}"
    a, b = (op, 0) if top else (0, op)
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{col}" stop-opacity="{a}"/><stop offset="0.55" stop-color="{col}" stop-opacity="{(a+b)/2 if top else b*0.85}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="{b}"/></linearGradient></defs>'
            f'<rect x="0" y="{y0}" width="{W}" height="{y1-y0}" fill="url(#{gid})"/>')

def brand_row(cx, y, size=40, col=BROWN):
    w = width("fraunces", "Batik Roll Bites", size)
    s = size * 1.25
    x0 = cx - (w + s + 14) / 2
    return batik_slice(x0 + s / 2, y - size * 0.34, s, BROWN, CREAM, outline=CREAM if col != BROWN else None) + t("fraunces", "Batik Roll Bites", size, x0 + s + 14, y, col)

def seal_on_jar(cx, top, pxmm, skirt_mm):
    # flat seal strip on the jar front with a little cylinder shading
    M["SKIRT"] = skirt_mm
    M["STRIP_H"] = skirt_mm + 42
    art = strip_art(0, 0, 0)
    wpx = STRIP_W * pxmm
    x = cx - wpx / 2
    sid = f"sh{int(cx)}"
    return (f'<g transform="translate({x+3},{top+5}) scale({pxmm})" opacity="0.25"><rect width="{STRIP_W}" height="{M["STRIP_H"]}" rx="1.5" fill="#000"/></g>'
            f'<g transform="translate({x},{top}) scale({pxmm})"><clipPath id="c{sid}"><rect width="{STRIP_W}" height="{M["STRIP_H"]}" rx="1.5"/></clipPath>'
            f'<g clip-path="url(#c{sid})">{art}</g></g>'
            f'<defs><linearGradient id="{sid}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0.18"/>'
            f'<stop offset="0.3" stop-color="#fff" stop-opacity="0.08"/><stop offset="0.7" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="0.2"/></linearGradient></defs>'
            f'<rect x="{x}" y="{top}" width="{wpx}" height="{M["STRIP_H"]*pxmm}" rx="{1.5*pxmm}" fill="url(#{sid})"/>')

def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>'

def post_hero(seal_cfg):
    o = [img(os.path.join(HERE, "photo/e1.jpg")), fade(0, 240, top=True, op=0.9)]
    for cx, top, pxmm, skirt in seal_cfg:
        o.append(seal_on_jar(cx, top, pxmm, skirt))
    o.append(fade(1060, H, top=False, op=1))
    o.append(brand_row(W / 2, 1230, 44))
    o.append(t("dmsans", "KEK BATIK GULUNG  ·  TANPA TELUR", 24, W / 2, 1290, MID, tracking=0.3, anchor="middle"))
    return svg("".join(o))

def post_escape():
    o = [img(os.path.join(HERE, "photo/e2.jpg")), fade(0, 470, top=True, op=1)]
    o.append(t("dmsansbold", "BRB,", 26, W / 2, 120, MID, tracking=0.4, anchor="middle"))
    o.append(t("fraunces", "on a sweet escape.", 84, W / 2, 215, BROWN, anchor="middle"))
    o.append(fade(1180, H, top=False, op=0.95))
    o.append(brand_row(W / 2, 1300, 34))
    return svg("".join(o))

def post_hand():
    o = [img(os.path.join(HERE, "photo/e3.jpg")), fade(1050, H, top=False, op=1)]
    o.append(t("fraunces", "Sekali gigit, terus escape.", 60, W / 2, 1225, BROWN, anchor="middle"))
    o.append(t("dmsans", "@batikrollbites_brb", 26, W / 2, 1285, MID, tracking=0.08, anchor="middle"))
    return svg("".join(o))

def post_top():
    o = [img(os.path.join(HERE, "photo/e4.jpg")), fade(0, 300, top=True, op=0.9)]
    o.append(t("fraunces", "Gulung, potong, simpan sejuk.", 58, W / 2, 140, BROWN, anchor="middle"))
    o.append(t("dmsans", "CLASSIC  ·  TANPA TELUR  ·  SAIZ BITES", 24, W / 2, 195, MID, tracking=0.3, anchor="middle"))
    o.append(fade(1180, H, top=False, op=0.9))
    o.append(brand_row(W / 2, 1300, 34))
    return svg("".join(o))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    # seal positions measured on e1: (jar centre x, lid top y, px per mm, lid height mm)
    SEALS = [(314, 248, 6.7, 21), (776, 240, 6.7, 21)]
    files = {"produk-1-hero-seal.svg": post_hero(SEALS), "produk-2-sweet-escape.svg": post_escape(),
             "produk-3-lifestyle.svg": post_hand(), "produk-4-dari-atas.svg": post_top()}
    for k, v in files.items():
        open(os.path.join(OUT, k), "w").write(v)
    print("ok")
