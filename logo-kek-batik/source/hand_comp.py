from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
cut = Image.open("cut3_hand.png").convert("RGBA")
a = cut.getchannel("A")
closed = a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(15))
# only fill holes inside the subject, keep the outer edge from the model
inner = a.point(lambda v: 255 if v > 30 else 0).filter(ImageFilter.MinFilter(3))
from PIL import ImageChops
a2 = ImageChops.lighter(a, ImageChops.multiply(closed, closed.filter(ImageFilter.MinFilter(9))))
rgb = cut.convert("RGB")
rgb = ImageEnhance.Brightness(rgb).enhance(1.12)
rgb = ImageEnhance.Contrast(rgb).enhance(1.08)
rgb = ImageEnhance.Color(rgb).enhance(1.08)
cut = rgb.convert("RGBA"); cut.putalpha(a2)
W, H = 1080, 1350
CREAM, CREAM2 = (243, 230, 208), (234, 214, 186)
bg = Image.new("RGB", (W, H), CREAM)
grad = Image.linear_gradient("L").resize((W, H))
bg = Image.composite(Image.new("RGB", (W, H), CREAM2), bg, grad.point(lambda v: int(v * 0.55)))
spot = Image.new("L", (W, H), 0); ImageDraw.Draw(spot).ellipse((80, 250, 900, 1200), fill=120)
bg = Image.composite(Image.new("RGB", (W, H), (250, 242, 228)), bg, spot.filter(ImageFilter.GaussianBlur(160))).convert("RGBA")
k = 1.05
c = cut.resize((int(cut.width * k), int(cut.height * k)), Image.LANCZOS)
bg.alpha_composite(c, (-30, H - c.height + 60))
bg.convert("RGB").save("studio/studio-3-tangan.jpg", quality=94)
print("ok", c.size)
