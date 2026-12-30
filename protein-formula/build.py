"""Generate public/index.html for the protein-formula preview.

Times are in seconds on the edited (cut) timeline of public/talk.mp4.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent / "public"
EDL = json.loads((Path(__file__).parent / "edl.json").read_text())
DUR = 59.4
FPS = 30


def q(t):
    return round(round(t * FPS) / FPS, 4)


# ── Captions: condensed phrases, synced to the first word of each phrase ──
# *word* is highlighted in the accent colour.
CAPTIONS = [
    (0.00, "Anda ada masalah"),
    (1.20, "dengan *craving*?"),
    (2.98, "Try ambil *protein*"),
    (4.04, "sebelum ambil carbo"),
    (6.56, "Formula pengiraan *protein*"),
    (8.08, "yang kita perlukan setiap hari"),
    (9.70, "ikut kiraan berat kita"),
    (12.22, "berapa kg berat kita"),
    (13.38, "darab dengan *1.0*"),
    (15.00, "kalau tak ada exercise harian"),
    (17.84, "tapi kalau ada buat exercise"),
    (20.70, "boleh consider darab"),
    (22.74, "*1.2* ke *1.6*"),
    (25.00, "ikut tahap aktif kita"),
    (27.36, "Contoh, berat *60 kg*"),
    (29.34, "darab dengan *1.4*"),
    (30.62, "range tengah-tengah"),
    (31.74, "antara 1.2 ke 1.6"),
    (34.26, "kita dapat lebih kurang"),
    (35.88, "*84 gram* protein"),
    (38.40, "Protein ni sangat-sangat penting"),
    (40.80, "bantu kawal *craving*"),
    (42.88, "bantu sistem penghadaman"),
    (47.10, "rasa kenyang lebih lama"),
    (50.08, "maintain *energy level*"),
    (51.84, "start meal dengan *protein* dulu"),
    (55.30, "tak rasa craving sangat"),
    (57.26, "Hopefully bantu hampa juga"),
]
CAPTION_END = 59.2

# ── Scenes (graphic cards in the upper safe zone) ──
SCENES = {
    "hook": (0.0, 5.75),
    "formula": (5.85, 27.25),
    "example": (27.36, 38.25),
    "benefits": (38.35, 51.7),
    "tip": (51.8, 57.15),
    "outro": (57.26, DUR),
}

# ── SFX ──
SFX = [
    ("pop", 0.0, 0.30), ("pop", 2.22, 0.45), ("whoosh", 2.98, 0.35),
    ("whoosh", 5.7, 0.40), ("tick", 11.6, 0.35), ("pop", 14.08, 0.45),
    ("tick", 15.0, 0.30), ("tick", 17.84, 0.30), ("pop", 22.74, 0.45),
    ("whoosh", 27.25, 0.40), ("tick", 28.34, 0.30), ("pop", 29.90, 0.45),
    ("tick", 32.10, 0.30), ("ding", 35.88, 0.40),
    ("whoosh", 38.25, 0.40), ("pop", 41.76, 0.40), ("pop", 45.44, 0.40),
    ("pop", 48.74, 0.40), ("pop", 51.16, 0.40),
    ("whoosh", 51.7, 0.40), ("pop", 52.2, 0.40), ("whoosh", 57.16, 0.35),
]
SFX_LEN = {"pop": 0.12, "tick": 0.08, "whoosh": 0.45, "ding": 1.2}


def caption_html():
    out = []
    for i, (t, text) in enumerate(CAPTIONS):
        end = CAPTIONS[i + 1][0] if i + 1 < len(CAPTIONS) else CAPTION_END
        parts = text.split("*")
        inner = "".join(
            f'<span class="hl">{p}</span>' if k % 2 else p for k, p in enumerate(parts)
        )
        out.append(
            f'<div class="cap clip" id="cap-{i}" data-start="{q(t)}" '
            f'data-duration="{q(end - t)}" data-track-index="4"><span class="cap-pill">{inner}</span></div>'
        )
    return "\n      ".join(out)


def caption_js():
    lines = []
    for i, (t, _) in enumerate(CAPTIONS):
        lines.append(
            f'tl.fromTo("#cap-{i} .cap-pill",{{opacity:0,y:14,scale:0.96}},'
            f'{{opacity:1,y:0,scale:1,duration:0.18,ease:"power2.out"}},{q(t)});'
        )
    return "\n        ".join(lines)


def sfx_html():
    return "\n      ".join(
        f'<audio id="sfx-{i}" src="audio/{n}.m4a" data-start="{q(t)}" '
        f'data-duration="{SFX_LEN[n]}" data-volume="{v}" data-track-index="{6 + i % 2}"></audio>'
        for i, (n, t, v) in enumerate(SFX)
    )


def punch_js():
    # Alternate a subtle punch-in on every cut to hide jump cuts.
    # Origin sits on the face so it stays in frame.
    lines = []
    for i, p in enumerate(EDL):
        s = 1.0 if i % 2 == 0 else 1.07
        lines.append(f'tl.set("#video-wrap",{{scale:{s}}},{q(p["out_start"])});')
    return "\n        ".join(lines)


def scene_attrs(name):
    s, e = SCENES[name]
    return f'data-start="{q(s)}" data-duration="{q(e - s)}" data-track-index="3"'


def scene_js():
    js = []
    for name, (s, e) in SCENES.items():
        js.append(
            f'tl.fromTo("#sc-{name} .panel",{{opacity:0,y:-30,scale:0.97}},'
            f'{{opacity:1,y:0,scale:1,duration:0.35,ease:"power3.out"}},{q(s)});'
        )
        js.append(
            f'tl.to("#sc-{name} .panel",{{opacity:0,y:-20,duration:0.22,ease:"power2.in"}},{q(e - 0.22)});'
        )
    return "\n        ".join(js)


HTML = f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <style>
      @font-face {{ font-family: "Inter"; src: url("fonts/Inter-400-latin.woff2") format("woff2"); font-weight: 400; font-display: block; }}
      @font-face {{ font-family: "Inter"; src: url("fonts/Inter-700-latin.woff2") format("woff2"); font-weight: 700; font-display: block; }}
      :root {{
        --ink: #0f172a;
        --muted: #475569;
        --green: #16a34a;
        --green-soft: #dcfce7;
        --amber: #f59e0b;
        --card: rgba(255, 255, 255, 0.94);
      }}
      * {{ box-sizing: border-box; margin: 0; padding: 0; }}
      html, body {{
        width: 1080px; height: 1920px; overflow: hidden; background: #000;
        font-family: "Inter", ui-sans-serif, system-ui, sans-serif;
      }}
      #stage {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #video-wrap {{
        position: absolute; inset: 0; width: 1080px; height: 1920px; overflow: hidden;
        transform-origin: 22% 62%;
      }}
      #video-wrap video {{ width: 100%; height: 100%; object-fit: cover; }}
      /* soft top gradient so cards read against the bright sunroof */
      #shade {{
        position: absolute; left: 0; top: 0; width: 1080px; height: 1000px;
        background: linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0.12) 60%, rgba(0,0,0,0) 100%);
      }}

      /* Safe zone: x 120..960, y 220..1440. Cards live in y 240..830, captions at y 846..922. */
      .scene {{ position: absolute; left: 120px; top: 240px; width: 840px; height: 560px; }}
      .panel {{
        position: absolute; left: 0; top: 0; width: 840px;
        background: var(--card); border-radius: 40px; padding: 34px 44px;
        box-shadow: 0 18px 50px rgba(0,0,0,0.28); color: var(--ink);
      }}
      .kicker {{
        display: inline-block; font-size: 26px; font-weight: 700; letter-spacing: 0.14em;
        color: var(--green); background: var(--green-soft); padding: 8px 18px; border-radius: 999px;
      }}
      .title {{ font-size: 54px; font-weight: 700; letter-spacing: -0.02em; line-height: 1.1; margin-top: 18px; }}

      /* hook */
      #sc-hook .panel {{ background: transparent; box-shadow: none; padding: 20px 0 0; text-align: center; color: #fff; }}
      .hook-1 {{ font-size: 76px; font-weight: 700; letter-spacing: -0.02em; text-shadow: 0 6px 24px rgba(0,0,0,0.45); }}
      .hook-2 {{
        display: inline-block; margin-top: 16px; font-size: 118px; font-weight: 700; letter-spacing: -0.03em;
        color: #fff; background: var(--amber); padding: 6px 38px 14px; border-radius: 28px;
        box-shadow: 0 14px 40px rgba(0,0,0,0.3);
      }}
      .hook-3 {{
        display: inline-flex; gap: 14px; align-items: center; margin-top: 34px; font-size: 40px; font-weight: 700;
        background: #fff; color: var(--ink); padding: 18px 30px; border-radius: 999px;
        box-shadow: 0 12px 34px rgba(0,0,0,0.25);
      }}
      .hook-3 b {{ color: var(--green); }}
      .arrow {{ color: var(--muted); font-weight: 400; }}

      /* formula */
      .eq {{ display: flex; align-items: center; gap: 16px; margin-top: 30px; font-size: 44px; font-weight: 700; }}
      .chip {{ padding: 14px 22px; border-radius: 22px; background: #f1f5f9; white-space: nowrap; }}
      .chip.mult {{ background: var(--green); color: #fff; min-width: 116px; text-align: center; }}
      .chip.res {{ background: var(--green-soft); color: var(--green); }}
      .op {{ color: var(--muted); font-weight: 400; }}
      .rows {{ margin-top: 30px; display: flex; flex-direction: column; gap: 16px; }}
      .row {{
        display: flex; justify-content: space-between; align-items: center;
        border: 2px solid #e2e8f0; border-radius: 24px; padding: 20px 26px; font-size: 38px; font-weight: 700;
      }}
      .row .val {{ color: var(--green); }}
      .row .lbl small {{ display: block; font-size: 26px; font-weight: 400; color: var(--muted); margin-top: 4px; }}

      /* example */
      .big {{ font-size: 92px; font-weight: 700; letter-spacing: -0.03em; margin-top: 18px; }}
      .big .x {{ color: var(--muted); font-weight: 400; }}
      .big .m {{ color: var(--green); }}
      .scale {{ position: relative; margin: 40px 10px 0; height: 120px; }}
      .track {{ position: absolute; left: 0; right: 0; top: 34px; height: 14px; border-radius: 7px; background: #e2e8f0; }}
      .range {{ position: absolute; left: 33.3%; width: 66.7%; top: 34px; height: 14px; border-radius: 7px; background: #86efac; transform-origin: left center; }}
      .tickl {{ position: absolute; top: 64px; font-size: 28px; color: var(--muted); transform: translateX(-50%); }}
      .marker {{
        position: absolute; left: 0%; top: 14px; width: 54px; height: 54px; margin-left: -27px;
        border-radius: 50%; background: var(--green); border: 6px solid #fff; box-shadow: 0 6px 16px rgba(0,0,0,0.25);
      }}
      .mid-lbl {{ position: absolute; left: 66.7%; top: -30px; transform: translateX(-50%); font-size: 26px; font-weight: 700; color: var(--green); white-space: nowrap; }}
      .result {{
        margin-top: 20px; display: flex; align-items: baseline; gap: 14px; justify-content: center;
        background: var(--green); color: #fff; border-radius: 28px; padding: 18px 24px;
      }}
      .result .num {{ font-size: 96px; font-weight: 700; letter-spacing: -0.03em; }}
      .result .unit {{ font-size: 40px; font-weight: 700; }}

      /* benefits */
      .list {{ margin-top: 26px; display: flex; flex-direction: column; gap: 18px; }}
      .item {{ display: flex; align-items: center; gap: 22px; font-size: 44px; font-weight: 700; }}
      .tick {{
        width: 60px; height: 60px; border-radius: 50%; background: var(--green); flex: none;
        display: flex; align-items: center; justify-content: center;
      }}

      /* tip */
      .steps {{ display: flex; align-items: center; gap: 20px; margin-top: 30px; }}
      .step {{ flex: 1; border-radius: 28px; padding: 26px 20px; text-align: center; font-size: 46px; font-weight: 700; }}
      .step small {{ display: block; font-size: 26px; font-weight: 700; letter-spacing: 0.12em; margin-bottom: 8px; }}
      .step.one {{ background: var(--green); color: #fff; }}
      .step.two {{ background: #f1f5f9; color: var(--ink); }}
      .tip-note {{ margin-top: 24px; font-size: 36px; color: var(--muted); text-align: center; }}
      .tip-note b {{ color: var(--ink); }}

      /* outro */
      #sc-outro .panel {{ background: transparent; box-shadow: none; text-align: center; padding-top: 60px; }}
      .cta {{
        display: inline-block; font-size: 50px; font-weight: 700; color: var(--ink); background: #fff;
        padding: 22px 40px; border-radius: 999px; box-shadow: 0 14px 40px rgba(0,0,0,0.3);
      }}
      .cta b {{ color: var(--green); }}

      /* captions: one line above the head, inside safe zone */
      .cap {{ position: absolute; left: 120px; top: 846px; width: 840px; height: 76px; display: flex; justify-content: center; }}
      .cap-pill {{
        display: inline-block; font-size: 44px; font-weight: 700; color: #fff; line-height: 1;
        background: rgba(15, 23, 42, 0.78); padding: 16px 26px; border-radius: 20px; white-space: nowrap;
      }}
      .cap-pill .hl {{ color: #86efac; }}
    </style>
  </head>
  <body>
    <div id="stage" data-composition-id="protein-formula" data-start="0" data-duration="{DUR}"
         data-fps="{FPS}" data-width="1080" data-height="1920">

      <div id="video-wrap">
        <video id="talk" src="talk.mp4" playsinline data-has-audio="true" data-volume="1"
               data-start="0" data-duration="{DUR}" data-track-index="1"></video>
      </div>
      <div id="shade"></div>

      <!-- HOOK -->
      <div class="scene clip" id="sc-hook" {scene_attrs("hook")}>
        <div class="panel">
          <div class="hook-1">Selalu rasa</div>
          <div class="hook-2" id="hook-crave">CRAVING?</div>
          <div><div class="hook-3" id="hook-tip"><b>Protein</b> dulu <span class="arrow">→</span> baru carbo</div></div>
        </div>
      </div>

      <!-- FORMULA -->
      <div class="scene clip" id="sc-formula" {scene_attrs("formula")}>
        <div class="panel">
          <div class="kicker">FORMULA</div>
          <div class="title">Protein harian anda</div>
          <div class="eq">
            <span class="chip" id="f-berat">Berat (kg)</span>
            <span class="op" id="f-x">×</span>
            <span class="chip mult" id="f-mult">1.0</span>
            <span class="op" id="f-eq">=</span>
            <span class="chip res" id="f-res">gram / hari</span>
          </div>
          <div class="rows">
            <div class="row" id="r-1"><span class="lbl">Tak exercise</span><span class="val">× 1.0</span></div>
            <div class="row" id="r-2"><span class="lbl">Exercise harian<small id="r-2-note">ikut tahap aktif anda</small></span><span class="val" id="r-2-val">× 1.2 – 1.6</span></div>
          </div>
        </div>
      </div>

      <!-- EXAMPLE -->
      <div class="scene clip" id="sc-example" {scene_attrs("example")}>
        <div class="panel">
          <div class="kicker">CONTOH</div>
          <div class="big"><span id="e-kg">60 kg</span> <span class="x" id="e-x">×</span> <span class="m" id="e-m">1.4</span></div>
          <div class="scale" id="e-scale">
            <div class="track"></div>
            <div class="range" id="e-range"></div>
            <span class="tickl" style="left:0%">1.0</span>
            <span class="tickl" style="left:33.3%">1.2</span>
            <span class="tickl" style="left:100%">1.6</span>
            <div class="mid-lbl" id="e-midlbl">tengah-tengah</div>
            <div class="marker" id="e-marker"></div>
          </div>
          <div class="result" id="e-result"><span class="unit">≈</span><span class="num" id="e-num">0</span><span class="unit">g protein / hari</span></div>
        </div>
      </div>

      <!-- BENEFITS -->
      <div class="scene clip" id="sc-benefits" {scene_attrs("benefits")}>
        <div class="panel">
          <div class="kicker">KENAPA PENTING</div>
          <div class="list">
            <div class="item" id="b-1"><span class="tick"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M4 12l5 5L20 6" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>Kawal craving</div>
            <div class="item" id="b-2"><span class="tick"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M4 12l5 5L20 6" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>Bantu penghadaman</div>
            <div class="item" id="b-3"><span class="tick"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M4 12l5 5L20 6" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>Kenyang lebih lama</div>
            <div class="item" id="b-4"><span class="tick"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M4 12l5 5L20 6" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>Energy level stabil</div>
          </div>
        </div>
      </div>

      <!-- TIP -->
      <div class="scene clip" id="sc-tip" {scene_attrs("tip")}>
        <div class="panel">
          <div class="kicker">TIP</div>
          <div class="title">Susunan makan</div>
          <div class="steps">
            <div class="step one" id="t-1"><small>1</small>Protein</div>
            <div class="op" id="t-arrow" style="font-size:50px">→</div>
            <div class="step two" id="t-2"><small>2</small>Carbo</div>
          </div>
          <div class="tip-note" id="t-note"><b>Kurang craving</b>, tenaga lebih stabil</div>
        </div>
      </div>

      <!-- OUTRO -->
      <div class="scene clip" id="sc-outro" {scene_attrs("outro")}>
        <div class="panel"><div class="cta" id="o-cta"><b>Save</b> &amp; share video ni</div></div>
      </div>

      <!-- CAPTIONS -->
      {caption_html()}

      <!-- SFX (no background music, per request) -->
      {sfx_html()}

      <script src="vendor/gsap.min.js"></script>
      <script>
        const tl = gsap.timeline({{ paused: true }});

        // jump-cut punch-ins
        {punch_js()}

        // scene in/out
        {scene_js()}

        // hook
        tl.from(".hook-1", {{ opacity: 0, y: 20, duration: 0.25, ease: "power2.out" }}, 0);
        tl.fromTo("#hook-crave", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {q(2.22)});
        tl.fromTo("#hook-tip", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {q(2.98)});

        // formula
        tl.from(["#f-berat"], {{ opacity: 0, y: 16, duration: 0.25 }}, {q(11.6)});
        tl.from(["#f-x", "#f-mult"], {{ opacity: 0, scale: 0.6, duration: 0.25, stagger: 0.25, ease: "back.out(2)" }}, {q(13.38)});
        tl.from(["#f-eq", "#f-res"], {{ opacity: 0, x: -16, duration: 0.25, stagger: 0.1 }}, {q(14.3)});
        tl.from("#r-1", {{ opacity: 0, x: -40, duration: 0.3, ease: "power3.out" }}, {q(15.0)});
        tl.from("#r-2", {{ opacity: 0, x: -40, duration: 0.3, ease: "power3.out" }}, {q(17.84)});
        tl.from("#r-2-val", {{ opacity: 0, scale: 0.6, duration: 0.3, ease: "back.out(2)" }}, {q(22.74)});
        tl.from("#r-2-note", {{ opacity: 0, y: 8, duration: 0.25 }}, {q(25.0)});
        tl.to("#r-1", {{ opacity: 0.45, duration: 0.3 }}, {q(17.84)});

        // example
        tl.from("#e-kg", {{ opacity: 0, y: 20, duration: 0.25 }}, {q(28.34)});
        tl.from(["#e-x", "#e-m"], {{ opacity: 0, scale: 0.6, duration: 0.25, stagger: 0.15, ease: "back.out(2)" }}, {q(29.6)});
        tl.from("#e-scale", {{ opacity: 0, y: 16, duration: 0.3 }}, {q(30.62)});
        tl.from("#e-range", {{ scaleX: 0, duration: 0.6, ease: "power2.out" }}, {q(31.74)});
        tl.fromTo("#e-marker", {{ x: 0 }}, {{ x: 488, duration: 0.7, ease: "power3.inOut" }}, {q(31.9)});
        tl.from("#e-midlbl", {{ opacity: 0, y: 8, duration: 0.25 }}, {q(32.6)});
        tl.from("#e-result", {{ opacity: 0, y: 20, duration: 0.3, ease: "power3.out" }}, {q(34.26)});
        (function () {{
          const o = {{ v: 0 }};
          const el = document.getElementById("e-num");
          tl.to(o, {{ v: 84, duration: 0.9, ease: "power2.out",
            onUpdate: function () {{ el.textContent = String(Math.round(o.v)); }} }}, {q(35.0)});
        }})();
        tl.fromTo("#e-result", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.15, yoyo: true, repeat: 1 }}, {q(35.88)});

        // benefits
        tl.from("#b-1", {{ opacity: 0, x: -40, duration: 0.3, ease: "power3.out" }}, {q(41.6)});
        tl.from("#b-2", {{ opacity: 0, x: -40, duration: 0.3, ease: "power3.out" }}, {q(45.3)});
        tl.from("#b-3", {{ opacity: 0, x: -40, duration: 0.3, ease: "power3.out" }}, {q(48.6)});
        tl.from("#b-4", {{ opacity: 0, x: -40, duration: 0.3, ease: "power3.out" }}, {q(51.0)});

        // tip
        tl.from("#t-1", {{ opacity: 0, scale: 0.7, duration: 0.3, ease: "back.out(2)" }}, {q(52.2)});
        tl.from(["#t-arrow", "#t-2"], {{ opacity: 0, x: -20, duration: 0.25, stagger: 0.12 }}, {q(52.6)});
        tl.from("#t-note", {{ opacity: 0, y: 12, duration: 0.3 }}, {q(55.3)});

        // outro
        tl.from("#o-cta", {{ opacity: 0, scale: 0.8, duration: 0.3, ease: "back.out(2)" }}, {q(57.3)});

        // captions
        {caption_js()}

        window.__timelines = window.__timelines || {{}};
        window.__timelines["protein-formula"] = tl;
      </script>
    </div>
  </body>
</html>
"""

(ROOT / "index.html").write_text(HTML)
print("wrote", ROOT / "index.html")
