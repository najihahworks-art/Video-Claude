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


import random
# Kek batik slice: chocolate block with broken biscuit pieces laid in layers
def gen(seed, rows=5):
    rnd=random.Random(seed); out=[]
    rh=1/rows
    for ri in range(rows):
        y=rh*(ri+0.5)+rnd.uniform(-0.015,0.015)
        x=rnd.uniform(0.0,0.06)
        while True:
            w=rnd.choice([rnd.uniform(0.10,0.17), rnd.uniform(0.22,0.38)])
            if x+w>1.0:
                if 1.0-x>0.09: out.append((x+(1.0-x)/2, y+rnd.uniform(-.02,.02), 1.0-x-0.01, rnd.uniform(0.09,0.12), rnd.uniform(-14,14), rnd.random()))
                break
            out.append((x+w/2, y+rnd.uniform(-.02,.02), w, rnd.uniform(0.09,0.12), rnd.uniform(-12,12), rnd.random()))
            x+=w+rnd.uniform(0.045,0.07)
    return out
_clip_n = 0
def slice2(cx,cy,size,choc,bis,shards,outline=None):
    x0,y0=cx-size/2,cy-size/2
    o=f' stroke="{outline}" stroke-width="{size*0.035:.1f}"' if outline else ""
    global _clip_n
    _clip_n += 1
    cid = f"roll{_clip_n}"
    s=[f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size/2:.1f}" fill="{choc}"{o}/>',
       f'<clipPath id="{cid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size*0.40:.1f}"/></clipPath><g clip-path="url(#{cid})">']
    inner=size*0.86; ix,iy=cx-inner/2,cy-inner/2
    for (x,y,w,h,r,k) in shards:
        pw,ph=w*inner,h*inner
        # broken end on one side: jagged 3-point edge
        a=ph*0.25
        if k<0.5:
            pts=[(-pw/2,-ph/2),(pw/2,-ph/2),(pw/2-a*0.6,-ph*0.1),(pw/2+a*0.3,ph*0.2),(pw/2-a*0.2,ph/2),(-pw/2,ph/2)]
        else:
            pts=[(-pw/2+a*0.4,-ph/2),(pw/2,-ph/2),(pw/2,ph/2),(-pw/2,ph/2),(-pw/2+a*0.5,ph*0.15),(-pw/2-a*0.2,-ph*0.15)]
        d=" ".join(f"{p:.1f},{q:.1f}" for p,q in pts)
        s.append(f'<polygon points="{d}" fill="{bis}" stroke="{bis}" stroke-width="{size*0.015:.1f}" stroke-linejoin="round" transform="translate({ix+x*inner:.1f},{iy+y*inner:.1f}) rotate({r:.1f})"/>')
    s.append("</g>")
    return "".join(s)
SHARDS = gen(1)

def batik_slice(cx, cy, size, choc, biscuit, outline=None):
    return slice2(cx, cy, size, choc, biscuit, SHARDS, outline)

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
    # tagline
    b.append(f'<rect x="440" y="945" width="320" height="4" rx="2" fill="{MID}"/>')
    t, _ = text_el("dmsans", "brb, on a sweet escape", 50, 600, 1040, fg, tracking=0.03)
    b.append(t)
    return svg("".join(b), bg=bg)

def concept_a_icon(bg, fg):
    b = [wave(330, 40, 1200, 6, fg)]
    t, _ = text_el("bagel", "brb", 420, 600, 860, fg, tracking=-0.02)
    b.append(t)
    return svg("".join(b), bg=bg)

# ---------- Concept B: Soft Serif ----------
def concept_b(bg, fg):
    b = []
    b.append(batik_slice(600, 300, 230, BROWN, CREAM, outline=CREAM if bg == BROWN else None))
    t, _ = text_el("fraunces", "Batik Roll", 190, 600, 680, fg, tracking=-0.02)
    b.append(t)
    t, _ = text_el("fraunces", "Bites", 190, 600, 860, fg, tracking=-0.02)
    b.append(t)
    b.append(f'<rect x="470" y="940" width="260" height="4" fill="{MID}"/>')
    t, _ = text_el("dmsans", "BRB, ON A SWEET ESCAPE", 34, 600, 1030, fg, tracking=0.3)
    b.append(t)
    return svg("".join(b), bg=bg)

def concept_b_icon(bg, fg):
    b = [batik_slice(600, 480, 440, BROWN, CREAM, outline=CREAM if bg == BROWN else None)]
    t, _ = text_el("fraunces", "BRB", 150, 600, 920, fg, tracking=0.12)
    b.append(t)
    return svg("".join(b), bg=bg)

# ---------- Concept C: Batik Slice Badge ----------
def concept_c(bg, fg):
    b = []
    b.append(batik_slice(600, 440, 460, BROWN, CREAM, outline=CREAM if bg == BROWN else None))
    t, _ = text_el("outfit", "BATIK ROLL BITES", 92, 600, 880, fg, tracking=0.12)
    b.append(t)
    t, _ = text_el("dmsans", "brb, on a sweet escape", 46, 600, 970, MID if bg != BROWN else "#C9A98A", tracking=0.04)
    b.append(t)
    return svg("".join(b), bg=bg)

def concept_c_icon(bg, fg):
    b = [batik_slice(600, 600, 720, BROWN, CREAM)]
    return svg("".join(b), bg=bg)

files = {
    "A-groovy-cream.svg": concept_a(CREAM, BROWN, BROWN),
    "A-groovy-brown.svg": concept_a(BROWN, CREAM, CREAM),
    "A-groovy-icon.svg": concept_a_icon(CREAM, BROWN),
    "B-serif-cream.svg": concept_b(LIGHT, BROWN),
    "B-serif-brown.svg": concept_b(BROWN, CREAM),
    "B-serif-icon.svg": concept_b_icon(CREAM, BROWN),
    "C-slice-cream.svg": concept_c(CREAM, BROWN),
    "C-slice-brown.svg": concept_c(BROWN, CREAM),
    "C-slice-icon.svg": concept_c_icon(CREAM, BROWN),
}
import re
def transparent(x):
    return re.sub(r'<rect width="1200" height="1200" fill="[^"]+"/>', '', x, count=1)
files.update({
    "transparent/C1-slice-coklat.svg": transparent(concept_c(CREAM, BROWN)),
    "transparent/C1-slice-krim.svg": transparent(concept_c(BROWN, CREAM)),
    "transparent/B2-serif-coklat.svg": transparent(concept_b(LIGHT, BROWN)),
    "transparent/B2-serif-krim.svg": transparent(concept_b(BROWN, CREAM)),
    "transparent/B3-icon-coklat.svg": transparent(concept_b_icon(CREAM, BROWN)),
    "transparent/B3-icon-krim.svg": transparent(concept_b_icon(BROWN, CREAM)),
})
os.makedirs(os.path.join(OUT, "transparent"), exist_ok=True)
for k, v in files.items():
    save(k, v)
print("ok", len(files))
