#!/usr/bin/env python3
"""Generate the Hyperframes composition (index.html) for the Soarfly Treadmill ad.

Format B (tanpa voiceover), "Target 10,000 langkah sehari tahun 2027?" version, bold palette:
  electric blue #0057FF · blaze orange #FF5A00 · ice cyan #7DF9FF · red #FF1F3D · yellow #FFD400 (harga/CTA only)
"""
import sys, json

OUT = sys.argv[1]

# ---------------------------------------------------------------- timing
_DUR = [  # id, clip file, duration
    ("s1", "y1_hook", 4.0),
    ("s2", "y2_kalori", 10.0),
    ("s3", "y3_laju", 6.5),
    ("s4", "y4_tips", 5.0),
    ("s5", "y5_tv", 4.0),
    ("s6", "y6_remote", 3.5),
    ("s7", "y7_senyap", 4.0),
    ("s8", "y8_harga", 3.5),
    ("s9", "y9_cta", 4.0),
]
SCENES, _t = [], 0.0
for _sid, _clip, _d in _DUR:
    SCENES.append((_sid, _clip, round(_t, 3), _d)); _t += _d
TOTAL = round(_t, 3)
T = {sid: st for sid, _, st, _ in SCENES}
DU = {sid: du for sid, _, _, du in SCENES}

# ---------------------------------------------------------------- data
# CADENCE-Adults (Tudor-Locke et al. 2019, IJBNPA, Table 2): treadmill speed -> mean cadence & METs (21-40 y)
#   mph : steps/min, METs
CAD = [(2.0, 96.1, 2.9), (2.5, 105.8, 3.4), (3.0, 113.6, 4.0), (3.5, 121.5, 5.0), (4.0, 129.0, 6.2)]
STEPS = 10000
SPEEDS = []  # (km/j label, km, minutes)
for mph, spm, met in CAD:
    kmh = mph * 1.609344
    mins = STEPS / spm
    SPEEDS.append((kmh, kmh * mins / 60, mins))
DMAX = 9.0

# Edu 1: kcal for 10,000 steps at 4.8 km/j (3.0 mph): MET 4.0, 88 min. kcal = MET x 3.5 x kg / 200 x min (ACSM)
REF_MPH, REF_SPM, REF_MET = CAD[2]
REF_MIN = STEPS / REF_SPM
WEIGHTS = [65, 75, 85, 95, 105, 115]
KCAL = [int(round(REF_MET * 3.5 * w / 200 * REF_MIN / 5.0) * 5) for w in WEIGHTS]  # 400 460 525 585 645 710
KMAX = 750

ROW0, ROWSTEP = 0.9, 0.72   # kalori rows
SROW0, SROWSTEP = 0.9, 0.85  # pace rows (briskwalk / jogging / running)

# Edu 2: 2024 Adult Compendium of Physical Activities (Herrmann et al. 2024, pacompendium.com)
#   17358 walking, treadmill, 3.5-3.9 mph (5.6-6.3 km/h) "brisk"          MET 4.8
#   12405/12408 running/jogging (treadmill) 4.0-4.9 mph (6.4-7.9 km/h)      MET 6.5
#   12030+ running, 5.0 mph (8.0 km/h) and faster                           MET 8.5+
PACES = [  # key, label, intensity, lo km/j, hi km/j (None = and above)
    ("walk", "BRISKWALK", "INTENSITI SEDERHANA", 5.6, 6.3),
    ("jog", "JOGGING", "INTENSITI TINGGI", 6.4, 7.9),
    ("run", "RUNNING", "INTENSITI SANGAT TINGGI", 8.0, None),
]
PMIN, PMAX = 4.0, 10.0  # scale of the range bars (km/j)


def hm(mins):
    m = int(round(mins)); return f"{m // 60}J {m % 60:02d}M"


def dec(x, nd=1):
    return f"{x:.{nd}f}".replace(".", ",")

# ---------------------------------------------------------------- sfx
SFX = []  # (file, abs time, volume)
def sfx(name, t, vol=0.8):
    SFX.append((name, round(t, 3), vol))

sfx("impact", 0.02, 0.85)
sfx("whoosh_a", 0.45, 0.7)
sfx("pop_a", 0.95, 0.7)
for _k in range(8):
    sfx("tick", 1.1 + _k * 0.19, 0.55)
sfx("ding", 2.65, 0.5)
sfx("pop_b", 2.68, 0.6)
whooshes = ["whoosh_b", "whoosh_c", "whoosh_a"]
for i, (sid, _, st, _) in enumerate(SCENES[1:]):
    sfx(whooshes[i % 3], st - 0.12, 0.6)
sfx("swoosh", T["s2"] + 0.3, 0.6)
for i in range(len(WEIGHTS)):
    sfx("tick", T["s2"] + ROW0 + i * ROWSTEP + 0.02, 0.7)
sfx("swoosh", T["s3"] + 0.3, 0.6)
for i in range(len(PACES)):
    sfx("tick", T["s3"] + SROW0 + i * SROWSTEP + 0.02, 0.7)
    sfx("pop_a", T["s3"] + SROW0 + i * SROWSTEP + 0.4, 0.5)
sfx("pop_b", T["s4"] + 0.3, 0.7)
sfx("swoosh", T["s4"] + 0.65, 0.55)
sfx("impact", T["s4"] + 1.22, 0.35)
sfx("pop_a", T["s4"] + 1.65, 0.6)
sfx("impact", T["s5"] + 0.3, 0.5)
sfx("pop_b", T["s5"] + 0.75, 0.65)
sfx("pop_a", T["s5"] + 1.05, 0.6)
sfx("pop_b", T["s6"] + 0.3, 0.65)
sfx("pop_a", T["s6"] + 0.75, 0.6)
for _k in range(6):
    sfx("tick", T["s6"] + 1.2 + _k * 0.28, 0.6)
sfx("ding", T["s6"] + 2.9, 0.4)
sfx("swoosh", T["s7"] + 0.3, 0.55)
sfx("pop_b", T["s7"] + 0.75, 0.6)
sfx("pop_a", T["s7"] + 1.1, 0.5)
sfx("chaching", T["s8"] + 0.25, 0.6)
sfx("riser", T["s8"] + 0.45, 0.5)
sfx("impact", T["s8"] + 1.65, 0.8)
sfx("ding", T["s9"] + 0.45, 0.55)
sfx("pop_a", T["s9"] + 0.9, 0.5)

SFX_LEN = {"impact": 0.9, "whoosh_a": 0.45, "whoosh_b": 0.38, "whoosh_c": 0.5, "pop_a": 0.12,
           "pop_b": 0.12, "tick": 0.05, "ding": 1.2, "chaching": 1.1, "riser": 1.2, "swoosh": 0.3}

# ---------------------------------------------------------------- svg pieces
CHECK = '<svg class="ico-check" viewBox="0 0 40 40"><path d="M7 21 L16 30 L33 10" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'

COUNTER = '''<svg id="s1-ring" viewBox="0 0 300 300" width="300" height="300">
  <circle cx="150" cy="150" r="136" fill="rgba(11,11,18,.86)" stroke="#000" stroke-width="10"/>
  <circle cx="150" cy="150" r="112" fill="none" stroke="rgba(255,255,255,.16)" stroke-width="24"/>
  <circle id="s1-arc" cx="150" cy="150" r="112" fill="none" stroke="#00D1FF" stroke-width="24" stroke-linecap="round"
          stroke-dasharray="703.7" stroke-dashoffset="703.7" transform="rotate(-90 150 150)"/>
  <g id="s1-feet" fill="#fff">
    <ellipse cx="136" cy="78" rx="9" ry="14" transform="rotate(-12 136 78)"/><circle cx="132" cy="96" r="6"/>
    <ellipse cx="166" cy="68" rx="9" ry="14" transform="rotate(12 166 68)"/><circle cx="169" cy="86" r="6"/>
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

def runner(kind):
    """Stick figure: walk / jog / run (more lean + stride each step)."""
    P = {
        "walk": dict(lean=4, head=(52, 20), hip=(50, 62), arms="M52 36 L40 54 M52 36 L64 52", legs="M50 62 L40 92 M50 62 L62 92"),
        "jog": dict(lean=10, head=(56, 20), hip=(50, 60), arms="M54 34 L38 46 L44 58 M54 34 L68 44 L76 34", legs="M50 60 L36 78 L30 94 M50 60 L66 76 L64 94"),
        "run": dict(lean=18, head=(62, 20), hip=(50, 58), arms="M58 34 L38 40 L40 56 M58 34 L74 46 L86 36", legs="M50 58 L28 70 L18 88 M50 58 L72 76 L70 96"),
    }[kind]
    hx, hy = P["head"]; px, py = P["hip"]
    return (f'<svg class="pico" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#FF6B00" stroke="#000" stroke-width="5"/>'
            f'<g fill="none" stroke="#000" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M{hx - 4} {hy + 10} L{px} {py}"/><path d="{P["arms"]}"/><path d="{P["legs"]}"/></g>'
            f'<circle cx="{hx}" cy="{hy}" r="9" fill="#000"/></svg>')


TV = '''<svg id="s5-tv" viewBox="0 0 170 150" width="150" height="132">
  <rect x="8" y="8" width="154" height="96" rx="10" fill="#0b0b12" stroke="#fff" stroke-width="7"/>
  <rect x="20" y="20" width="130" height="72" rx="4" fill="#00D1FF"/>
  <path d="M70 92 L100 92 L104 108 L66 108 Z" fill="#fff"/>
  <g id="s5-mini"><rect x="40" y="122" width="90" height="16" rx="7" fill="#7B2FFF" stroke="#fff" stroke-width="4"/></g>
</svg>'''

REMOTE_LCD = '''<div id="s6-lcd"><div class="lab">SPEED</div><div id="s6-spd">3,0</div><div class="unit">KM/J</div></div>'''

QUIET = '''<svg id="s7-ico" viewBox="0 0 160 160" width="150" height="150">
  <circle cx="80" cy="80" r="74" fill="#00D1FF" stroke="#000" stroke-width="7"/>
  <path d="M38 64 L58 64 L82 42 L82 118 L58 96 L38 96 Z" fill="#000"/>
  <g id="s7-waves" fill="none" stroke="#000" stroke-width="7" stroke-linecap="round">
    <path d="M96 66 Q104 80 96 94"/><path d="M108 56 Q122 80 108 104"/>
  </g>
  <path id="s7-slash" d="M34 126 L126 34" stroke="#FF2D55" stroke-width="12" stroke-linecap="round"/>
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

srows = []
for i, (key, lab, inten, lo, hi) in enumerate(PACES):
    left = (lo - PMIN) / (PMAX - PMIN) * 100
    right = ((hi if hi else PMAX) - PMIN) / (PMAX - PMIN) * 100
    val = f"{dec(lo)}–{dec(hi)}" if hi else f"{dec(lo)}+"
    srows.append(f'''          <div class="prow" id="s3-row{i}">
            <div class="ptop"><div class="picw" id="s3-ic{i}">{runner(key)}</div>
              <div class="pname"><div class="pl">{lab}</div><div class="pi">{inten}</div></div>
              <div class="pval" id="s3-val{i}">{val}<small>KM/J</small></div></div>
            <div class="ptrack"><div class="pseg{" open" if not hi else ""}" id="s3-seg{i}" style="left:{left:.1f}%;width:{right - left:.1f}%"></div></div>
          </div>''')
ticks = "".join(f'<span style="left:{(k - PMIN) / (PMAX - PMIN) * 100:.1f}%">{k}</span>' for k in range(int(PMIN), int(PMAX) + 1, 2))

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
      #s1-ringwrap {{ position: absolute; left: 60px; top: 660px; width: 320px; height: 320px; }}
      #s1-ring {{ position: absolute; left: 10px; top: 10px; width: 300px; height: 300px; }}
      #s1-num {{ position: absolute; left: 0; width: 320px; top: 126px; text-align: center; font-size: 62px; line-height: 1; color: #fff; }}
      #s1-lbl {{ position: absolute; left: 0; width: 320px; top: 198px; text-align: center; font-family: "MontserratX", sans-serif; font-weight: 900;
        font-size: 20px; letter-spacing: 2px; color: var(--cyan); }}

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
      .kc {{ width: 150px; text-align: right; font-size: 68px; line-height: 1; color: var(--cyan); }}
      #s2-note {{ position: absolute; left: 108px; width: 864px; top: 1200px; text-align: center; font-family: "MontserratX", "Montserrat", sans-serif;
        font-weight: 800; font-size: 24px; line-height: 1.35; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}

      /* s3 pace (briskwalk / jogging / running) */
      #s3-panel {{ position: absolute; left: 108px; top: 470px; width: 864px; padding: 14px 34px 26px; background: rgba(11,11,18,.86);
        border: 5px solid #000; border-radius: 30px; box-shadow: 0 0 0 5px var(--orange), 0 14px 0 rgba(0,0,0,.45); }}
      .prow {{ padding: 18px 0 20px; border-bottom: 2px solid rgba(255,255,255,.1); }}
      .prow:last-of-type {{ border-bottom: 0; }}
      .ptop {{ display: flex; align-items: center; gap: 22px; }}
      .picw {{ width: 104px; height: 104px; flex: none; }}
      .pico {{ width: 104px; height: 104px; }}
      .pname {{ flex: 1; }}
      .pl {{ font-size: 62px; line-height: 1; }}
      .pi {{ font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 22px; letter-spacing: 1.5px; color: rgba(255,255,255,.7); margin-top: 6px; }}
      .pval {{ font-size: 64px; line-height: 1; color: var(--cyan); white-space: nowrap; }}
      .pval small {{ font-size: 28px; margin-left: 6px; color: rgba(255,255,255,.75); }}
      .ptrack {{ position: relative; height: 26px; margin: 16px 0 0 126px; border-radius: 13px; background: rgba(255,255,255,.12); }}
      .pseg {{ position: absolute; top: 0; height: 26px; border-radius: 13px; background: linear-gradient(90deg, var(--violet), var(--orange)); transform-origin: 0 50%; }}
      .pseg.open {{ border-radius: 13px 0 0 13px; }}
      .pscale {{ position: relative; height: 30px; margin: 4px 0 0 126px; font-family: "MontserratX", sans-serif; font-weight: 800; font-size: 20px; color: rgba(255,255,255,.6); }}
      .pscale span {{ position: absolute; top: 4px; transform: translateX(-50%); }}
      .pscale span:last-child {{ transform: translateX(-100%); }}

      /* s3 jarak & masa (unused) */
      #s3-panel .thead span:nth-child(1) {{ width: 220px; }} #s3-panel .thead span:nth-child(2) {{ flex: 1; }} #s3-panel .thead span:nth-child(3) {{ width: 200px; text-align: right; }}
      #s3-panel .thead {{ justify-content: flex-start; }}
      .srow {{ display: flex; align-items: center; height: 112px; border-bottom: 2px solid rgba(255,255,255,.08); }}
      .srow:last-child {{ border-bottom: 0; }}
      .spd {{ width: 220px; font-size: 64px; line-height: 1; }}
      .spd small {{ font-size: 28px; margin-left: 6px; color: rgba(255,255,255,.75); }}
      .dist {{ flex: 1; display: flex; align-items: center; gap: 16px; padding-right: 20px; }}
      .dtrack {{ flex: 1; height: 34px; border-radius: 17px; background: rgba(255,255,255,.12); overflow: hidden; }}
      .dfill {{ height: 34px; border-radius: 17px; background: linear-gradient(90deg, var(--violet), var(--orange)); transform-origin: 0 50%; }}
      .dval {{ width: 150px; font-size: 52px; line-height: 1; text-align: right; }}
      .dval small {{ font-size: 26px; margin-left: 4px; color: rgba(255,255,255,.75); }}
      .tm {{ width: 200px; text-align: right; font-size: 56px; line-height: 1; color: var(--cyan); }}
      #s3-note {{ position: absolute; left: 76px; width: 928px; top: 1215px; text-align: center; font-family: "MontserratX", sans-serif;
        font-weight: 800; font-size: 24px; line-height: 1.35; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}

      /* s4 tips */
      #s4-badge {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 290px; font-size: 62px; line-height: 1;
        padding: 14px 40px 16px; background: var(--cyan); color: #000; border: 6px solid #000; border-radius: 18px; box-shadow: 0 8px 0 rgba(0,0,0,.45); }}
      #s4-txt {{ top: 420px; }}
      #s4-gwrap {{ position: absolute; left: 270px; top: 1225px; width: 440px; height: 250px; }}
      #s4-hwrap {{ position: absolute; left: 740px; top: 1245px; width: 130px; height: 130px; }}

      /* s5 kompak depan TV */
      #s5-hl {{ top: 300px; }}
      #s5-sub {{ top: 418px; }}
      #s5-tvwrap {{ position: absolute; left: 846px; top: 520px; width: 150px; height: 132px; }}
      /* s6 remote speed */
      #s6-hl {{ top: 300px; }}
      #s6-sub {{ top: 418px; }}
      #s6-pills {{ position: absolute; left: 0; width: 1080px; top: 1450px; display: flex; justify-content: center; gap: 18px; }}
      #s6-lcd {{ position: absolute; left: 70px; top: 560px; width: 250px; padding: 14px 0 16px; text-align: center; background: rgba(11,11,18,.9);
        border: 5px solid #000; border-radius: 22px; box-shadow: 0 0 0 5px var(--cyan), 0 10px 0 rgba(0,0,0,.45); }}
      #s6-lcd .lab, #s6-lcd .unit {{ font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 22px; letter-spacing: 3px; color: var(--cyan); }}
      #s6-spd {{ font-size: 88px; line-height: 1.05; color: #fff; }}
      /* s7 senyap */
      #s7-hl {{ top: 300px; }}
      #s7-sub {{ top: 418px; }}
      #s7-icowrap {{ position: absolute; left: 110px; top: 640px; width: 150px; height: 150px; }}
      .zz {{ position: absolute; font-size: 54px; color: #fff; -webkit-text-stroke: 8px #000; paint-order: stroke fill; }}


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
      .igwrap {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform: scale(0.68); transform-origin: 540px 450px; }}
      /* ---- text -20% (user request) */
      .stroke {{ -webkit-text-stroke: 10px #000; }}
      .hl {{ font-size: 80px; }}
      .blk-txt {{ font-size: 38px; padding: 11px 27px; }}
      .ttl .blk-txt {{ padding: 10px 24px; }}
      .badge {{ width: 84px; height: 84px; border-radius: 42px; font-size: 51px; line-height: 72px; }}
      .pill {{ font-size: 26px; padding: 10px 21px 10px 14px; gap: 8px; }}
      .ico-check {{ width: 27px; height: 27px; }}
      #s1-num {{ font-size: 50px; top: 133px; }}
      #s1-lbl {{ font-size: 16px; top: 192px; }}
      #s1-sub {{ top: 485px; }}
      #s4-badge {{ font-size: 50px; padding: 11px 32px 13px; }}
      #s4-txt {{ top: 392px; }}
      #s5-sub, #s6-sub, #s7-sub {{ top: 398px; }}
      #s6-lcd {{ width: 200px; padding: 11px 0 13px; }}
      #s6-lcd .lab, #s6-lcd .unit {{ font-size: 18px; letter-spacing: 2px; }}
      #s6-spd {{ font-size: 70px; }}
      .zz {{ font-size: 43px; }}
      #s8-tagtxt {{ padding: 18px 37px 21px 94px; }}
      #s8-tagtxt .a {{ font-size: 56px; }}
      #s8-tagtxt .b {{ font-size: 80px; }}
      .tag-hole {{ left: 35px; width: 24px; height: 24px; margin-top: -12px; }}
      #s8-stampwrap {{ top: 620px; }}
      #s8-stamp {{ font-size: 74px; padding: 14px 32px 18px; border-width: 6px; }}
      #s9-pill {{ font-size: 38px; padding: 14px 27px 14px 19px; gap: 13px; }}
      .bag {{ width: 45px; height: 48px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(videos)}

      <div id="vignette" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1"></div>

      <!-- S1 HOOK -->
      <div id="s1" class="clip scene" data-start="{T['s1']}" data-duration="{DU['s1']}" data-track-index="2">
        <div id="s1-hl" class="center hl stroke"><div id="s1-l1">TARGET <span class="c-cyan">10,000</span></div><div id="s1-l2">LANGKAH SEHARI</div></div>
        <div id="s1-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">TAHUN <span class="c-cyan">2027?</span></div></div>
        <div id="s1-ringwrap">{COUNTER}
          <div id="s1-num">0</div><div id="s1-lbl">LANGKAH</div>
          <div id="s1-st0" class="star" style="left:-18px;top:-14px">{STAR}</div>
          <div id="s1-st1" class="star" style="left:268px;top:6px">{STAR}</div>
          <div id="s1-st2" class="star" style="left:-14px;top:250px">{STAR}</div>
        </div>
      </div>

      <!-- S2 EDUCATION 1: KALORI -->
      <div id="s2" class="clip scene" data-start="{T['s2']}" data-duration="{DU['s2']}" data-track-index="2">
        <div id="s2-ttl" class="ttl">
          <div class="badge" id="s2-badge">1</div>
          <div class="blk" id="s2-blk"><div class="blk-bg"></div><div class="blk-txt">KALORI TERBAKAR<br><span class="c-cyan">10,000 LANGKAH SEHARI</span></div></div>
        </div>
        <div id="s2-flame" class="flame">{FLAME}</div>
        <div class="igwrap" id="s2-ig"><div id="s2-panel">
          <div class="thead"><span>BERAT BADAN</span><span>KALORI (KCAL)*</span></div>
{chr(10).join(rows)}
        </div>
        <div id="s2-note">*Anggaran pada speed {dec(REF_MPH * 1.609344)} km/j (±{int(round(REF_MIN))} minit) · formula ACSM<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div></div>
      </div>

      <!-- S3 EDUCATION 2: JARAK & MASA -->
      <div id="s3" class="clip scene" data-start="{T['s3']}" data-duration="{DU['s3']}" data-track-index="2">
        <div id="s3-ttl" class="ttl">
          <div class="badge" id="s3-badge">2</div>
          <div class="blk" id="s3-blk"><div class="blk-bg"></div><div class="blk-txt">SPEED BERAPA NAK SET?<br><span class="c-cyan">BRISKWALK · JOGGING · RUNNING</span></div></div>
        </div>
        <div class="igwrap" id="s3-ig"><div id="s3-panel">
          <div class="thead"><span>JENIS</span><span>SPEED TREADMILL*</span></div>
{chr(10).join(srows)}
          <div class="pscale">{ticks}</div>
        </div>
        <div id="s3-note">*Anggaran untuk dewasa, treadmill rata (0% incline)<br>Sumber: 2024 Adult Compendium of Physical Activities</div></div>
      </div>

      <!-- S4 TIPS -->
      <div id="s4" class="clip scene" data-start="{T['s4']}" data-duration="{DU['s4']}" data-track-index="2">
        <div id="s4-badge">TIPS</div>
        <div id="s4-txt" class="blk"><div class="blk-bg"></div><div class="blk-txt">PAKAI KASUT<br><span class="c-cyan">WALAUPUN DALAM RUMAH</span></div></div>
        <div id="s4-gwrap">{GAUGE}</div>
        <div id="s4-hwrap">{HOUSE}</div>
      </div>

      <!-- S5 USP: KOMPAK DEPAN TV -->
      <div id="s5" class="clip scene" data-start="{T['s5']}" data-duration="{DU['s5']}" data-track-index="2">
        <div id="s5-hl" class="center hl stroke"><span class="c-cyan">SAIZ KOMPAK</span></div>
        <div id="s5-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">BOLEH WORKOUT DEPAN TV</div></div>
        <div id="s5-tvwrap">{TV}</div>
      </div>

      <!-- S6 USP: REMOTE SPEED -->
      <div id="s6" class="clip scene" data-start="{T['s6']}" data-duration="{DU['s6']}" data-track-index="2">
        <div id="s6-hl" class="center hl stroke">ADA <span class="c-cyan">REMOTE!</span></div>
        <div id="s6-sub" class="blk"><div class="blk-bg orange"></div><div class="blk-txt">LARAS SPEED TANPA TUNDUK</div></div>
        {REMOTE_LCD}
        <div id="s6-pills">
          <div class="pill pill-cyan" id="s6-pill0"><svg class="ico-check" viewBox="0 0 40 40"><path d="M20 6 L36 32 L4 32 Z" fill="#000"/></svg><span>SPEED +</span></div>
          <div class="pill pill-cyan" id="s6-pill1"><svg class="ico-check" viewBox="0 0 40 40"><path d="M4 8 L36 8 L20 34 Z" fill="#000"/></svg><span>SPEED −</span></div>
        </div>
      </div>

      <!-- S7 USP: SENYAP -->
      <div id="s7" class="clip scene" data-start="{T['s7']}" data-duration="{DU['s7']}" data-track-index="2">
        <div id="s7-hl" class="center hl stroke"><span class="c-cyan">TAK BISING!</span></div>
        <div id="s7-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">JIRAN BAWAH TAK DENGAR</div></div>
        <div id="s7-icowrap">{QUIET}
          <div class="zz" id="s7-z0" style="left:150px;top:-10px">Z</div>
          <div class="zz" id="s7-z1" style="left:186px;top:-52px;font-size:35px">Z</div>
          <div class="zz" id="s7-z2" style="left:214px;top:-88px;font-size:27px">Z</div>
        </div>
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
      tl.fromTo("#s1-ringwrap", {{ opacity: 0, scale: 0.3, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, 0.9);
      tl.fromTo("#s1-arc", {{ strokeDashoffset: 703.7 }}, {{ strokeDashoffset: 0, duration: 1.6, ease: "power2.out" }}, 1.05);
      const cnt = {{ v: 0 }};
      const numEl = document.getElementById("s1-num");
      tl.fromTo(cnt, {{ v: 0 }}, {{ v: 10000, duration: 1.6, ease: "power2.out",
        onUpdate: () => {{ numEl.textContent = (Math.round(cnt.v / 10) * 10).toLocaleString("en-US"); }} }}, 1.05);
      tl.fromTo("#s1-num", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.18, duration: 0.1 }}, {{ scale: 1, duration: 0.25, ease: "power2.out" }}], immediateRender: false }}, 2.65);
      tl.fromTo("#s1-feet", {{ y: 0 }}, {{ keyframes: [{{ y: -6, duration: 0.2 }}, {{ y: 0, duration: 0.2 }}, {{ y: -6, duration: 0.2 }}, {{ y: 0, duration: 0.2 }}, {{ y: -6, duration: 0.2 }}, {{ y: 0, duration: 0.2 }}, {{ y: -6, duration: 0.2 }}, {{ y: 0, duration: 0.2 }}] }}, 1.05);
      [0, 1, 2].forEach(i => {{
        tl.fromTo("#s1-st" + i, {{ scale: 0, rotation: 0 }}, {{ keyframes: [{{ scale: 1.2, rotation: 45, duration: 0.3 }}, {{ scale: 0.7, rotation: 90, duration: 0.3 }}, {{ scale: 1.1, rotation: 135, duration: 0.3 }}, {{ scale: 1, rotation: 180, duration: 0.3 }}] }}, 2.65 + i * 0.1);
      }});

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

      // ---- S3 jarak & masa
      const s3 = S.s3;
      tl.fromTo("#s3-badge", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, s3 + 0.15);
      tl.fromTo("#s3-blk", {{ opacity: 0, x: -400 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s3 + 0.25);
      tl.fromTo("#s3-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s3 + 0.35);
      for (let i = 0; i < {len(PACES)}; i++) {{
        const t0 = s3 + {SROW0} + i * {SROWSTEP};
        tl.fromTo("#s3-row" + i, {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, t0);
        tl.fromTo("#s3-ic" + i, {{ scale: 0, rotation: -40 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, t0 + 0.05);
        tl.fromTo("#s3-seg" + i, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, t0 + 0.15);
        tl.fromTo("#s3-val" + i, {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: POP }}, t0 + 0.38);
        tl.fromTo("#s3-ic" + i, {{ y: 0 }}, {{ keyframes: [{{ y: -8, duration: 0.18 - i * 0.04 }}, {{ y: 0, duration: 0.18 - i * 0.04 }}, {{ y: -8, duration: 0.18 - i * 0.04 }}, {{ y: 0, duration: 0.18 - i * 0.04 }}, {{ y: -8, duration: 0.18 - i * 0.04 }}, {{ y: 0, duration: 0.18 - i * 0.04 }}], immediateRender: false }}, s3 + 3.6);
      }}
      tl.fromTo(".pscale", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, s3 + 0.9);
      tl.fromTo("#s3-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s3 + 1.0);

      // ---- S4 tips
      const s4 = S.s4;
      tl.fromTo("#s4-badge", {{ scale: 0, rotation: 12 }}, {{ scale: 1, rotation: -3, duration: 0.4, ease: POP }}, s4 + 0.2);
      tl.fromTo("#s4-txt", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, s4 + 0.55);
      tl.fromTo("#s4-gwrap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, s4 + 0.9);
      tl.fromTo("#s4-sneaker", {{ y: -90, rotation: -8 }}, {{ y: 0, rotation: 0, duration: 0.32, ease: "power3.in", svgOrigin: "220 180" }}, s4 + 0.9);
      tl.fromTo("#s4-waves", {{ opacity: 0, scale: 0.6 }}, {{ keyframes: [{{ opacity: 1, scale: 1.05, duration: 0.25 }}, {{ opacity: 0.25, scale: 1.2, duration: 0.6 }}, {{ opacity: 1, scale: 1.0, duration: 0.25 }}, {{ opacity: 0.25, scale: 1.2, duration: 0.6 }}, {{ opacity: 1, scale: 1.0, duration: 0.25 }}], svgOrigin: "220 230" }}, s4 + 1.22);
      tl.fromTo("#s4-hwrap", {{ opacity: 0, scale: 0, rotation: -30 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, s4 + 1.62);

      // ---- S5 kompak depan TV
      const s5 = S.s5;
      tl.fromTo("#s5-hl", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power3.out" }}, s5 + 0.28);
      tl.fromTo("#s5-sub", {{ opacity: 0, x: -500 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s5 + 0.7);
      tl.fromTo("#s5-tvwrap", {{ opacity: 0, scale: 0, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, s5 + 1.0);
      tl.fromTo("#s5-mini", {{ x: 0 }}, {{ keyframes: [{{ x: -6, duration: 0.25 }}, {{ x: 6, duration: 0.5 }}, {{ x: 0, duration: 0.25 }}, {{ x: -6, duration: 0.25 }}, {{ x: 6, duration: 0.5 }}, {{ x: 0, duration: 0.25 }}], immediateRender: false }}, s5 + 1.4);

      // ---- S6 remote speed
      const s6 = S.s6;
      tl.fromTo("#s6-hl", {{ scale: 1.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "power3.out" }}, s6 + 0.25);
      tl.fromTo("#s6-sub", {{ opacity: 0, x: 500 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s6 + 0.7);
      tl.fromTo("#s6-lcd", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: POP }}, s6 + 0.95);
      const sp = {{ v: 3.0 }};
      const spEl = document.getElementById("s6-spd");
      tl.fromTo(sp, {{ v: 3.0 }}, {{ v: 6.0, duration: 1.68, ease: "steps(6)",
        onUpdate: () => {{ spEl.textContent = sp.v.toFixed(1).replace(".", ","); }} }}, s6 + 1.2);
      tl.fromTo("#s6-spd", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.15, duration: 0.1 }}, {{ scale: 1, duration: 0.25, ease: "power2.out" }}], immediateRender: false }}, s6 + 2.9);
      tl.fromTo("#s6-pill0", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, s6 + 1.2);
      tl.fromTo("#s6-pill1", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, s6 + 1.5);

      // ---- S7 senyap
      const s7 = S.s7;
      tl.fromTo("#s7-hl", {{ scale: 1.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "power3.out" }}, s7 + 0.3);
      tl.fromTo("#s7-sub", {{ opacity: 0, x: -500 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s7 + 0.7);
      tl.fromTo("#s7-icowrap", {{ opacity: 0, scale: 0, rotation: -30 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, s7 + 1.0);
      tl.fromTo("#s7-waves", {{ opacity: 1 }}, {{ opacity: 0.15, duration: 0.6, ease: "power1.in" }}, s7 + 1.4);
      tl.fromTo("#s7-slash", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: POP, svgOrigin: "80 80" }}, s7 + 1.1);
      [0, 1, 2].forEach(i => {{
        tl.fromTo("#s7-z" + i, {{ opacity: 0, y: 20 }}, {{ keyframes: [{{ opacity: 1, y: 0, duration: 0.35 }}, {{ y: -14, duration: 0.6, ease: "sine.inOut" }}, {{ y: 0, duration: 0.6, ease: "sine.inOut" }}, {{ y: -14, duration: 0.6, ease: "sine.inOut" }}] }}, s7 + 1.4 + i * 0.2);
      }});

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
for _a, _b in {"#7B2FFF": "#0057FF", "#FF6B00": "#FF5A00", "#00D1FF": "#7DF9FF", "#FF2D55": "#FF1F3D", "#1F3BFF": "#0057FF", "#00C46A": "#FF5A00", "#FF5A36": "#FF1F3D", "#7CFFC4": "#7DF9FF"}.items():
    html = html.replace(_a, _b)
open(OUT, "w").write(html)
print("kcal", KCAL, "paces", PACES, "total", TOTAL, "sfx", len(SFX))
