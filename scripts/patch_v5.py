"""Build gen_index_v5.py ("Briskwalk vs Jogging vs Running") from gen_index_v4.py."""
import re
s = open('scripts/gen_index_v4.py').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:100]
    s = s.replace(a, b)


def block(start, end, new):
    """Replace text from `start` (inclusive) up to `end` (exclusive)."""
    global s
    i = s.index(start); j = s.index(end, i)
    s = s[:i] + new + s[j:]


rep('"Target 10,000 langkah sehari tahun 2027?" version', '"Briskwalk vs Jogging vs Running" version')

# ------------------------------------------------------------------ timing
rep('''    ("s1", "y1_hook", 4.0),
    ("s2", "y2_kalori", 10.0),
    ("s3", "y3_laju", 6.5),
    ("s4", "y4_tips", 5.0),
    ("s5", "y5_tv", 4.0),
    ("s6", "y6_remote", 3.5),
    ("s7", "y7_senyap", 4.0),
    ("s8", "y8_harga", 3.5),
    ("s9", "y9_cta", 4.0),''', '''    ("s1", "z1_hook", 4.0),
    ("s2", "z2_beza", 10.0),
    ("s3", "z3_kasut", 6.0),
    ("s4", "z4_tips", 5.0),
    ("s5", "z5_tv", 4.0),
    ("s6", "z6_remote", 3.5),
    ("s7", "z7_senyap", 4.0),
    ("s8", "z8_harga", 3.5),
    ("s9", "z9_cta", 4.0),''')

# ------------------------------------------------------------------ data
rep('''PMIN, PMAX = 4.0, 10.0  # scale of the range bars (km/j)''', '''PMIN, PMAX = 4.0, 10.0  # scale of the range bars (km/j)


def pace(kmh):
    sec = round(3600 / kmh); return f"{sec // 60}:{sec % 60:02d}"


# Edu 1 table: speed (Compendium 2024), pace = 60 / speed, intensity (CDC: brisk walking = moderate,
# jogging/running = vigorous; relative order by Compendium METs 4.8 / 6.5 / 8.5+),
# flight phase (Novacheck 1998, Gait & Posture: walking always has a foot on the ground; running has a float phase
# that lengthens as speed rises).
ACTS = [  # key, name, colour var, speed, pace, intensity level 1-3, intensity word, kaki
    ("walk", "BRISKWALK", "cyan", "5,6–6,3", f"{pace(6.3)}–{pace(5.6)}", 1, "SEDERHANA", "Sentiasa 1 kaki<br>di lantai"),
    ("jog", "JOGGING", "orange", "6,4–7,9", f"{pace(7.9)}–{pace(6.4)}", 2, "TINGGI", "Ada fasa<br>melayang"),
    ("run", "RUNNING", "red", "8,0+", f"≤{pace(8.0)}", 3, "PALING TINGGI", "Fasa melayang<br>lebih lama"),
]
BROW0, BROWSTEP = 1.2, 0.95   # table rows

# Edu 2: AAOS OrthoInfo "Athletic Shoes" (orthoinfo.aaos.org/en/staying-healthy/athletic-shoes):
# walking shoe = stable arch, good shock absorption, smooth tread; running shoe = extra heel cushion
# (10-12 mm heel-toe drop), categories cushioned/neutral, stability, motion control; ~500 miles = 45% shock absorption lost
SHOES = [  # key, activity, shoe type, bullet 1, bullet 2, colour var
    ("walk", "BRISKWALK", "KASUT WALKING", "Sokongan arch stabil", "Tapak rata, kusyen hentakan bagus", "cyan"),
    ("jog", "JOGGING", "KASUT RUNNING (KUSYEN)", "Kusyen tumit lebih tebal", "Beza tinggi tumit–jari 10–12 mm", "orange"),
    ("run", "RUNNING", "KASUT RUNNING IKUT GAYA KAKI", "Neutral / stability / motion control", "Tukar kasut setiap ±800 km", "red"),
]
CROW0, CROWSTEP = 0.9, 0.8   # shoe cards''')

# ------------------------------------------------------------------ sfx (s1-s3)
block('sfx("impact", 0.02, 0.85)', 'sfx("pop_b", T["s4"] + 0.3, 0.7)', '''sfx("impact", 0.02, 0.85)
sfx("whoosh_a", 0.5, 0.7)
for _k in range(3):
    sfx("pop_a" if _k % 2 == 0 else "pop_b", 1.0 + _k * 0.32, 0.7)
sfx("ding", 2.1, 0.45)
whooshes = ["whoosh_b", "whoosh_c", "whoosh_a"]
for i, (sid, _, st, _) in enumerate(SCENES[1:]):
    sfx(whooshes[i % 3], st - 0.12, 0.6)
sfx("swoosh", T["s2"] + 0.3, 0.6)
sfx("pop_a", T["s2"] + 0.62, 0.6)
for i in range(4):
    sfx("tick", T["s2"] + BROW0 + i * BROWSTEP + 0.02, 0.7)
sfx("swoosh", T["s3"] + 0.3, 0.6)
for i in range(len(SHOES)):
    sfx("tick", T["s3"] + CROW0 + i * CROWSTEP + 0.02, 0.7)
    sfx("pop_b", T["s3"] + CROW0 + i * CROWSTEP + 0.3, 0.5)
''')

# ------------------------------------------------------------------ svg pieces
rep('''def runner(kind):''', '''def runner(kind, fill="#FF6B00"):''')
rep('''    return (f\'<svg class="pico" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#FF6B00" stroke="#000" stroke-width="5"/>\'''',
    '''    return (f\'<svg class="pico" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="{fill}" stroke="#000" stroke-width="5"/>\'''')
rep('''TV = \'\'\'''', '''COL = {"cyan": "#00D1FF", "orange": "#FF6B00", "red": "#FF2D55"}


def shoe(kind, col):
    """Sneaker silhouette; walking = flat smooth sole, jogging = thick heel, running = sleek + spikes of speed lines."""
    c = COL[col]
    if kind == "walk":
        sole = \'<path d="M20 112 L236 112 Q240 128 226 132 L32 132 Q16 130 20 112 Z" fill="#fff" stroke="#000" stroke-width="6"/>\'
        upper = \'<path d="M26 96 L40 40 Q56 30 76 40 L110 62 Q140 72 170 74 L214 80 Q236 86 236 106 L236 114 L26 114 Z"\'
    elif kind == "jog":
        sole = \'<path d="M14 100 L236 112 Q242 130 226 134 L30 138 Q8 134 14 100 Z" fill="#fff" stroke="#000" stroke-width="6"/>\'
        upper = \'<path d="M22 86 L36 32 Q52 22 72 32 L108 56 Q140 68 172 72 L214 80 Q236 86 236 106 L236 114 L22 104 Z"\'
    else:
        sole = \'<path d="M24 108 L240 104 Q246 120 230 126 L40 132 Q20 130 24 108 Z" fill="#fff" stroke="#000" stroke-width="6"/>\'
        upper = \'<path d="M30 96 L52 36 Q70 26 90 36 L124 58 Q156 68 186 70 L222 74 Q244 80 240 102 L240 106 L30 110 Z"\'
    lines = \'\'.join(f\'<path d="M{-6 - k * 4} {58 + k * 18} L{-40 - k * 10} {58 + k * 18}" stroke="#fff" stroke-width="7" stroke-linecap="round"/>\' for k in range(3)) if kind == "run" else ""
    return (f\'<svg class="shoe" viewBox="-50 0 300 145">{lines}{upper} fill="{c}" stroke="#000" stroke-width="6" stroke-linejoin="round"/>{sole}\'
            f\'<path d="M90 50 L78 66 M108 58 L96 74 M126 64 L114 80" stroke="#000" stroke-width="6" stroke-linecap="round"/></svg>\')


TV = \'\'\'''')

# ------------------------------------------------------------------ rows html (replace kalori / pace rows)
block('rows = []\nfor i, (w, k) in enumerate(zip(WEIGHTS, KCAL)):', 'audios = []', '''cols = "".join(f\'<div class="bh bh-{c}" id="s2-h{i}"><div class="bhi">{runner(k, COL[c])}</div><div class="bhn">{n}</div></div>\' for i, (k, n, c, *_r) in enumerate(ACTS))
def meter(lv, c):
    return \'<div class="mtr">\' + "".join(f\'<i class="{"on " + c if j < lv else ""}"></i>\' for j in range(3)) + \'</div>\'
brows = [
    ("SPEED", [f\'<div class="bv">{a[3]}<small>KM/J</small></div>\' for a in ACTS]),
    ("PACE", [f\'<div class="bv">{a[4]}<small>MIN/KM</small></div>\' for a in ACTS]),
    ("INTENSITI", [f\'{meter(a[5], a[2])}<div class="bw">{a[6]}</div>\' for a in ACTS]),
    ("KAKI", [f\'<div class="bk">{a[7]}</div>\' for a in ACTS]),
]
btable = "\\n".join(f\'          <div class="br" id="s2-row{i}"><div class="bl">{lab}</div>\' + "".join(f\'<div class="bc">{c}</div>\' for c in cells) + \'</div>\' for i, (lab, cells) in enumerate(brows))
cards = "\\n".join(f\'\'\'          <div class="sc" id="s3-card{i}">
            <div class="scw" id="s3-shoe{i}">{shoe(k, c)}</div>
            <div class="sct"><div class="chip chip-{c}">{act}</div><div class="scn">{typ}</div>
              <div class="scb">✓ {b1}<br>✓ {b2}</div></div>
          </div>\'\'\' for i, (k, act, typ, b1, b2, c) in enumerate(SHOES))

''')

# ------------------------------------------------------------------ css s1-s3
block('      /* s1 hook */', '      /* s4 tips */', '''      /* s1 hook */
      #s1-hl {{ top: 290px; }}
      #s1-hl .vs {{ font-size: 56px; color: var(--yellow); margin-right: 14px; vertical-align: 6px; }}
      #s1-sub {{ top: 560px; }}
      #s1-icons {{ position: absolute; left: 0; width: 1080px; top: 1480px; display: flex; justify-content: center; gap: 56px; }}
      .hico {{ display: flex; flex-direction: column; align-items: center; gap: 8px; }}
      .hico .pico {{ width: 124px; height: 124px; }}
      .hico span {{ font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 24px; letter-spacing: 1.5px; color: #fff;
        background: rgba(11,11,18,.86); border: 4px solid #000; border-radius: 999px; padding: 6px 16px; }}

      /* s2 perbezaan (table) + s3 kasut: titles */
      .ttl {{ position: absolute; left: 76px; top: 300px; display: flex; align-items: center; gap: 22px; }}
      .ttl .badge {{ position: relative; flex: none; }}
      .ttl .blk {{ position: relative; margin: 0; }}
      .ttl .blk-txt {{ text-align: left; padding: 12px 30px; }}
      .thead {{ display: flex; justify-content: space-between; font-family: "MontserratX", "Montserrat", sans-serif; font-weight: 900; font-size: 25px;
        letter-spacing: 2px; color: var(--cyan); padding: 4px 6px 10px; border-bottom: 3px solid rgba(255,255,255,.18); }}
      .pico {{ width: 100%; height: 100%; }}

      #s2-panel {{ position: absolute; left: 40px; top: 470px; width: 1000px; padding: 16px 26px 18px; background: rgba(11,11,18,.88);
        border: 5px solid #000; border-radius: 30px; box-shadow: 0 0 0 5px var(--violet), 0 14px 0 rgba(0,0,0,.45); }}
      .bhr {{ display: flex; padding-left: 176px; padding-bottom: 12px; border-bottom: 3px solid rgba(255,255,255,.18); }}
      .bh {{ flex: 1; display: flex; flex-direction: column; align-items: center; gap: 8px; }}
      .bhi {{ width: 92px; height: 92px; }}
      .bhn {{ font-size: 44px; line-height: 1; }}
      .bh-cyan .bhn {{ color: var(--cyan); }} .bh-orange .bhn {{ color: var(--orange); }} .bh-red .bhn {{ color: var(--red); }}
      .br {{ display: flex; align-items: center; min-height: 124px; border-bottom: 2px solid rgba(255,255,255,.1); }}
      .br:last-child {{ border-bottom: 0; }}
      .bl {{ width: 176px; flex: none; font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 26px; letter-spacing: 2px; color: var(--cyan); }}
      .bc {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 8px; }}
      .bv {{ font-size: 50px; line-height: 1; white-space: nowrap; }}
      .bv small {{ display: block; font-family: "MontserratX", sans-serif; font-weight: 800; font-size: 20px; letter-spacing: 1.5px; margin-top: 6px; color: rgba(255,255,255,.7); }}
      .mtr {{ display: flex; gap: 8px; }}
      .mtr i {{ display: block; width: 46px; height: 22px; border-radius: 6px; background: rgba(255,255,255,.14); border: 3px solid #000; }}
      .mtr i.on.cyan {{ background: var(--cyan); }} .mtr i.on.orange {{ background: var(--orange); }} .mtr i.on.red {{ background: var(--red); }}
      .bw {{ font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 22px; letter-spacing: 1px; }}
      .bk {{ font-family: "MontserratX", sans-serif; font-weight: 800; font-size: 25px; line-height: 1.25; }}
      #s2-note, #s3-note {{ position: absolute; left: 40px; width: 1000px; text-align: center; font-family: "MontserratX", sans-serif;
        font-weight: 800; font-size: 24px; line-height: 1.35; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}
      #s2-note {{ top: 1260px; }}

      #s3-panel {{ position: absolute; left: 40px; top: 470px; width: 1000px; padding: 10px 30px 14px; background: rgba(11,11,18,.88);
        border: 5px solid #000; border-radius: 30px; box-shadow: 0 0 0 5px var(--orange), 0 14px 0 rgba(0,0,0,.45); }}
      .sc {{ display: flex; align-items: center; gap: 26px; padding: 20px 0; border-bottom: 2px solid rgba(255,255,255,.1); }}
      .sc:last-child {{ border-bottom: 0; }}
      .scw {{ width: 270px; height: 130px; flex: none; }}
      .shoe {{ width: 270px; height: 130px; overflow: visible; }}
      .sct {{ flex: 1; }}
      .chip {{ display: inline-block; font-family: "MontserratX", sans-serif; font-weight: 900; font-size: 22px; letter-spacing: 2px; color: #000;
        padding: 5px 14px; border-radius: 999px; border: 3px solid #000; }}
      .chip-cyan {{ background: var(--cyan); }} .chip-orange {{ background: var(--orange); }} .chip-red {{ background: var(--red); color: #fff; }}
      .scn {{ font-size: 48px; line-height: 1.05; margin-top: 8px; }}
      .scb {{ font-family: "MontserratX", sans-serif; font-weight: 800; font-size: 25px; line-height: 1.35; margin-top: 8px; color: rgba(255,255,255,.88); }}
      #s3-note {{ top: 1250px; }}

''')
rep('#s1-sub {{ top: 485px; }}', '#s1-sub {{ top: 560px; }}')
rep('transform: scale(0.68); transform-origin: 540px 450px; }}', 'transform: scale(0.8); transform-origin: 540px 450px; }}')

# ------------------------------------------------------------------ html s1-s3
block('      <!-- S1 HOOK -->', '      <!-- S4 TIPS -->', '''      <!-- S1 HOOK -->
      <div id="s1" class="clip scene" data-start="{T['s1']}" data-duration="{DU['s1']}" data-track-index="2">
        <div id="s1-hl" class="center hl stroke"><div id="s1-l1" class="c-cyan">BRISKWALK</div><div id="s1-l2"><span class="vs">VS</span><span class="c-orange">JOGGING</span></div><div id="s1-l3"><span class="vs">VS</span>RUNNING</div></div>
        <div id="s1-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">MANA SESUAI UNTUK ANDA?</div></div>
        <div id="s1-icons">
          <div class="hico" id="s1-i0">{runner("walk", COL["cyan"])}<span>JALAN</span></div>
          <div class="hico" id="s1-i1">{runner("jog", COL["orange"])}<span>JOG</span></div>
          <div class="hico" id="s1-i2">{runner("run", COL["red"])}<span>LARI</span></div>
        </div>
      </div>

      <!-- S2 EDUCATION 1: PERBEZAAN -->
      <div id="s2" class="clip scene" data-start="{T['s2']}" data-duration="{DU['s2']}" data-track-index="2">
        <div id="s2-ttl" class="ttl">
          <div class="badge" id="s2-badge">1</div>
          <div class="blk" id="s2-blk"><div class="blk-bg"></div><div class="blk-txt">APA BEZANYA?<br><span class="c-cyan">SPEED · PACE · INTENSITI</span></div></div>
        </div>
        <div class="igwrap" id="s2-ig"><div id="s2-panel">
          <div class="bhr">{cols}</div>
{btable}
        </div>
        <div id="s2-note">*Anggaran untuk dewasa, treadmill rata<br>Sumber: 2024 Adult Compendium · CDC · Novacheck (1998)</div></div>
      </div>

      <!-- S3 EDUCATION 2: KASUT -->
      <div id="s3" class="clip scene" data-start="{T['s3']}" data-duration="{DU['s3']}" data-track-index="2">
        <div id="s3-ttl" class="ttl">
          <div class="badge" id="s3-badge">2</div>
          <div class="blk" id="s3-blk"><div class="blk-bg"></div><div class="blk-txt">KASUT YANG SESUAI<br><span class="c-cyan">IKUT AKTIVITI</span></div></div>
        </div>
        <div class="igwrap" id="s3-ig"><div id="s3-panel">
{cards}
        </div>
        <div id="s3-note">*Panduan umum. Sumber: AAOS OrthoInfo – Athletic Shoes</div></div>
      </div>

''')

# ------------------------------------------------------------------ timeline s1-s3
block('      // ---- S1 hook (headline already on frame 0)', '      // ---- S4 tips', '''      // ---- S1 hook (headline already on frame 0)
      ["#s1-l1", "#s1-l2", "#s1-l3"].forEach((sel, i) => {{
        tl.fromTo(sel, {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.1, duration: 0.06 }}, {{ scale: 1, duration: 0.2, ease: "power2.out" }}], transformOrigin: "50% 50%" }}, 0.03 + i * 0.03);
      }});
      tl.fromTo("#vw-s1", {{ x: 0, y: 0 }}, {{ keyframes: [{{ x: -16, y: 10, duration: 0.04 }}, {{ x: 14, y: -12, duration: 0.04 }}, {{ x: -10, y: 8, duration: 0.04 }}, {{ x: 8, y: -4, duration: 0.04 }}, {{ x: -4, y: 2, duration: 0.04 }}, {{ x: 0, y: 0, duration: 0.05 }}] }}, 0.04);
      tl.fromTo("#s1-hl", {{ x: 0, y: 0 }}, {{ keyframes: [{{ x: 12, y: -8, duration: 0.04 }}, {{ x: -10, y: 8, duration: 0.04 }}, {{ x: 6, y: -4, duration: 0.04 }}, {{ x: 0, y: 0, duration: 0.05 }}] }}, 0.04);
      tl.fromTo(".vs", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.25, duration: 0.15 }}, {{ scale: 1, duration: 0.2 }}], immediateRender: false }}, 2.1);
      tl.fromTo("#s1-sub", {{ opacity: 0, x: -700 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, 0.5);
      [0, 1, 2].forEach(i => {{
        tl.fromTo("#s1-i" + i, {{ opacity: 0, scale: 0.2, y: 60 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.35, ease: POP }}, 1.0 + i * 0.32);
        tl.fromTo("#s1-i" + i + " .pico", {{ y: 0 }}, {{ keyframes: [{{ y: -10, duration: 0.2 - i * 0.04 }}, {{ y: 0, duration: 0.2 - i * 0.04 }}, {{ y: -10, duration: 0.2 - i * 0.04 }}, {{ y: 0, duration: 0.2 - i * 0.04 }}, {{ y: -10, duration: 0.2 - i * 0.04 }}, {{ y: 0, duration: 0.2 - i * 0.04 }}], immediateRender: false }}, 2.2);
      }});

      // ---- S2 perbezaan (table)
      const s2 = S.s2;
      tl.fromTo("#s2-badge", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, s2 + 0.15);
      tl.fromTo("#s2-blk", {{ opacity: 0, x: -400 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s2 + 0.25);
      tl.fromTo("#s2-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s2 + 0.35);
      [0, 1, 2].forEach(i => {{
        tl.fromTo("#s2-h" + i, {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP }}, s2 + 0.6 + i * 0.12);
      }});
      for (let i = 0; i < 4; i++) {{
        const t0 = s2 + {BROW0} + i * {BROWSTEP};
        tl.fromTo("#s2-row" + i, {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, t0);
        tl.fromTo("#s2-row" + i + " .bc", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: POP, stagger: 0.1 }}, t0 + 0.12);
      }}
      tl.fromTo("#s2-row2 .mtr i.on", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.2, stagger: 0.07, transformOrigin: "0% 50%" }}, s2 + {BROW0} + 2 * {BROWSTEP} + 0.3);
      tl.fromTo("#s2-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s2 + 1.2);

      // ---- S3 kasut
      const s3 = S.s3;
      tl.fromTo("#s3-badge", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, s3 + 0.15);
      tl.fromTo("#s3-blk", {{ opacity: 0, x: -400 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s3 + 0.25);
      tl.fromTo("#s3-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s3 + 0.35);
      for (let i = 0; i < {len(SHOES)}; i++) {{
        const t0 = s3 + {CROW0} + i * {CROWSTEP};
        tl.fromTo("#s3-card" + i, {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, t0);
        tl.fromTo("#s3-shoe" + i, {{ x: -60, rotation: -10 }}, {{ x: 0, rotation: 0, duration: 0.4, ease: "back.out(1.8)" }}, t0 + 0.05);
      }}
      tl.fromTo("#s3-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s3 + 1.0);

''')

# ------------------------------------------------------------------ copy changes
rep('<div id="s8-stamp">RUGI TAK GRAB!</div>', '<div id="s8-stamp">RUGI SANGAT TAK GRAB!</div>')
rep('<div class="blk-txt">PAKAI KASUT<br><span class="c-cyan">WALAUPUN DALAM RUMAH</span></div>',
    '<div class="blk-txt">PAKAI KASUT<br><span class="c-cyan">WALAUPUN TREADMILL DALAM RUMAH</span></div>')
rep('print("kcal", KCAL, "paces", PACES, "total", TOTAL, "sfx", len(SFX))', 'print("acts", [(a[1], a[3], a[4]) for a in ACTS], "total", TOTAL, "sfx", len(SFX))')
open('scripts/gen_index_v5.py', 'w').write(s)
print("ok")
