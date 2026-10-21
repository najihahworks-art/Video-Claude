"""Generate public/index.html for the manfaat-protein preview.

Times are in seconds on the edited (cut) timeline of public/talk.mp4.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent / "public"
EDL = json.loads((Path(__file__).parent / "edl.json").read_text())
DUR = 54.4
FPS = 30


def q(t):
    return round(round(t * FPS) / FPS, 4)


# ── Captions: phrases synced to the first word (word timestamps of the cut voice) ──
# *word* is highlighted in the accent colour.
CAPTIONS = [
    (0.00, "Jiha start ambil *protein* dua kali"),
    (2.24, "menyebabkan Jiha"),
    (3.52, "rasa macam *tak craving*"),
    (5.26, "As someone yang struggle"),
    (6.48, "dengan *sugar craving*"),
    (7.90, "sangat-sangat membantu"),
    (8.84, "untuk Jiha start"),
    (10.58, "kawal *sugar craving*"),
    (12.04, "Sebab apa?"),
    (12.62, "Bila kita ambil *protein*"),
    (14.66, "protein bantu maintain"),
    (16.26, "kita punya *energy level*"),
    (17.90, "and then dia bagi kita"),
    (19.28, "*kenyang* lebih lama"),
    (20.16, "Bila perut dah kenyang"),
    (22.28, "dia kata, okay dah cukup"),
    (23.68, "So kita tak perlu dah"),
    (25.16, "*sweet craving* daripada dessert"),
    (26.66, "daripada kuih-muih"),
    (28.00, "yang kita selalu makan"),
    (28.80, "lepas kita ambil nasi"),
    (30.52, "So memang sangat-sangat"),
    (31.92, "*work wonders* untuk Jiha"),
    (33.86, "Jadi sapa-sapa yang"),
    (35.16, "selalu *craving* tu"),
    (36.56, "masalah utama dengan berat"),
    (38.74, "adalah *craving*"),
    (39.58, "hampa patut try juga"),
    (40.62, "ambil *protein dua kali*"),
    (42.08, "dalam sehari"),
    (43.14, "Maksud Jiha protein ni"),
    (44.46, "adalah *protein shake*"),
    (45.64, "Jiha ambil *pagi* sekali"),
    (47.54, "and then *petang* sekali"),
    (49.14, "Waktu nak start open IF"),
    (50.92, "and then untuk tutup IF"),
    (52.66, "Sapa-sapa nak try,"),
    (53.62, "boleh *try*!"),
]
CAPTION_END = 54.3

# ── Scenes (graphic cards in the upper safe zone) ──
SCENES = {
    "hook": (0.0, 4.95),
    "story": (5.2, 11.9),
    "why": (12.0, 23.55),
    "dessert": (23.65, 30.4),
    "wonders": (30.5, 33.75),
    "who": (33.85, 43.0),
    "shake": (43.1, 45.5),
    "schedule": (45.6, 52.55),
    "outro": (52.65, DUR),
}

# ── SFX (light) ──
SFX = [
    ("pop", 0.0, 0.30), ("pop", 1.32, 0.45), ("tick", 4.16, 0.35),
    ("whoosh", 4.95, 0.35), ("pop", 7.90, 0.40),
    ("whoosh", 11.9, 0.35), ("tick", 16.82, 0.30), ("tick", 19.28, 0.30), ("tick", 23.0, 0.30),
    ("whoosh", 23.55, 0.35), ("pop", 26.14, 0.35), ("pop", 27.46, 0.35),
    ("ding", 31.92, 0.35),
    ("whoosh", 33.75, 0.35), ("pop", 40.62, 0.40),
    ("whoosh", 43.0, 0.30), ("tick", 44.66, 0.30),
    ("whoosh", 45.5, 0.35), ("pop", 46.54, 0.35), ("pop", 48.12, 0.35),
    ("whoosh", 52.55, 0.30),
]
SFX_LEN = {"pop": 0.12, "tick": 0.08, "whoosh": 0.45, "ding": 1.2}

CHECK = ('<span class="tick"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M4 12l5 5L20 6" '
         'stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
CROSS = ('<span class="tick no"><svg width="28" height="28" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" '
         'stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg></span>')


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


def pop_in(sel, t, kind="slide"):
    if kind == "slide":
        return f'tl.from("{sel}", {{ opacity: 0, x: -40, duration: 0.3, ease: "power3.out" }}, {q(t)});'
    if kind == "up":
        return f'tl.from("{sel}", {{ opacity: 0, y: 16, duration: 0.25, ease: "power2.out" }}, {q(t)});'
    return f'tl.from("{sel}", {{ opacity: 0, scale: 0.6, duration: 0.3, ease: "back.out(2)" }}, {q(t)});'


ANIM = [
    # hook
    pop_in(".hook-1", 0.0, "up"),
    'tl.fromTo("#hook-2x", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, %s);' % q(1.32),
    pop_in("#hook-res", 4.16, "up"),
    # story
    pop_in("#s-title", 5.6, "up"),
    pop_in("#s-help", 7.9, "pop"),
    # why
    pop_in("#w-q", 12.04, "pop"),
    pop_in("#w-1", 16.82),
    pop_in("#w-2", 19.28),
    pop_in("#w-3", 22.9),
    # dessert
    pop_in("#d-title", 23.9, "up"),
    pop_in("#d-1", 26.14),
    pop_in("#d-2", 27.46),
    'tl.from(["#d-1 .strike", "#d-2 .strike"], { scaleX: 0, duration: 0.35, stagger: 0.25, ease: "power2.out" }, %s);' % q(28.5),
    pop_in("#d-note", 28.8, "up"),
    # wonders
    'tl.fromTo("#wo-badge", { opacity: 0, scale: 0.5, rotation: -6 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.2)" }, %s);' % q(31.85),
    # who
    pop_in("#h-title", 35.2, "up"),
    pop_in("#h-try", 40.62, "pop"),
    # shake
    pop_in("#sh-eq", 44.6, "pop"),
    # schedule
    pop_in("#p-1", 46.54, "pop"),
    pop_in("#p-arrow", 47.6, "up"),
    pop_in("#p-2", 48.12, "pop"),
    pop_in("#p-1 .sub", 50.32, "up"),
    pop_in("#p-2 .sub", 51.72, "up"),
    # outro
    pop_in("#o-cta", 52.7, "pop"),
]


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
        --red: #ef4444;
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
        transform-origin: 18% 62%;
      }}
      #video-wrap video {{ width: 100%; height: 100%; object-fit: cover; }}
      /* soft top gradient so cards read against the bright sunroof */
      #shade {{
        position: absolute; left: 0; top: 0; width: 1080px; height: 1000px;
        background: linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0.12) 60%, rgba(0,0,0,0) 100%);
      }}

      /* Safe zone: x 120..960, y 220..1440. Cards live in y 240..830, captions at y 846..922. */
      .scene {{ position: absolute; left: 120px; top: 240px; width: 840px; height: 590px; }}
      .panel {{
        position: absolute; left: 0; top: 0; width: 840px;
        background: var(--card); border-radius: 40px; padding: 34px 44px;
        box-shadow: 0 18px 50px rgba(0,0,0,0.28); color: var(--ink);
      }}
      .panel.bare {{ background: transparent; box-shadow: none; text-align: center; color: #fff; }}
      .kicker {{
        display: inline-block; font-size: 26px; font-weight: 700; letter-spacing: 0.14em;
        color: var(--green); background: var(--green-soft); padding: 8px 18px; border-radius: 999px;
      }}
      .title {{ font-size: 54px; font-weight: 700; letter-spacing: -0.02em; line-height: 1.1; margin-top: 18px; }}
      .title b {{ color: var(--green); }}
      .op {{ color: var(--muted); font-weight: 400; }}

      /* hook */
      #sc-hook .panel {{ padding: 20px 0 0; }}
      .hook-1 {{ font-size: 72px; font-weight: 700; letter-spacing: -0.02em; text-shadow: 0 6px 24px rgba(0,0,0,0.45); }}
      .hook-2 {{
        display: inline-block; margin-top: 16px; font-size: 118px; font-weight: 700; letter-spacing: -0.03em;
        color: #fff; background: var(--green); padding: 6px 38px 14px; border-radius: 28px;
        box-shadow: 0 14px 40px rgba(0,0,0,0.3);
      }}
      .hook-3 {{
        display: inline-flex; gap: 14px; align-items: center; margin-top: 34px; font-size: 44px; font-weight: 700;
        background: #fff; color: var(--ink); padding: 18px 32px; border-radius: 999px;
        box-shadow: 0 12px 34px rgba(0,0,0,0.25);
      }}
      .hook-3 b {{ color: var(--amber); }}

      /* chips */
      .pill {{
        display: inline-flex; align-items: center; gap: 16px; margin-top: 28px; font-size: 42px; font-weight: 700;
        background: var(--green); color: #fff; padding: 18px 30px; border-radius: 24px;
      }}
      .pill.soft {{ background: var(--green-soft); color: var(--green); }}

      /* lists */
      .list {{ margin-top: 26px; display: flex; flex-direction: column; gap: 18px; }}
      .item {{ position: relative; display: flex; align-items: center; gap: 22px; font-size: 44px; font-weight: 700; }}
      .tick {{
        width: 60px; height: 60px; border-radius: 50%; background: var(--green); flex: none;
        display: flex; align-items: center; justify-content: center;
      }}
      .tick.no {{ background: var(--red); }}
      .item .strike {{
        position: absolute; left: 82px; right: 0; top: 50%; height: 6px; margin-top: -3px;
        background: var(--red); border-radius: 3px; transform-origin: left center;
      }}
      .item.x {{ color: var(--muted); }}
      .note {{ margin-top: 24px; font-size: 36px; color: var(--muted); }}
      .note b {{ color: var(--ink); }}

      /* wonders */
      #sc-wonders .panel {{ padding-top: 120px; }}
      .badge {{
        display: inline-block; font-size: 84px; font-weight: 700; letter-spacing: -0.02em; color: #fff;
        background: var(--amber); padding: 18px 44px 26px; border-radius: 32px; box-shadow: 0 14px 40px rgba(0,0,0,0.3);
      }}
      .badge small {{ display: block; font-size: 32px; letter-spacing: 0.1em; opacity: 0.9; margin-bottom: 4px; }}

      /* who */
      .big-try {{ display: flex; align-items: baseline; gap: 18px; margin-top: 26px; }}
      .big-try .num {{ font-size: 110px; font-weight: 700; letter-spacing: -0.03em; color: var(--green); line-height: 1; }}
      .big-try .lbl {{ font-size: 44px; font-weight: 700; }}

      /* shake */
      .eq {{ display: flex; align-items: center; gap: 18px; margin-top: 28px; font-size: 46px; font-weight: 700; }}
      .chip {{ padding: 16px 24px; border-radius: 22px; background: #f1f5f9; white-space: nowrap; }}
      .chip.res {{ background: var(--green); color: #fff; }}

      /* schedule */
      .steps {{ display: flex; align-items: stretch; gap: 18px; margin-top: 28px; }}
      .step {{ flex: 1; border-radius: 28px; padding: 24px 18px; text-align: center; font-size: 50px; font-weight: 700; }}
      .step small {{ display: block; font-size: 26px; font-weight: 700; letter-spacing: 0.12em; margin-bottom: 8px; }}
      .step .sub {{ display: block; margin-top: 12px; font-size: 30px; font-weight: 700; }}
      .step.one {{ background: var(--green); color: #fff; }}
      .step.two {{ background: var(--green-soft); color: var(--green); }}
      .step.two .sub {{ color: var(--ink); }}
      #p-arrow {{ align-self: center; font-size: 50px; }}

      /* outro */
      #sc-outro .panel {{ padding-top: 60px; }}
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
    <div id="stage" data-composition-id="manfaat-protein" data-start="0" data-duration="{DUR}"
         data-fps="{FPS}" data-width="1080" data-height="1920">

      <div id="video-wrap">
        <video id="talk" src="talk.mp4" playsinline data-has-audio="true" data-volume="1"
               data-start="0" data-duration="{DUR}" data-track-index="1"></video>
      </div>
      <div id="shade"></div>

      <!-- HOOK -->
      <div class="scene clip" id="sc-hook" {scene_attrs("hook")}>
        <div class="panel bare">
          <div class="hook-1">Ambil protein</div>
          <div class="hook-2" id="hook-2x">2× SEHARI</div>
          <div><div class="hook-3" id="hook-res">Hasilnya: <b>tak craving</b></div></div>
        </div>
      </div>

      <!-- STORY -->
      <div class="scene clip" id="sc-story" {scene_attrs("story")}>
        <div class="panel">
          <div class="kicker">PENGALAMAN JIHA</div>
          <div class="title" id="s-title">Dulu struggle dengan <b>sugar craving</b></div>
          <div class="pill" id="s-help">{CHECK.replace('class="tick"', 'class="tick" style="background:#fff2;width:52px;height:52px"')}Protein bantu kawal</div>
        </div>
      </div>

      <!-- WHY -->
      <div class="scene clip" id="sc-why" {scene_attrs("why")}>
        <div class="panel">
          <div class="kicker" id="w-q">SEBAB APA?</div>
          <div class="list">
            <div class="item" id="w-1">{CHECK}Maintain energy level</div>
            <div class="item" id="w-2">{CHECK}Kenyang lebih lama</div>
            <div class="item" id="w-3">{CHECK}Perut kata "dah cukup"</div>
          </div>
        </div>
      </div>

      <!-- DESSERT -->
      <div class="scene clip" id="sc-dessert" {scene_attrs("dessert")}>
        <div class="panel">
          <div class="kicker">TAK PERLU DAH</div>
          <div class="title" id="d-title">Sweet craving lepas makan</div>
          <div class="list">
            <div class="item x" id="d-1">{CROSS}Dessert<span class="strike"></span></div>
            <div class="item x" id="d-2">{CROSS}Kuih-muih<span class="strike"></span></div>
          </div>
          <div class="note" id="d-note">lepas ambil <b>nasi</b> / meal</div>
        </div>
      </div>

      <!-- WONDERS -->
      <div class="scene clip" id="sc-wonders" {scene_attrs("wonders")}>
        <div class="panel bare">
          <div class="badge" id="wo-badge"><small>MEMANG</small>WORK WONDERS</div>
        </div>
      </div>

      <!-- WHO -->
      <div class="scene clip" id="sc-who" {scene_attrs("who")}>
        <div class="panel">
          <div class="kicker">UNTUK ANDA</div>
          <div class="title" id="h-title">Masalah utama berat badan: <b>craving?</b></div>
          <div class="big-try" id="h-try"><span class="lbl">Try protein</span><span class="num">2×</span><span class="lbl">sehari</span></div>
        </div>
      </div>

      <!-- SHAKE -->
      <div class="scene clip" id="sc-shake" {scene_attrs("shake")}>
        <div class="panel">
          <div class="kicker">MAKSUD JIHA</div>
          <div class="eq" id="sh-eq">
            <span class="chip">Protein</span><span class="op">=</span><span class="chip res">Protein shake</span>
          </div>
        </div>
      </div>

      <!-- SCHEDULE -->
      <div class="scene clip" id="sc-schedule" {scene_attrs("schedule")}>
        <div class="panel">
          <div class="kicker">BILA JIHA AMBIL</div>
          <div class="steps">
            <div class="step one" id="p-1"><small>1</small>Pagi<span class="sub">buka IF</span></div>
            <div class="op" id="p-arrow">→</div>
            <div class="step two" id="p-2"><small>2</small>Petang<span class="sub">tutup IF</span></div>
          </div>
        </div>
      </div>

      <!-- OUTRO -->
      <div class="scene clip" id="sc-outro" {scene_attrs("outro")}>
        <div class="panel bare"><div class="cta" id="o-cta">Nak try? <b>Save</b> video ni</div></div>
      </div>

      <!-- CAPTIONS -->
      {caption_html()}

      <!-- SFX (no background music) -->
      {sfx_html()}

      <script src="vendor/gsap.min.js"></script>
      <script>
        const tl = gsap.timeline({{ paused: true }});

        // jump-cut punch-ins
        {punch_js()}

        // scene in/out
        {scene_js()}

        // element animations
        {chr(10).join("        " + a for a in ANIM).lstrip()}

        // captions
        {caption_js()}

        window.__timelines = window.__timelines || {{}};
        window.__timelines["manfaat-protein"] = tl;
      </script>
    </div>
  </body>
</html>
"""

(ROOT / "index.html").write_text(HTML)
print("wrote", ROOT / "index.html")
