#!/usr/bin/env python3
"""Generate the Hyperframes composition (index.html) for the Soarfly Treadmill ad.

Format B (tanpa voiceover), Wanzar hook version, bold palette:
  blue #1F3BFF · emerald #00C46A · coral #FF5A36 · mint #7CFFC4 · yellow #FFD400 (harga/CTA only) · red #E4002B
"""
import sys, json

OUT = sys.argv[1]

# ---------------------------------------------------------------- timing
_DUR = [  # id, clip file, duration
    ("s1", "w1_hook", 4.0),
    ("s2", "w2_kalori", 10.0),
    ("s3", "w3_otot", 8.0),
    ("s4", "w4_tips", 5.0),
    ("s5", "w5_lipat", 4.0),
    ("s6", "w6_angkat", 4.0),
    ("s7", "w7_remote", 4.0),
    ("s8", "w8_harga", 3.5),
    ("s9", "w9_cta", 4.0),
]
SCENES, _t = [], 0.0
for _sid, _clip, _d in _DUR:
    SCENES.append((_sid, _clip, round(_t, 3), _d)); _t += _d
TOTAL = round(_t, 3)
T = {sid: st for sid, _, st, _ in SCENES}
DU = {sid: du for sid, _, _, du in SCENES}

# ---------------------------------------------------------------- data
# Briskwalk 10 minit: kcal = MET x 3.5 x kg / 200 x minit, MET 4.8 (2024 Adult Compendium)
WEIGHTS = [50, 60, 70, 80, 90, 100, 110]
KCAL = [int(4.8 * 3.5 * w / 200 * 10 + 0.5) for w in WEIGHTS]  # 42 50 59 67 76 84 92
KMAX = 100

ROW0, ROWSTEP = 0.9, 0.72  # kalori rows: first row at +0.9s, then every 0.72s

MUSCLES = [  # pill text, svg ids lit, time offset in s3
    ("QUADRICEPS", ["m-quad"], 1.0),
    ("CORE", ["m-core"], 1.7),
    ("GLUTES", ["m-glute"], 2.4),
    ("HAMSTRING", ["m-ham"], 3.1),
    ("BETIS", ["m-calf"], 3.8),
]

# ---------------------------------------------------------------- sfx
SFX = []  # (file, abs time, volume)
def sfx(name, t, vol=0.8):
    SFX.append((name, round(t, 3), vol))

sfx("impact", 0.02, 0.85)
sfx("whoosh_a", 0.45, 0.7)
sfx("pop_a", 0.95, 0.7)
sfx("tick", 1.25, 0.6)
sfx("tick", 1.45, 0.6)
sfx("pop_b", 1.9, 0.7)
sfx("ding", 1.95, 0.45)
whooshes = ["whoosh_b", "whoosh_c", "whoosh_a"]
for i, (sid, _, st, _) in enumerate(SCENES[1:]):
    sfx(whooshes[i % 3], st - 0.12, 0.6)
sfx("swoosh", T["s2"] + 0.3, 0.6)
for i in range(len(WEIGHTS)):
    sfx("tick", T["s2"] + ROW0 + i * ROWSTEP + 0.02, 0.7)
sfx("swoosh", T["s3"] + 0.3, 0.6)
for i, (_, _, off) in enumerate(MUSCLES):
    sfx("pop_a" if i % 2 == 0 else "pop_b", T["s3"] + off + 0.02, 0.6)
sfx("pop_b", T["s4"] + 0.3, 0.7)
sfx("swoosh", T["s4"] + 0.65, 0.55)
sfx("impact", T["s4"] + 1.22, 0.35)
sfx("pop_a", T["s4"] + 1.65, 0.6)
sfx("pop_a", T["s5"] + 0.35, 0.65)
sfx("pop_b", T["s5"] + 0.8, 0.65)
sfx("impact", T["s6"] + 0.3, 0.55)
sfx("pop_a", T["s6"] + 0.8, 0.65)
sfx("pop_b", T["s7"] + 0.35, 0.65)
sfx("pop_a", T["s7"] + 1.2, 0.6)
sfx("pop_b", T["s7"] + 1.6, 0.6)
sfx("chaching", T["s8"] + 0.25, 0.6)
sfx("riser", T["s8"] + 0.45, 0.5)
sfx("impact", T["s8"] + 1.65, 0.8)
sfx("ding", T["s9"] + 0.45, 0.55)
sfx("pop_a", T["s9"] + 0.9, 0.5)

SFX_LEN = {"impact": 0.9, "whoosh_a": 0.45, "whoosh_b": 0.38, "whoosh_c": 0.5, "pop_a": 0.12,
           "pop_b": 0.12, "tick": 0.05, "ding": 1.2, "chaching": 1.1, "riser": 1.2, "swoosh": 0.3}

# ---------------------------------------------------------------- svg pieces
CHECK = '<svg class="ico-check" viewBox="0 0 40 40"><path d="M7 21 L16 30 L33 10" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'

SHIRT = '''<svg id="s1-shirt" viewBox="0 0 300 300" width="300" height="300">
  <path d="M96 38 L128 26 L172 26 L204 38 L262 112 L270 206 L232 212 L222 132 L222 272 L78 272 L78 132 L68 212 L30 206 L38 112 Z"
        fill="#00C46A" stroke="#000" stroke-width="8" stroke-linejoin="round"/>
  <rect x="124" y="14" width="52" height="22" rx="7" fill="#00C46A" stroke="#000" stroke-width="7"/>
  <line x1="150" y1="36" x2="150" y2="128" stroke="#000" stroke-width="5"/>
  <circle cx="150" cy="58" r="8" fill="#FFD400" stroke="#000" stroke-width="3"/>
  <circle cx="150" cy="84" r="8" fill="#FFD400" stroke="#000" stroke-width="3"/>
  <circle cx="150" cy="110" r="8" fill="#FFD400" stroke="#000" stroke-width="3"/>
  <path d="M72 196 L228 196 L236 274 L64 274 Z" fill="#1F3BFF" stroke="#000" stroke-width="8" stroke-linejoin="round"/>
  <path d="M96 200 L80 270 M132 200 L116 270 M168 200 L152 270 M204 200 L188 270 M228 214 L222 270" stroke="#FFD400" stroke-width="5"/>
  <g id="s1-ok" opacity="0">
    <circle cx="252" cy="240" r="34" fill="#fff" stroke="#000" stroke-width="7"/>
    <path d="M236 241 L248 253 L269 228" fill="none" stroke="#00C46A" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
</svg>'''

FLAME = '<svg class="flame" viewBox="0 0 60 80"><path d="M30 4 C36 22 54 30 54 52 C54 68 43 78 30 78 C17 78 6 68 6 52 C6 38 16 32 20 20 C24 30 28 32 30 4 Z" fill="#FF5A36" stroke="#000" stroke-width="5"/><path d="M30 40 C34 50 42 54 42 62 C42 70 36 74 30 74 C24 74 18 70 18 62 C18 54 26 52 30 40 Z" fill="#FFD400"/></svg>'


def body(view, prefix):
    """Stylised human figure (front or back), muscles as named groups."""
    base = '''
    <circle cx="100" cy="40" r="27" class="b"/>
    <rect x="89" y="62" width="22" height="20" rx="6" class="b"/>
    <path d="M56 88 Q100 74 144 88 L152 150 Q148 200 138 236 L62 236 Q52 200 48 150 Z" class="b"/>
    <rect x="32" y="90" width="24" height="88" rx="12" class="b" transform="rotate(9 44 90)"/>
    <rect x="144" y="90" width="24" height="88" rx="12" class="b" transform="rotate(-9 156 90)"/>
    <rect x="22" y="172" width="21" height="82" rx="10" class="b" transform="rotate(5 32 172)"/>
    <rect x="157" y="172" width="21" height="82" rx="10" class="b" transform="rotate(-5 168 172)"/>
    <path d="M62 230 L138 230 L142 266 L58 266 Z" class="b"/>
    <rect x="60" y="252" width="38" height="114" rx="19" class="b"/>
    <rect x="102" y="252" width="38" height="114" rx="19" class="b"/>
    <rect x="65" y="358" width="29" height="88" rx="14" class="b"/>
    <rect x="106" y="358" width="29" height="88" rx="14" class="b"/>
    <ellipse cx="78" cy="450" rx="18" ry="8" class="b"/>
    <ellipse cx="122" cy="450" rx="18" ry="8" class="b"/>'''
    if view == "front":
        mus = f'''
    <g id="{prefix}-m-quad" class="mus"><ellipse cx="79" cy="306" rx="15" ry="46"/><ellipse cx="121" cy="306" rx="15" ry="46"/></g>
    <g id="{prefix}-m-core" class="mus"><rect x="78" y="146" width="44" height="82" rx="12"/></g>
    <g class="lines"><line x1="100" y1="148" x2="100" y2="226"/><line x1="80" y1="174" x2="120" y2="174"/><line x1="80" y1="200" x2="120" y2="200"/></g>'''
    else:
        mus = f'''
    <g id="{prefix}-m-core" class="mus"><rect x="80" y="186" width="40" height="44" rx="12"/></g>
    <g id="{prefix}-m-glute" class="mus"><ellipse cx="82" cy="252" rx="21" ry="19"/><ellipse cx="118" cy="252" rx="21" ry="19"/></g>
    <g id="{prefix}-m-ham" class="mus"><ellipse cx="79" cy="318" rx="14" ry="38"/><ellipse cx="121" cy="318" rx="14" ry="38"/></g>
    <g id="{prefix}-m-calf" class="mus"><ellipse cx="79" cy="392" rx="12" ry="30"/><ellipse cx="121" cy="392" rx="12" ry="30"/></g>'''
    return f'<svg class="fig" viewBox="0 0 200 462">{base}{mus}</svg>'


GAUGE = '''<svg id="s4-shoe" viewBox="0 0 440 250" width="440" height="250">
  <g id="s4-waves" fill="none" stroke="#7CFFC4" stroke-width="9" stroke-linecap="round">
    <path id="s4-w0" d="M70 222 Q220 250 370 222"/>
    <path id="s4-w1" d="M30 238 Q220 276 410 238" opacity=".6"/>
  </g>
  <g id="s4-sneaker">
    <path d="M48 150 L66 66 Q86 54 114 68 L168 98 Q206 110 248 112 L336 120 Q386 128 394 166 L396 180 L48 180 Z" fill="#fff" stroke="#000" stroke-width="8" stroke-linejoin="round"/>
    <path d="M40 172 L402 172 Q408 200 386 204 L60 204 Q34 202 40 172 Z" fill="#FF5A36" stroke="#000" stroke-width="8" stroke-linejoin="round"/>
    <path d="M120 84 L104 108 M144 96 L128 120 M168 106 L152 130" stroke="#000" stroke-width="7" stroke-linecap="round"/>
    <path d="M200 142 Q270 128 350 146" fill="none" stroke="#1F3BFF" stroke-width="10" stroke-linecap="round"/>
  </g>
</svg>'''

HOUSE = '''<svg id="s4-house" viewBox="0 0 140 140" width="130" height="130">
  <circle cx="70" cy="70" r="64" fill="#00C46A" stroke="#000" stroke-width="7"/>
  <path d="M30 70 L70 36 L110 70 L100 70 L100 104 L40 104 L40 70 Z" fill="#fff" stroke="#000" stroke-width="5" stroke-linejoin="round"/>
  <rect x="60" y="78" width="20" height="26" fill="#000"/>
</svg>'''

FOLD = '''<svg id="s5-fold" viewBox="0 0 260 170" width="260" height="170">
  <rect x="20" y="118" width="220" height="30" rx="12" fill="#1b1b24" stroke="#fff" stroke-width="5"/>
  <rect x="44" y="126" width="140" height="10" rx="5" fill="#7B2FFF"/>
  <g id="s5-handle"><path d="M220 128 L220 20 L176 20" fill="none" stroke="#00D1FF" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></g>
  <circle cx="220" cy="128" r="9" fill="#fff"/>
</svg>'''

CARRY = '''<svg id="s6-icon" viewBox="0 0 160 160" width="150" height="150">
  <circle cx="80" cy="80" r="74" fill="#00D1FF" stroke="#000" stroke-width="7"/>
  <circle cx="80" cy="46" r="14" fill="#000"/>
  <path d="M80 62 L80 104 M80 104 L66 134 M80 104 L94 134" stroke="#000" stroke-width="10" stroke-linecap="round" fill="none"/>
  <path d="M50 70 L80 74 L110 70" stroke="#000" stroke-width="9" stroke-linecap="round" fill="none"/>
  <rect x="30" y="60" width="100" height="12" rx="5" fill="#7B2FFF" stroke="#000" stroke-width="4" transform="rotate(-8 80 66)"/>
</svg>'''

TAG = '''<svg class="tag-bg" viewBox="0 0 100 100" preserveAspectRatio="none">
  <path d="M14 2 L98.5 2 L98.5 98 L14 98 L1.5 50 Z" fill="#FFD400" stroke="#000" stroke-width="9" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>
</svg><div class="tag-hole"></div>'''

STAR = '<svg class="star" viewBox="-32 -32 64 64"><path d="M0 -30 Q4 -4 30 0 Q4 4 0 30 Q-4 4 -30 0 Q-4 -4 0 -30 Z" fill="#fff" stroke="#000" stroke-width="3"/></svg>'

BAG = '<svg class="bag" viewBox="0 0 60 64"><path d="M8 20 L52 20 L56 60 L4 60 Z" fill="#000"/><path d="M19 24 L19 14 Q19 4 30 4 Q41 4 41 14 L41 24" fill="none" stroke="#000" stroke-width="6" stroke-linecap="round"/><circle cx="19" cy="28" r="3.5" fill="#FFD400"/><circle cx="41" cy="28" r="3.5" fill="#FFD400"/></svg>'

ARROW = '<svg id="s9-arrow" viewBox="0 0 120 170" width="120" height="170"><path d="M42 6 L78 6 L78 96 L112 96 L60 164 L8 96 L42 96 Z" fill="#FFD400" stroke="#000" stroke-width="8" stroke-linejoin="round"/></svg>'

# ---------------------------------------------------------------- html
videos = []
for i, (sid, clip, st, du) in enumerate(SCENES):
    videos.append(f'''      <div class="vwrap" id="vw-{sid}">
        <video id="v-{sid}" class="clip vid" src="assets/clips/{clip}.mp4" data-start="{st}" data-duration="{du}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
      </div>''')

rows = []
for i, (w, k) in enumerate(zip(WEIGHTS, KCAL)):
    rows.append(f'''          <div class="row" id="s2-row{i}">
            <div class="kg">{w}<small>KG</small></div>
            <div class="track"><div class="fill" id="s2-fill{i}" style="width:{k / KMAX * 100:.1f}%"></div></div>
            <div class="kc" id="s2-kc{i}">{k}</div>
          </div>''')

pills3 = "\n".join(
    f'          <div class="pill pill-cyan" id="s3-pill{i}">{CHECK}<span>{name}</span></div>'
    for i, (name, _, _) in enumerate(MUSCLES))

audios = []
lane_end = []
for i, (name, t, vol) in sorted(enumerate(SFX), key=lambda x: x[1][1]):
    lane = next((k for k, e in enumerate(lane_end) if e <= t), None)
    if lane is None:
        lane_end.append(0); lane = len(lane_end) - 1
    lane_end[lane] = t + SFX_LEN[name]
    audios.append(f'      <audio id="sfx-{i:02d}" class="clip" src="assets/sfx/{name}.wav" data-start="{t}" data-duration="{SFX_LEN[name]}" data-track-index="{9 + lane}" data-volume="{vol}"></audio>')

html = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf") format("truetype"); font-weight: 400; }}
      @font-face {{ font-family: "MontserratX"; src: url("assets/fonts/Montserrat.ttf") format("truetype"); font-weight: 100 900; }}
      :root {{
        --violet: #7B2FFF; --orange: #FF6B00; --cyan: #00D1FF; --yellow: #FFD400; --red: #FF2D55; --ink: #0b0b12;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Anton", sans-serif; color: #fff; }}
      .vwrap {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 1; }}
      .vid {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #vignette {{ position: absolute; inset: 0; z-index: 5; pointer-events: none;
        background: radial-gradient(ellipse 75% 60% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%),
                    linear-gradient(180deg, rgba(0,0,0,.38) 0%, rgba(0,0,0,0) 32%, rgba(0,0,0,0) 70%, rgba(0,0,0,.3) 100%); }}
      .scene {{ position: absolute; inset: 0; z-index: 10; }}
      #flash {{ position: absolute; inset: 0; z-index: 20; pointer-events: none; }}
      #flash-in {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
      #prog {{ position: absolute; left: 0; top: 0; width: 1080px; height: 12px; z-index: 30; background: rgba(0,0,0,.35); }}
      #prog-fill {{ position: absolute; left: 0; top: 0; width: 1080px; height: 12px; background: linear-gradient(90deg, var(--violet), var(--orange)); transform-origin: 0 50%; }}

      .stroke {{ -webkit-text-stroke: 12px #000; paint-order: stroke fill; }}
      .center {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; text-align: center; }}
      .hl {{ font-size: 100px; line-height: 1.02; letter-spacing: 1px; text-transform: uppercase; }}
      .blk {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; }}
      .blk-bg {{ position: absolute; inset: 0; background: var(--violet); border: 5px solid #000; border-radius: 10px; transform: skewX(-8deg); box-shadow: 0 10px 0 rgba(0,0,0,.45); }}
      .blk-bg.orange {{ background: var(--orange); }}
      .blk-txt {{ position: relative; font-size: 47px; line-height: 1.12; padding: 14px 34px; text-align: center; color: #fff; letter-spacing: .5px; }}
      .c-cyan {{ color: var(--cyan); }} .c-coral {{ color: #FF5A36; }} .c-yellow {{ color: var(--yellow); }} .c-orange {{ color: var(--orange); }}

      .badge {{ position: absolute; width: 104px; height: 104px; border-radius: 52px; background: var(--orange); border: 6px solid #000;
        font-size: 64px; line-height: 90px; text-align: center; color: #fff; box-shadow: 0 8px 0 rgba(0,0,0,.45); }}
      .pill {{ display: inline-flex; align-items: center; gap: 10px; font-family: "MontserratX", "Montserrat", sans-serif; font-weight: 900;
        font-size: 32px; padding: 12px 26px 12px 18px; border-radius: 999px; border: 5px solid #000; box-shadow: 0 6px 0 rgba(0,0,0,.45); }}
      .pill-cyan {{ background: var(--cyan); color: #000; }}
      .pill-white {{ background: #fff; color: #000; }}
      .ico-check {{ width: 34px; height: 34px; color: #000; }}

      /* s1 hook */
      #s1-hl {{ top: 300px; }}
      #s1-sub {{ top: 525px; }}
      #s1-shirtwrap {{ position: absolute; left: 60px; top: 650px; width: 340px; height: 340px; }}
      #s1-shirt {{ width: 340px; height: 340px; }}

      /* s2 kalori */
      .ttl {{ position: absolute; left: 76px; top: 300px; display: flex; align-items: center; gap: 22px; }}
      .ttl .badge {{ position: relative; flex: none; }}
      .ttl .blk {{ position: relative; margin: 0; }}
      .ttl .blk-txt {{ text-align: left; padding: 12px 30px; }}
      .flame {{ position: absolute; width: 64px; height: 86px; }}
      #s2-flame {{ left: 930px; top: 300px; }}
      #s2-panel {{ position: absolute; left: 108px; top: 470px; width: 864px; padding: 18px 30px 22px; background: rgba(11,11,18,.86);
        border: 5px solid #000; border-radius: 30px; box-shadow: 0 0 0 5px var(--violet), 0 14px 0 rgba(0,0,0,.45); }}
      .thead {{ display: flex; justify-content: space-between; font-family: "MontserratX", "Montserrat", sans-serif; font-weight: 900; font-size: 25px;
        letter-spacing: 2px; color: var(--cyan); padding: 4px 6px 10px; border-bottom: 3px solid rgba(255,255,255,.18); }}
      .row {{ display: flex; align-items: center; height: 101px; gap: 22px; border-bottom: 2px solid rgba(255,255,255,.08); }}
      .row:last-child {{ border-bottom: 0; }}
      .kg {{ width: 200px; font-size: 68px; line-height: 1; color: #fff; }}
      .kg small {{ font-size: 34px; margin-left: 4px; color: rgba(255,255,255,.75); }}
      .track {{ flex: 1; height: 40px; border-radius: 20px; background: rgba(255,255,255,.12); overflow: hidden; }}
      .fill {{ height: 40px; border-radius: 20px; background: linear-gradient(90deg, var(--violet), var(--orange)); transform-origin: 0 50%; }}
      .kc {{ width: 130px; text-align: right; font-size: 68px; line-height: 1; color: var(--yellow); }}
      #s2-note {{ position: absolute; left: 108px; width: 864px; top: 1300px; text-align: center; font-family: "MontserratX", "Montserrat", sans-serif;
        font-weight: 800; font-size: 24px; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}

      /* s3 otot */
      #s3-panel {{ position: absolute; left: 99px; top: 470px; width: 882px; height: 660px; background: rgba(11,11,18,.82);
        border: 5px solid #000; border-radius: 30px; box-shadow: 0 0 0 5px var(--orange), 0 14px 0 rgba(0,0,0,.45); }}
      .figcol {{ position: absolute; top: 20px; width: 380px; height: 620px; text-align: center; }}
      .figcol .lbl {{ font-family: "MontserratX", "Montserrat", sans-serif; font-weight: 900; font-size: 25px; letter-spacing: 3px; color: var(--cyan); }}
      .fig {{ width: 252px; height: 582px; margin-top: 8px; }}
      .fig .b {{ fill: #3a3a4e; stroke: #8a8aa8; stroke-width: 2; }}
      .fig .mus {{ fill: #55556e; }}
      .fig .mus.on {{ fill: var(--orange); }}
      .fig .lines line {{ stroke: rgba(0,0,0,.35); stroke-width: 3; }}
      #s3-pills {{ position: absolute; left: 60px; width: 960px; top: 1160px; display: flex; flex-wrap: wrap; justify-content: center; gap: 16px 16px; }}
      #s3-note {{ position: absolute; left: 0; width: 1080px; top: 1345px; text-align: center; font-family: "MontserratX", "Montserrat", sans-serif;
        font-weight: 800; font-size: 22px; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}

      /* s4 tips */
      #s4-badge {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 290px; font-size: 62px; line-height: 1;
        padding: 14px 40px 16px; background: var(--cyan); color: #000; border: 6px solid #000; border-radius: 18px; box-shadow: 0 8px 0 rgba(0,0,0,.45); }}
      #s4-txt {{ top: 420px; }}
      #s4-gwrap {{ position: absolute; left: 270px; top: 1225px; width: 440px; height: 250px; }}
      #s4-hwrap {{ position: absolute; left: 740px; top: 1245px; width: 130px; height: 130px; }}

      /* s5-s7 usp */
      #s5-hl, #s7-hl {{ top: 300px; }}
      #s5-sub {{ top: 418px; }}
      #s5-foldwrap {{ position: absolute; left: 410px; top: 540px; width: 260px; height: 170px; }}
      #s6-hl {{ top: 1250px; }}
      #s6-sub {{ top: 1368px; }}
      #s6-iconwrap {{ position: absolute; left: 852px; top: 1236px; width: 150px; height: 150px; }}
      #s7-pills {{ position: absolute; left: 0; width: 1080px; top: 525px; display: flex; justify-content: center; gap: 18px; }}
      #s7-ring {{ position: absolute; left: 330px; top: 900px; width: 340px; height: 340px; border-radius: 50%; border: 10px solid var(--cyan);
        box-shadow: 0 0 0 6px #000, inset 0 0 0 6px #000; }}

      /* s8 harga */
      #s8-tagwrap {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 380px; }}
      .tag-bg {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; overflow: visible; }}
      .tag-hole {{ position: absolute; left: 44px; top: 50%; width: 30px; height: 30px; margin-top: -15px; border-radius: 50%; background: #000; }}
      #s8-tagtxt {{ position: relative; padding: 22px 46px 26px 118px; display: flex; flex-direction: column; align-items: center;
        color: #000; line-height: 1.0; white-space: nowrap; }}
      #s8-tagtxt .a {{ font-size: 70px; }}
      #s8-tagtxt .b {{ font-size: 100px; }}
      .star {{ position: absolute; width: 64px; height: 64px; }}
      #s8-stampwrap {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 690px; }}
      #s8-stamp {{ font-size: 92px; line-height: 1; padding: 18px 40px 22px; color: #fff; background: var(--red); border: 8px solid #fff;
        border-radius: 18px; box-shadow: 0 0 0 7px #000, 0 14px 0 7px rgba(0,0,0,.45); }}

      /* s9 cta */
      #s9-pill {{ position: absolute; left: 40px; top: 1430px; display: flex; align-items: center; gap: 16px; padding: 18px 34px 18px 24px;
        background: var(--yellow); color: #000; border: 6px solid #000; border-radius: 999px; box-shadow: 0 10px 0 rgba(0,0,0,.5);
        font-family: "MontserratX", "Montserrat", sans-serif; font-weight: 900; font-size: 47px; line-height: 1; white-space: nowrap; }}
      .bag {{ width: 56px; height: 60px; }}
      #s9-arrowwrap {{ position: absolute; left: 110px; top: 1560px; width: 120px; height: 170px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(videos)}

      <div id="vignette" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1"></div>

      <!-- S1 HOOK -->
      <div id="s1" class="clip scene" data-start="{T['s1']}" data-duration="{DU['s1']}" data-track-index="2">
        <div id="s1-hl" class="center hl stroke"><div id="s1-l1" class="c-cyan">10 MINIT</div><div id="s1-l2">BRISKWALK</div></div>
        <div id="s1-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">RAYA 2027 BOLEH PAKAI <span class="c-cyan">WANZAR</span></div></div>
        <div id="s1-shirtwrap">{SHIRT}
          <div id="s1-st0" class="star" style="left:-18px;top:-10px">{STAR}</div>
          <div id="s1-st1" class="star" style="left:290px;top:20px">{STAR}</div>
          <div id="s1-st2" class="star" style="left:-10px;top:250px">{STAR}</div>
        </div>
      </div>

      <!-- S2 EDUCATION 1: KALORI -->
      <div id="s2" class="clip scene" data-start="{T['s2']}" data-duration="{DU['s2']}" data-track-index="2">
        <div id="s2-ttl" class="ttl">
          <div class="badge" id="s2-badge">1</div>
          <div class="blk" id="s2-blk"><div class="blk-bg"></div><div class="blk-txt">KALORI TERBAKAR<br><span class="c-cyan">10 MINIT BRISKWALK</span></div></div>
        </div>
        <div id="s2-flame" class="flame">{FLAME}</div>
        <div id="s2-panel">
          <div class="thead"><span>BERAT BADAN</span><span>KALORI (KCAL)*</span></div>
{chr(10).join(rows)}
        </div>
        <div id="s2-note">*Anggaran untuk 10 minit briskwalk · MET 4.8 (2024 Adult Compendium)</div>
      </div>

      <!-- S3 EDUCATION 2: OTOT -->
      <div id="s3" class="clip scene" data-start="{T['s3']}" data-duration="{DU['s3']}" data-track-index="2">
        <div id="s3-ttl" class="ttl">
          <div class="badge" id="s3-badge">2</div>
          <div class="blk" id="s3-blk"><div class="blk-bg"></div><div class="blk-txt">OTOT YANG<br><span class="c-cyan">DILATIH SEMASA BRISKWALK</span></div></div>
        </div>
        <div id="s3-panel">
          <div class="figcol" style="left:40px"><div class="lbl">DEPAN</div>{body("front", "f")}</div>
          <div class="figcol" style="left:452px"><div class="lbl">BELAKANG</div>{body("back", "k")}</div>
        </div>
        <div id="s3-pills">
{pills3}
        </div>
        <div id="s3-note">Sumber: Physiopedia · Peloton · Countryfile</div>
      </div>

      <!-- S4 TIPS -->
      <div id="s4" class="clip scene" data-start="{T['s4']}" data-duration="{DU['s4']}" data-track-index="2">
        <div id="s4-badge">TIPS</div>
        <div id="s4-txt" class="blk"><div class="blk-bg"></div><div class="blk-txt">PAKAI KASUT<br><span class="c-cyan">WALAUPUN DALAM RUMAH</span></div></div>
        <div id="s4-gwrap">{GAUGE}</div>
        <div id="s4-hwrap">{HOUSE}</div>
      </div>

      <!-- S5 USP: LIPAT -->
      <div id="s5" class="clip scene" data-start="{T['s5']}" data-duration="{DU['s5']}" data-track-index="2">
        <div id="s5-hl" class="center hl stroke"><span class="c-cyan">BOLEH LIPAT</span></div>
        <div id="s5-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">&amp; SIMPAN ✓</div></div>
        <div id="s5-foldwrap">{FOLD}</div>
      </div>

      <!-- S6 USP: RINGAN -->
      <div id="s6" class="clip scene" data-start="{T['s6']}" data-duration="{DU['s6']}" data-track-index="2">
        <div id="s6-hl" class="center hl stroke"><span class="c-yellow">TAK BERAT!</span></div>
        <div id="s6-sub" class="blk"><div class="blk-bg orange"></div><div class="blk-txt">BOLEH ANGKAT SEORANG</div></div>
        <div id="s6-iconwrap">{CARRY}</div>
      </div>

      <!-- S7 USP: REMOTE -->
      <div id="s7" class="clip scene" data-start="{T['s7']}" data-duration="{DU['s7']}" data-track-index="2">
        <div id="s7-hl" class="center hl stroke">ADA <span class="c-cyan">REMOTE</span><br>CONTROL!</div>
        <div id="s7-pills">
          <div class="pill pill-cyan" id="s7-pill0">{CHECK}<span>START / STOP</span></div>
          <div class="pill pill-cyan" id="s7-pill1">{CHECK}<span>LARAS SPEED</span></div>
        </div>
        <div id="s7-ringwrap" style="position:absolute;left:0;top:0;width:1080px;height:1920px" data-layout-ignore><div id="s7-ring"></div></div>
      </div>

      <!-- S8 HARGA -->
      <div id="s8" class="clip scene" data-start="{T['s8']}" data-duration="{DU['s8']}" data-track-index="2">
        <div id="s8-tagwrap">{TAG}<div id="s8-tagtxt"><div class="a">HARGA TENGAH</div><div class="b">PROMO!</div></div>
          <div id="s8-star0" class="star" style="left:-14px;top:-40px">{STAR}</div>
          <div id="s8-star1" class="star" style="right:-34px;top:-34px">{STAR}</div>
          <div id="s8-star2" class="star" style="right:-30px;bottom:-34px">{STAR}</div>
          <div id="s8-star3" class="star" style="left:70px;bottom:-44px">{STAR}</div>
        </div>
        <div id="s8-stampwrap"><div id="s8-stamp">RUGI TAK GRAB!</div></div>
      </div>

      <!-- S9 CTA -->
      <div id="s9" class="clip scene" data-start="{T['s9']}" data-duration="{DU['s9']}" data-track-index="2">
        <div id="s9-pill">{BAG}<span>CHECKOUT DI BEG KUNING</span></div>
        <div id="s9-arrowwrap">{ARROW}</div>
      </div>

      <div id="flash" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3"><div id="flash-in"></div></div>
      <div id="prog" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="4"><div id="prog-fill"></div></div>
{chr(10).join(audios)}
    </div>

    <script>
      const tl = gsap.timeline({{ paused: true }});
      const S = {{ {", ".join(f"{sid}: {st}" for sid, _, st, _ in SCENES)} }};
      const D = {{ {", ".join(f"{sid}: {du}" for sid, _, _, du in SCENES)} }};
      const POP = "back.out(2.2)";

      // ---- every clip: quick punch-in 1.18 -> 1.04 (0.35s) then slow push; white flash on cuts
      Object.keys(S).forEach((sid, i) => {{
        const w = "#vw-" + sid;
        tl.fromTo(w, {{ scale: 1.18 }}, {{ scale: 1.04, duration: 0.35, ease: "power2.out" }}, S[sid]);
        tl.fromTo(w, {{ scale: 1.04 }}, {{ scale: 1.09, duration: D[sid] - 0.35, ease: "none", immediateRender: false }}, S[sid] + 0.35);
        if (i > 0) tl.fromTo("#flash-in", {{ opacity: 0.75 }}, {{ opacity: 0, duration: 0.2, ease: "power1.out", immediateRender: false }}, S[sid]);
      }});
      tl.fromTo("#prog-fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {TOTAL}, ease: "none" }}, 0);

      // ---- S1 hook (headline already on frame 0)
      tl.fromTo("#s1-l1", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.1, duration: 0.06 }}, {{ scale: 1, duration: 0.2, ease: "power2.out" }}], transformOrigin: "50% 100%" }}, 0.03);
      tl.fromTo("#s1-l2", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.1, duration: 0.06 }}, {{ scale: 1, duration: 0.2, ease: "power2.out" }}], transformOrigin: "50% 0%" }}, 0.06);
      tl.fromTo("#vw-s1", {{ x: 0, y: 0 }}, {{ keyframes: [{{ x: -16, y: 10, duration: 0.04 }}, {{ x: 14, y: -12, duration: 0.04 }}, {{ x: -10, y: 8, duration: 0.04 }}, {{ x: 8, y: -4, duration: 0.04 }}, {{ x: -4, y: 2, duration: 0.04 }}, {{ x: 0, y: 0, duration: 0.05 }}] }}, 0.04);
      tl.fromTo("#s1-hl", {{ x: 0, y: 0 }}, {{ keyframes: [{{ x: 12, y: -8, duration: 0.04 }}, {{ x: -10, y: 8, duration: 0.04 }}, {{ x: 6, y: -4, duration: 0.04 }}, {{ x: 0, y: 0, duration: 0.05 }}] }}, 0.04);
      tl.fromTo("#s1-sub", {{ opacity: 0, x: -700 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, 0.45);
      tl.fromTo("#s1-shirtwrap", {{ opacity: 0, scale: 0.3, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, 0.9);
      [0, 1, 2].forEach(i => {{
        tl.fromTo("#s1-st" + i, {{ scale: 0, rotation: 0 }}, {{ keyframes: [{{ scale: 1.2, rotation: 45, duration: 0.3 }}, {{ scale: 0.7, rotation: 90, duration: 0.4 }}, {{ scale: 1.1, rotation: 135, duration: 0.4 }}, {{ scale: 0.8, rotation: 180, duration: 0.4 }}, {{ scale: 1, rotation: 225, duration: 0.4 }}] }}, 1.2 + i * 0.15);
      }});
      tl.fromTo("#s1-ok", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP, svgOrigin: "252 240" }}, 1.88);
      tl.fromTo("#s1-shirt", {{ y: 0 }}, {{ keyframes: [{{ y: -10, duration: 0.4, ease: "sine.inOut" }}, {{ y: 0, duration: 0.4, ease: "sine.inOut" }}, {{ y: -10, duration: 0.4, ease: "sine.inOut" }}, {{ y: 0, duration: 0.4, ease: "sine.inOut" }}], immediateRender: false }}, 2.3);

      // ---- S2 kalori table
      const s2 = S.s2;
      tl.fromTo("#s2-badge", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, s2 + 0.15);
      tl.fromTo("#s2-blk", {{ opacity: 0, x: -400 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s2 + 0.25);
      tl.fromTo("#s2-flame", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: POP }}, s2 + 0.5);
      tl.fromTo("#s2-flame", {{ scaleY: 1 }}, {{ keyframes: [{{ scaleY: 1.12, duration: 0.25 }}, {{ scaleY: 0.95, duration: 0.25 }}, {{ scaleY: 1.1, duration: 0.25 }}, {{ scaleY: 1, duration: 0.25 }}], transformOrigin: "50% 100%", immediateRender: false }}, s2 + 6.0);
      tl.fromTo("#s2-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s2 + 0.35);
      for (let i = 0; i < {len(WEIGHTS)}; i++) {{
        const t0 = s2 + {ROW0} + i * {ROWSTEP};
        tl.fromTo("#s2-row" + i, {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, t0);
        tl.fromTo("#s2-fill" + i, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.55, ease: "power2.out" }}, t0 + 0.08);
        tl.fromTo("#s2-kc" + i, {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: POP }}, t0 + 0.3);
      }}
      tl.fromTo("#s2-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s2 + 1.2);

      // ---- S3 muscles
      const s3 = S.s3;
      tl.fromTo("#s3-badge", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, s3 + 0.15);
      tl.fromTo("#s3-blk", {{ opacity: 0, x: -400 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s3 + 0.25);
      tl.fromTo("#s3-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s3 + 0.35);
      const MUS = {json.dumps(MUSCLES)};
      MUS.forEach(([name, ids, off], i) => {{
        tl.fromTo("#s3-pill" + i, {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, s3 + off);
        ids.forEach(id => {{
          ["#f-" + id, "#k-" + id].forEach(sel => {{
            if (!document.querySelector(sel)) return;
            tl.fromTo(sel, {{ fill: "#55556e" }}, {{ fill: "#FF5A36", duration: 0.2 }}, s3 + off);
            tl.fromTo(sel, {{ opacity: 1 }}, {{ keyframes: [{{ opacity: 0.55, duration: 0.15 }}, {{ opacity: 1, duration: 0.15 }}, {{ opacity: 0.6, duration: 0.15 }}, {{ opacity: 1, duration: 0.15 }}], immediateRender: false }}, s3 + off + 0.2);
          }});
        }});
      }});
      tl.fromTo("#s3-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s3 + 1.0);

      // ---- S4 tips
      const s4 = S.s4;
      tl.fromTo("#s4-badge", {{ scale: 0, rotation: 12 }}, {{ scale: 1, rotation: -3, duration: 0.4, ease: POP }}, s4 + 0.2);
      tl.fromTo("#s4-txt", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, s4 + 0.55);
      tl.fromTo("#s4-gwrap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, s4 + 0.9);
      tl.fromTo("#s4-sneaker", {{ y: -90, rotation: -8 }}, {{ y: 0, rotation: 0, duration: 0.32, ease: "power3.in", svgOrigin: "220 180" }}, s4 + 0.9);
      tl.fromTo("#s4-waves", {{ opacity: 0, scale: 0.6 }}, {{ keyframes: [{{ opacity: 1, scale: 1.05, duration: 0.25 }}, {{ opacity: 0.25, scale: 1.2, duration: 0.6 }}, {{ opacity: 1, scale: 1.0, duration: 0.25 }}, {{ opacity: 0.25, scale: 1.2, duration: 0.6 }}, {{ opacity: 1, scale: 1.0, duration: 0.25 }}], svgOrigin: "220 230" }}, s4 + 1.22);
      tl.fromTo("#s4-hwrap", {{ opacity: 0, scale: 0, rotation: -30 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, s4 + 1.62);

      // ---- S5 lipat
      const s5 = S.s5;
      tl.fromTo("#s5-hl", {{ scale: 1.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "power3.out" }}, s5 + 0.3);
      tl.fromTo("#s5-sub", {{ opacity: 0, x: 500 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s5 + 0.75);
      tl.fromTo("#s5-foldwrap", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, s5 + 1.0);
      tl.fromTo("#s5-handle", {{ rotation: 0 }}, {{ keyframes: [{{ rotation: -88, duration: 0.7, ease: "power2.inOut" }}, {{ rotation: -88, duration: 0.5 }}, {{ rotation: 0, duration: 0.6, ease: "power2.inOut" }}, {{ rotation: -88, duration: 0.7, ease: "power2.inOut" }}], svgOrigin: "220 128" }}, s5 + 1.2);

      // ---- S6 ringan
      const s6 = S.s6;
      tl.fromTo("#s6-hl", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power3.out" }}, s6 + 0.28);
      tl.fromTo("#s6-sub", {{ opacity: 0, x: -500 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s6 + 0.7);
      tl.fromTo("#s6-iconwrap", {{ opacity: 0, scale: 0, rotation: -30 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, s6 + 0.8);

      // ---- S7 remote
      const s7 = S.s7;
      tl.fromTo("#s7-hl", {{ scale: 1.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "power3.out" }}, s7 + 0.3);
      tl.fromTo("#s7-pill0", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, s7 + 1.2);
      tl.fromTo("#s7-pill1", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, s7 + 1.6);
      tl.fromTo("#s7-ring", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "power2.out" }}, s7 + 1.4);
      tl.to("#s7-ring", {{ opacity: 0, duration: 0.25 }}, s7 + 3.6);
      tl.to("#s7-ring", {{ keyframes: [{{ scale: 1.08, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}, {{ scale: 1.08, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}, {{ scale: 1.08, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}] }}, s7 + 1.8);

      // ---- S8 harga
      const s8 = S.s8;
      tl.fromTo("#s8-tagwrap", {{ opacity: 0, scale: 0.4, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: 0.45, ease: POP }}, s8 + 0.2);
      [0, 1, 2, 3].forEach(i => {{
        tl.fromTo("#s8-star" + i, {{ scale: 0, rotation: 0 }}, {{ keyframes: [{{ scale: 1.2, rotation: 45, duration: 0.3 }}, {{ scale: 0.7, rotation: 90, duration: 0.35 }}, {{ scale: 1.1, rotation: 135, duration: 0.35 }}, {{ scale: 0.8, rotation: 180, duration: 0.35 }}, {{ scale: 1, rotation: 225, duration: 0.35 }}] }}, s8 + 0.45 + i * 0.12);
      }});
      tl.fromTo("#s8-stampwrap", {{ opacity: 0, scale: 2.6, rotation: 0 }}, {{ opacity: 1, scale: 1, rotation: -8, duration: 0.18, ease: "power4.in" }}, s8 + 1.5);
      tl.fromTo("#vw-s8", {{ x: 0, y: 0 }}, {{ keyframes: [{{ x: -12, y: 8, duration: 0.04 }}, {{ x: 10, y: -8, duration: 0.04 }}, {{ x: -6, y: 4, duration: 0.04 }}, {{ x: 0, y: 0, duration: 0.05 }}] }}, s8 + 1.68);

      // ---- S9 CTA
      const s9 = S.s9;
      tl.fromTo("#s9-pill", {{ opacity: 0, x: -600 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "back.out(1.4)" }}, s9 + 0.3);
      tl.to("#s9-pill", {{ keyframes: [{{ scale: 1.05, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}, {{ scale: 1.05, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}], transformOrigin: "0% 50%" }}, s9 + 1.5);
      tl.fromTo("#s9-arrowwrap", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, s9 + 0.8);
      tl.to("#s9-arrowwrap", {{ keyframes: [{{ y: 26, duration: 0.3, ease: "sine.inOut" }}, {{ y: 0, duration: 0.3, ease: "sine.inOut" }}, {{ y: 26, duration: 0.3, ease: "sine.inOut" }}, {{ y: 0, duration: 0.3, ease: "sine.inOut" }}, {{ y: 26, duration: 0.3, ease: "sine.inOut" }}, {{ y: 0, duration: 0.3, ease: "sine.inOut" }}, {{ y: 26, duration: 0.3, ease: "sine.inOut" }}, {{ y: 0, duration: 0.3, ease: "sine.inOut" }}] }}, s9 + 1.1);

      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
for _a, _b in {"#7B2FFF": "#1F3BFF", "#FF6B00": "#00C46A", "#00D1FF": "#7CFFC4", "#FF2D55": "#E4002B"}.items():
    html = html.replace(_a, _b)
open(OUT, "w").write(html)
print("kcal", KCAL, "sfx", len(SFX))
