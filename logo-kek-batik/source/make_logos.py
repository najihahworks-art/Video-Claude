import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FD = os.path.join(os.path.dirname(__file__), "fonts")
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

BROWN = "#4A2C1D"
MID = "#8A5A3B"
CREAM = "#F3E6D0"
LIGHT = "#FBF5EA"

_fonts = {}
def font(name):
    if name not in _fonts:
        _fonts[name] = TTFont(os.path.join(FD, name + ".ttf"))
    return _fonts[name]

def text_path(fname, text, size, tracking=0.0):
    """Return (svg path d, width, ascent-ish height) with baseline at y=0, x starting 0."""
    f = font(fname)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    s = size / upm
    hmtx = f["hmtx"]
    pen = SVGPathPen(gs)
    x = 0.0
    for i, ch in enumerate(text):
        gname = cmap.get(ord(ch))
        if gname is None:
            continue
        tp = TransformPen(pen, (s, 0, 0, -s, x, 0))
        gs[gname].draw(tp)
        x += hmtx[gname][0] * s
        if i < len(text) - 1:
            x += tracking * size
    return pen.getCommands(), x

def text_el(fname, text, size, cx, baseline, fill, tracking=0.0, anchor="middle"):
    d, w = text_path(fname, text, size, tracking)
    x0 = cx - w / 2 if anchor == "middle" else cx
    return f'<path transform="translate({x0:.1f},{baseline:.1f})" fill="{fill}" d="{d}"/>', w

def spiral(cx, cy, r_max, turns, stroke, color):
    pts = []
    n = 400
    r_min = stroke * 0.35
    for i in range(n + 1):
        t = i / n
        a = t * turns * 2 * math.pi
        r = r_min + (r_max - r_min) * t
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round"/>'

def wave(y, amp, w, n, fill, top=True):
    # wavy edge across width w at height y; fills area above (top=True)
    seg = w / n
    d = f"M0,{y:.1f}"
    for i in range(n):
        x1 = i * seg
        d += f" C{x1+seg*0.35:.1f},{y-amp:.1f} {x1+seg*0.65:.1f},{y+amp:.1f} {x1+seg:.1f},{y:.1f}" if i % 2 == 0 else \
             f" C{x1+seg*0.35:.1f},{y+amp:.1f} {x1+seg*0.65:.1f},{y-amp:.1f} {x1+seg:.1f},{y:.1f}"
    d += f" L{w},0 L0,0 Z" if top else f" L{w},{w} L0,{w} Z"
    return f'<path d="{d}" fill="{fill}"/>'

def svg(body, w=1200, h=1200, bg=None):
    bgel = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{bgel}{body}</svg>'

def save(name, content):
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(content)

# ---------- Concept A: Chunky Groovy ----------
def concept_a(bg, fg, band):
    b = []
    b.append(wave(250, 38, 1200, 6, band))
    t, _ = text_el("dmsans", "KEK BATIK  ·  HOMEMADE", 34, 600, 170, bg if band == fg else fg, tracking=0.32)
    b.append(t)
    t, _ = text_el("bagel", "batik", 330, 600, 680, fg, tracking=-0.02)
    b.append(t)
    t, _ = text_el("bagel", "roll bites", 170, 600, 880, fg, tracking=0.0)
    b.append(t)
    # little biscuit squares
    for (x, y, r) in [(250, 990, -12), (600, 1010, 6), (950, 990, 14)]:
        b.append(f'<rect x="{x-18}" y="{y-18}" width="36" height="36" rx="8" fill="{MID}" transform="rotate({r} {x} {y})"/>')
    return svg("".join(b), bg=bg)

def concept_a_icon(bg, fg):
    b = [wave(330, 40, 1200, 6, fg)]
    t, _ = text_el("bagel", "brb", 420, 600, 860, fg, tracking=-0.02)
    b.append(t)
    return svg("".join(b), bg=bg)

# ---------- Concept B: Soft Serif ----------
def concept_b(bg, fg):
    b = []
    b.append(spiral(600, 300, 120, 3.2, 30, fg))
    t, _ = text_el("fraunces", "Batik Roll", 190, 600, 680, fg, tracking=-0.02)
    b.append(t)
    t, _ = text_el("fraunces", "Bites", 190, 600, 860, fg, tracking=-0.02)
    b.append(t)
    b.append(f'<rect x="470" y="940" width="260" height="4" fill="{MID}"/>')
    t, _ = text_el("dmsans", "KEK BATIK HOMEMADE", 34, 600, 1030, fg, tracking=0.3)
    b.append(t)
    return svg("".join(b), bg=bg)

def concept_b_icon(bg, fg):
    b = [spiral(600, 470, 210, 3.2, 52, fg)]
    t, _ = text_el("fraunces", "BRB", 150, 600, 920, fg, tracking=0.12)
    b.append(t)
    return svg("".join(b), bg=bg)

# ---------- Concept C: Swirl Badge ----------
def concept_c(bg, fg):
    b = []
    b.append(f'<circle cx="600" cy="440" r="250" fill="{fg}"/>')
    b.append(spiral(600, 440, 175, 3.4, 40, bg))
    t, _ = text_el("outfit", "BATIK ROLL BITES", 92, 600, 880, fg, tracking=0.12)
    b.append(t)
    t, _ = text_el("dmsans", "kek batik gulung  ·  sekali gigit", 40, 600, 970, MID if bg != BROWN else "#C9A98A", tracking=0.04)
    b.append(t)
    return svg("".join(b), bg=bg)

def concept_c_icon(bg, fg):
    b = [f'<circle cx="600" cy="600" r="470" fill="{fg}"/>', spiral(600, 600, 340, 3.4, 74, bg)]
    return svg("".join(b), bg=bg)

files = {
    "A-groovy-cream.svg": concept_a(CREAM, BROWN, BROWN),
    "A-groovy-brown.svg": concept_a(BROWN, CREAM, CREAM),
    "A-groovy-icon.svg": concept_a_icon(CREAM, BROWN),
    "B-serif-cream.svg": concept_b(LIGHT, BROWN),
    "B-serif-brown.svg": concept_b(BROWN, CREAM),
    "B-serif-icon.svg": concept_b_icon(CREAM, BROWN),
    "C-swirl-cream.svg": concept_c(CREAM, BROWN),
    "C-swirl-brown.svg": concept_c(BROWN, CREAM),
    "C-swirl-icon.svg": concept_c_icon(CREAM, BROWN),
}
for k, v in files.items():
    save(k, v)
print("ok", len(files))
