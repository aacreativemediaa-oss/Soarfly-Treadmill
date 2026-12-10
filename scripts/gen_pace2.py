#!/usr/bin/env python3
"""Format C (video siap, overlay sahaja): hook + pace infographic + pills over the finished video.

Rules (Format Edit Video, bahagian 9): source video & audio untouched (no zoom/vignette/flash/progress),
headline 75px (2 lines: neon green + white, 6px black stroke), sub-headline 40px on slanted pink block,
chip 30px, pills 30px Montserrat Black at y=480 stacking 552/624, no pills while the infographic shows,
no SFX / extra motion graphics (not requested). Nothing larger than 75px.
"""
import sys

OUT = sys.argv[1]
DUR = 54.28
FIRST_CUT = 4.61
SUB_AT = 0.98      # VO "konsisten"
PMAX_AT = 37.28    # VO "14km"
MARKER_AT = 36.6

# palette (format)
PINK, GREEN, YELLOW, RED, ORANGE = "#ff2e7e", "#c6ff00", "#ffd400", "#ff3b30", "#ff8a00"
PILL_ALPHA = 0.60  # pill background opacity (user request); text, icon and border stay solid
def rgba(h, a=PILL_ALPHA):
    h = h.lstrip('#'); return f"rgba({int(h[0:2],16)},{int(h[2:4],16)},{int(h[4:6],16)},{a})"

# ---------------------------------------------------------------- pills: (start, end, slot, colour, text, icon)
# start = the word the VO says it on; end = the next sentence's first word
PILLS = [
    (5.32, 9.96, 0, "yellow", "10 MINIT JE BRISKWALK", None),
    (7.42, 9.96, 1, "pink", "BAKAR HAMPIR 100 KALORI", None),
    (10.86, 14.86, 0, "red", "BRISKWALK KAT LUAR", "cross"),
    (12.06, 14.86, 1, "red", "CUACA TAK MENENTU", "cross"),
    (13.84, 14.86, 2, "red", "SUSAH NAK KONSISTEN", "cross"),
    (15.50, 17.06, 0, "white", "RAMAI DAH PAKAI TREADMILL NI", None),
    (18.46, 22.52, 0, "green", "SAIZ KECIL", "check"),
    (19.18, 22.52, 1, "green", "TAK BESAR MACAM GYM", "check"),
    (21.20, 22.52, 2, "green", "LIPAT & SIMPAN BAWAH KATIL", "check"),
    (23.28, 25.40, 0, "green", "RINGAN, BOLEH ANGKAT SORANG", "check"),
    (26.28, 31.46, 0, "green", "BRISKWALK SAMBIL TENGOK TV", "check"),
    (28.10, 31.46, 1, "green", "LAGI SYOK, LAGI ENJOY", "check"),
    (30.48, 31.46, 2, "green", "SENANG PANTAU ANAK", "check"),
    (33.66, 35.90, 0, "green", "SIAP DENGAN REMOTE", "check"),
    (34.96, 35.90, 1, "green", "SENANG CONTROL SPEED", "check"),
    (43.56, 47.74, 0, "green", "TAMPUNG BEBAN SAMPAI 200KG", "check"),
    (46.96, 47.74, 1, "green", "KUAT & TAHAN LASAK", "check"),
    (47.74, 52.38, 0, "yellow", "HARGA TENGAH MURAH", None),
    (49.44, 52.38, 1, "red", "RUGI TAK GRAB!", None),
    (50.90, 52.38, 2, "yellow", "SEBELUM HARGA NAIK", None),
    (52.72, DUR, 0, "yellow", "CHECKOUT SEKARANG", None),
    (53.46, DUR, 1, "yellow", "BEG KUNING BAWAH NI", "down"),
]
SLOT_Y = [480, 552, 624]
# scenes where the presenter's face sits just above y=480: stack moved down to chest level so the face stays clear
SLOT_Y_LOW = [640, 712, 784]
LOW_RANGES = [(23.0, 31.5), (43.5, 47.7)]
def slot_y(st, slot):
    return (SLOT_Y_LOW if any(a <= st < b for a, b in LOW_RANGES) else SLOT_Y)[slot]

# ---------------------------------------------------------------- pace infographic (VO 35.90-41.44, held until the next pill)
INFO_START, INFO_END = 35.90, 43.50
# speed bands (rule-of-thumb ranges: Runner's World, Marathon Handbook, Nike) -> pace = 60 / km/h
BANDS = [  # label, lo, hi, colour, word time
    ("BRISKWALK", 5.0, 7.0, GREEN, 39.12),
    ("JOGGING", 7.0, 9.5, YELLOW, 40.04),
    ("RUNNING", 9.5, 14.0, PINK, 40.82),
]
VMAX = 14.0
def pace(v):
    m = 60.0 / v
    mm = int(m); ss = int(round((m - mm) * 60))
    if ss == 60: mm, ss = mm + 1, 0
    return f"{mm}:{ss:02d}"

BAR_W = 780  # px for 0..14 km/j

ICONS = {
    "check": '<svg class="pi" viewBox="0 0 40 40"><path d="M7 21 L16 30 L33 10" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "cross": '<svg class="pi" viewBox="0 0 40 40"><path d="M10 10 L30 30 M30 10 L10 30" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round"/></svg>',
    "down": '<svg class="pi" viewBox="0 0 40 40"><path d="M20 6 L20 32 M9 22 L20 33 L31 22" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

pill_html = []
for i, (st, en, slot, col, txt, ico) in enumerate(PILLS):
    icon = ICONS[ico] if ico else ""
    pill_html.append(
        f'      <div id="pill{i}" class="clip pillrow" data-start="{st}" data-duration="{round(en - st, 3)}" data-track-index="{3 + slot}" style="top:{slot_y(st, slot)}px">'
        f'<div class="pill p-{col}" id="pill{i}-in">{icon}<span>{txt}</span></div></div>')

band_rows = []
band_segs = []
for i, (lab, lo, hi, col, _) in enumerate(BANDS):
    x = lo / VMAX * BAR_W; w = (hi - lo) / VMAX * BAR_W
    band_segs.append(f'<div class="seg" id="seg{i}" style="left:{x:.1f}px;width:{w:.1f}px;background:{col}"></div>')
    hi_txt = f"{hi:g}".replace(".", ",")
    lo_txt = f"{lo:g}".replace(".", ",")
    band_rows.append(f'''          <div class="brow" id="brow{i}">
            <div class="dot" style="background:{col}"></div>
            <div class="blab">{lab}</div>
            <div class="bspd">{lo_txt}–{hi_txt}<small> KM/J</small></div>
            <div class="bpace">{pace(lo)}–{pace(hi)}</div>
          </div>''')
ticks = "".join(f'<div class="tick" style="left:{v / VMAX * BAR_W:.1f}px"><span>{v}</span></div>' for v in (0, 5, 7, 9.5, 14))
ticks = ticks.replace(">9.5<", ">9,5<")

html = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf") format("truetype"); font-weight: 400; }}
      @font-face {{ font-family: "MontserratX"; src: url("assets/fonts/Montserrat.ttf") format("truetype"); font-weight: 100 900; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Anton", sans-serif; color: #fff; }}
      #src {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }}
      .layer {{ position: absolute; inset: 0; z-index: 10; }}

      /* hook */
      #chip {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 452px; font-family: "MontserratX", sans-serif;
        font-weight: 900; font-size: 30px; line-height: 1; padding: 12px 24px; color: #000; background: #fff; border: 4px solid #000;
        border-radius: 999px; box-shadow: 0 5px 0 rgba(0,0,0,.45); }}
      #hl {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 516px; text-align: center; font-size: 75px;
        line-height: 1.06; -webkit-text-stroke: 12px #000; paint-order: stroke fill; text-shadow: 0 6px 0 rgba(0,0,0,.35); }}
      #hl .l1 {{ color: {GREEN}; }}
      #sub {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; top: 696px; }}
      #sub-bg {{ position: absolute; inset: 0; background: {PINK}; border: 4px solid #000; border-radius: 8px; transform: skewX(-10deg) rotate(-2deg);
        box-shadow: 0 7px 0 rgba(0,0,0,.45); }}
      #sub-tx {{ position: relative; font-size: 40px; line-height: 1.1; padding: 10px 30px; color: #fff; transform: rotate(-2deg); }}

      /* pills */
      .pillrow {{ position: absolute; left: 0; width: 1080px; height: 60px; display: flex; justify-content: center; z-index: 12; }}
      .pill {{ display: inline-flex; align-items: center; gap: 10px; height: 60px; padding: 0 26px; border-radius: 999px; border: 4px solid #000;
        font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 30px; line-height: 1; white-space: nowrap; box-shadow: 0 5px 0 rgba(0,0,0,.45); }}
      .pi {{ width: 30px; height: 30px; flex: none; }}
      .p-white {{ background: {rgba('#ffffff')}; color: #000; }}
      .p-green {{ background: {rgba(GREEN)}; color: #000; }}
      .p-yellow {{ background: {rgba(YELLOW)}; color: #000; }}
      .p-red {{ background: {rgba(RED)}; color: #fff; }}
      .p-pink {{ background: {rgba(PINK)}; color: #fff; }}

      /* pace infographic */
      #info {{ z-index: 11; }}
      #panel {{ position: absolute; left: 90px; top: 290px; width: 900px; padding: 26px 40px 26px; background: rgba(10,10,14,.88);
        border: 4px solid #000; border-radius: 28px; box-shadow: 0 0 0 4px {GREEN}, 0 12px 0 rgba(0,0,0,.45); }}
      #ptop {{ display: flex; align-items: center; justify-content: space-between; }}
      #ptitle {{ font-size: 56px; line-height: 1; letter-spacing: .5px; }}
      #ptitle span {{ color: {GREEN}; }}
      #pmax {{ font-size: 40px; line-height: 1; padding: 10px 20px 12px; background: {PINK}; border: 4px solid #000; border-radius: 14px; transform-origin: 50% 50%; }}
      #bar {{ position: relative; margin: 30px 0 46px; width: {BAR_W}px; height: 34px; border-radius: 17px; background: rgba(255,255,255,.14); }}
      .seg {{ position: absolute; top: 0; height: 34px; transform-origin: 0 50%; }}
      #seg0 {{ border-radius: 0; }} #seg2 {{ border-radius: 0 17px 17px 0; }}
      .tick {{ position: absolute; top: 40px; width: 0; }}
      .tick span {{ position: absolute; left: -30px; width: 60px; text-align: center; font-family: "MontserratX", sans-serif; font-weight: 800; font-size: 22px; color: rgba(255,255,255,.8); }}
      #marker {{ position: absolute; top: -14px; left: 0; width: 0; height: 62px; }}
      #marker i {{ position: absolute; left: -7px; top: 0; width: 14px; height: 62px; border-radius: 7px; background: #fff; border: 3px solid #000; }}
      .bhead {{ display: flex; font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 22px; letter-spacing: 2px; color: rgba(255,255,255,.7);
        padding-bottom: 8px; border-bottom: 2px solid rgba(255,255,255,.15); }}
      .brow {{ display: flex; align-items: center; height: 74px; border-bottom: 2px solid rgba(255,255,255,.08); }}
      .brow:last-child {{ border-bottom: 0; }}
      .dot {{ width: 22px; height: 22px; border-radius: 11px; border: 3px solid #000; margin-right: 16px; flex: none; }}
      .blab {{ width: 270px; font-size: 42px; line-height: 1; }}
      .bspd {{ width: 250px; font-size: 40px; line-height: 1; color: #fff; }}
      .bspd small {{ font-size: 22px; font-family: "MontserratX", sans-serif; font-weight: 800; color: rgba(255,255,255,.75); }}
      .bpace {{ flex: 1; text-align: right; font-size: 40px; line-height: 1; color: {YELLOW}; }}
      .h1 {{ width: 308px; }} .h2 {{ width: 250px; }} .h3 {{ flex: 1; text-align: right; }}
      #pnote {{ margin-top: 12px; font-family: "MontserratX", sans-serif; font-weight: 700; font-size: 21px; line-height: 1.3; color: rgba(255,255,255,.85); text-align: center; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="src" class="clip" src="assets/source.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>

      <div id="hook" class="clip layer" data-start="0" data-duration="{FIRST_CUT}" data-track-index="1">
        <div id="chip">TARGET RAYA 2027</div>
        <div id="hl"><div class="l1">30 MINIT SEHARI BRISKWALK</div><div class="l2">RAYA 2027 PAKAI SAIZ S</div></div>
        <div id="sub"><div id="sub-bg"></div><div id="sub-tx">ASALKAN KONSISTEN!</div></div>
      </div>

      <div id="info" class="clip layer" data-start="{INFO_START}" data-duration="{round(INFO_END - INFO_START, 3)}" data-track-index="2">
        <div id="panel">
          <div id="ptop"><div id="ptitle">SPEED <span>&amp;</span> PACE</div><div id="pmax">MAX 14 KM/J</div></div>
          <div id="bar">{"".join(band_segs)}{ticks}<div id="marker"><i></i></div></div>
          <div class="bhead"><div class="h1">JENIS</div><div class="h2">SPEED</div><div class="h3">PACE (MIN/KM)</div></div>
{chr(10).join(band_rows)}
          <div id="pnote">*Anggaran, julat berbeza ikut individu · Sumber: Runner's World, Marathon Handbook, Nike</div>
        </div>
      </div>

{chr(10).join(pill_html)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      const POP = "back.out(2)";
      // hook: on screen from frame 0, sub-headline lands when VO says "konsisten"
      tl.fromTo("#chip", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.08, duration: 0.08 }}, {{ scale: 1, duration: 0.2 }}] }}, 0.05);
      tl.fromTo("#sub", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, {SUB_AT});

      // pills pop in
      {";".join(f'tl.fromTo("#pill{i}-in", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: POP }}, {st})' for i, (st, *_r) in enumerate(PILLS))};

      // infographic
      const I0 = {INFO_START};
      tl.fromTo("#panel", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, I0 + 0.05);
      tl.fromTo("#pmax", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, {PMAX_AT});
      tl.fromTo("#marker", {{ x: 0 }}, {{ x: {BAR_W}, duration: 1.2, ease: "power2.inOut" }}, {MARKER_AT});
      {";".join(f'tl.fromTo("#seg{i}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, {t})' for i, (_, _, _, _, t) in enumerate(BANDS))};
      {";".join(f'tl.fromTo("#brow{i}", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {t})' for i, (_, _, _, _, t) in enumerate(BANDS))};

      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open(OUT, "w").write(html)
print("pace", [(b[0], pace(b[1]), pace(b[2])) for b in BANDS], "max", pace(VMAX))
