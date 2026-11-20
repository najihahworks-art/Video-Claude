import sys
from PIL import Image, ImageEnhance, ImageFilter, ImageStat, ImageOps
# (white-reference box on the tablecloth, crop top for a 4:5 frame)
CFG = {1: ((100, 1250, 700, 1400), 280), 2: ((60, 1200, 780, 1400), 110),
       3: ((520, 1250, 800, 1450), 260), 4: ((40, 100, 260, 420), 300)}
TARGET = (246, 242, 235)   # warm white for the cloth
def enhance(i):
    im = Image.open(f"photo/p{i}.jpg").convert("RGB")
    box, top = CFG[i]
    ref = ImageStat.Stat(im.crop(box)).mean
    gains = [TARGET[c] / max(ref[c], 1) for c in range(3)]
    gains = [min(g, 1.6) for g in gains]
    r, g, b = im.split()
    im = Image.merge("RGB", [ch.point(lambda v, k=k: min(255, v * k)) for ch, k in zip((r, g, b), gains)])
    im = ImageEnhance.Contrast(im).enhance(1.12)
    im = ImageEnhance.Color(im).enhance(1.12)
    im = im.crop((0, top, 828, top + 1035))
    im = im.resize((1080, 1350), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    im.save(f"photo/e{i}.jpg", quality=94)
    print(i, [round(x, 2) for x in gains])
for i in CFG: enhance(i)
