"""Put background-removed jars on a brb-themed studio background (1080x1350). Usage: python3 -I studio.py OUTDIR"""
import sys, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
CREAM = (243, 230, 208)
CREAM2 = (234, 214, 186)
BROWN = (74, 44, 29)

def fix_lids_p2(cut):
    """Model dropped the clear lids in photo 2: add them back from the original with a hand-drawn mask."""
    src = Image.open("../photo/p2.jpg").convert("RGBA")
    m = Image.new("L", src.size, 0)
    d = ImageDraw.Draw(m)
    for (x0, x1, et, eb, bottom) in [(2, 395, 250, 330, 470), (400, 826, 262, 340, 470), (262, 615, 208, 262, 300)]:
        d.ellipse((x0, et, x1, eb), fill=255)
        d.rectangle((x0, (et + eb) // 2, x1, bottom), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    a = ImageChops.lighter(cut.getchannel("A"), m)
    src.putalpha(a)
    return src

def tidy(cut):
    rgb = cut.convert("RGB")
    rgb = ImageEnhance.Brightness(rgb).enhance(1.10)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.10)
    rgb = ImageEnhance.Color(rgb).enhance(1.10)
    out = rgb.convert("RGBA")
    out.putalpha(cut.getchannel("A"))
    return out.crop(cut.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())

def backdrop(kind):
    bg = Image.new("RGB", (W, H), CREAM)
    # soft vertical gradient
    grad = Image.linear_gradient("L").resize((W, H))
    bg = Image.composite(Image.new("RGB", (W, H), CREAM2), bg, grad.point(lambda v: int(v * 0.55)))
    d = ImageDraw.Draw(bg)
    if kind == "floor":
        # chocolate wave floor
        import math
        top = int(H * 0.74)
        pts = [(0, H)]
        for x in range(0, W + 1, 6):
            pts.append((x, top + 14 * math.sin(x / W * math.pi * 4)))
        pts.append((W, H))
        d.polygon(pts, fill=BROWN)
    else:
        # plain cream with a soft light spot in the middle
        spot = Image.new("L", (W, H), 0)
        ImageDraw.Draw(spot).ellipse((W * 0.1, H * 0.2, W * 0.9, H * 0.85), fill=120)
        bg = Image.composite(Image.new("RGB", (W, H), (250, 242, 228)), bg, spot.filter(ImageFilter.GaussianBlur(160)))
    return bg.convert("RGBA")

def place(bg, cut, height, cx, bottom, shadow=True):
    k = height / cut.height
    c = cut.resize((int(cut.width * k), int(cut.height * k)), Image.LANCZOS)
    x, y = int(cx - c.width / 2), int(bottom - c.height)
    if shadow == "drop":
        a = c.getchannel("A").point(lambda v: int(v * 0.28))
        sh = Image.new("RGBA", c.size, (60, 30, 15, 0)); sh.putalpha(a)
        layer = Image.new("RGBA", bg.size, (0, 0, 0, 0)); layer.alpha_composite(sh, (x + 14, y + 22))
        bg.alpha_composite(layer.filter(ImageFilter.GaussianBlur(14)))
    elif shadow:
        sh = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((x + c.width * 0.05, bottom - 22, x + c.width * 0.95, bottom + 26), fill=(40, 20, 10, 110))
        bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    bg.alpha_composite(c, (x, y))
    return bg

def main():
    c1 = tidy(Image.open("cut1.png").convert("RGBA"))
    c2 = tidy(fix_lids_p2(Image.open("cut2.png").convert("RGBA")))
    c4 = tidy(Image.open("cut4.png").convert("RGBA"))
    a = place(backdrop("floor"), c1, 760, W / 2, int(H * 0.79), shadow=False)
    a.convert("RGB").save(os.path.join(OUT, "studio-1.jpg"), quality=94)
    b = place(backdrop("floor"), c2, 720, W / 2, int(H * 0.80), shadow=False)
    b.convert("RGB").save(os.path.join(OUT, "studio-2.jpg"), quality=94)
    d = place(backdrop("plain"), c4, 760, W / 2, int(H * 0.86), shadow=False)
    d.convert("RGB").save(os.path.join(OUT, "studio-4.jpg"), quality=94)
    print("ok")

main()
