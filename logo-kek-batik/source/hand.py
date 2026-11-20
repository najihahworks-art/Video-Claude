from PIL import Image, ImageFilter, ImageChops
import colorsys
src = Image.open("../photo/p3.jpg").convert("RGB")
jar = Image.open("cut3_birefnet-general.png").convert("RGBA").getchannel("A")
W, H = src.size
skin = Image.new("L", src.size, 0)
px, sp = src.load(), skin.load()
for y in range(600, H):
    for x in range(0, 420):
        r, g, b = px[x, y]
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if (h < 0.11 or h > 0.95) and 0.18 < s < 0.75 and v > 0.25 and r > g > b * 0.9 and r - b > 25:
            sp[x, y] = 255
# clean: close holes, keep the big blob touching the left edge
skin = skin.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MedianFilter(7))
from collections import deque
lab = skin.load(); keep = Image.new("L", src.size, 0); kp = keep.load()
q = deque((0, y) for y in range(600, H) if lab[0, y] > 128)
seen = set(q)
while q:
    x, y = q.popleft(); kp[x, y] = 255
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        nx, ny = x+dx, y+dy
        if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen and lab[nx, ny] > 128:
            seen.add((nx, ny)); q.append((nx, ny))
keep = keep.filter(ImageFilter.GaussianBlur(1.5))
alpha = ImageChops.lighter(jar, keep)
out = src.convert("RGBA"); out.putalpha(alpha)
out.save("cut3_hand.png")
c = Image.new("RGBA", src.size, (214, 40, 120, 255)); c.alpha_composite(out)
c.convert("RGB").resize((414, 736)).save("cmp3c.png")
print("ok")
