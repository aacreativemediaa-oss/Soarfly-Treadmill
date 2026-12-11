"""Build gen_index_v3.py (10,000 langkah) from gen_index_v2.py (Wanzar)."""
s = open('scripts/gen_index_v2.py').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)


def cut(start_marker, end_marker, new):
    global s
    a = s.index(start_marker); b = s.index(end_marker)
    s = s[:a] + new + s[b:]


# ------------------------------------------------------------------ header / clips
rep('''Format B (tanpa voiceover), Wanzar hook version, bold palette:
  blue #1F3BFF · emerald #00C46A · coral #FF5A36 · mint #7CFFC4 · yellow #FFD400 (harga/CTA only) · red #E4002B''',
    '''Format B (tanpa voiceover), "10,000 langkah sehari" version, bold palette:
  magenta #E5007D · teal #00BFA6 · lime #B8FF1F · vermilion #FF3B1F · yellow #FFD400 (harga/CTA only)''')
cut('_DUR = [', 'SCENES, _t = [], 0.0', '''_DUR = [  # id, clip file, duration
    ("s1", "x1_hook", 4.0),
    ("s2", "x2_kalori", 10.0),
    ("s3", "x3_jarak", 10.0),
    ("s4", "x4_tips", 5.0),
    ("s5", "x5_lipat", 4.0),
    ("s6", "x6_angkat", 4.0),
    ("s7", "x7_remote", 4.0),
    ("s8", "x8_harga", 3.5),
    ("s9", "x9_cta", 4.0),
]
''')

# ------------------------------------------------------------------ data
cut('# Briskwalk 10 minit:', '# ---------------------------------------------------------------- sfx', '''# CADENCE-Adults (Tudor-Locke et al. 2019, IJBNPA, Table 2): treadmill speed -> mean cadence & METs (21-40 y)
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
WEIGHTS = [60, 70, 80, 90, 100, 110]
KCAL = [int(round(REF_MET * 3.5 * w / 200 * REF_MIN / 5.0) * 5) for w in WEIGHTS]  # 370 430 495 555 615 680
KMAX = 700

ROW0, ROWSTEP = 0.9, 0.72   # kalori rows
SROW0, SROWSTEP = 0.9, 0.8  # speed rows


def hm(mins):
    m = int(round(mins)); return f"{m // 60}J {m % 60:02d}M"


def dec(x, nd=1):
    return f"{x:.{nd}f}".replace(".", ",")

''')

# ------------------------------------------------------------------ sfx (hook + s3)
rep('''sfx("pop_a", 0.95, 0.7)
sfx("tick", 1.25, 0.6)
sfx("tick", 1.45, 0.6)
sfx("pop_b", 1.9, 0.7)
sfx("ding", 1.95, 0.45)''', '''sfx("pop_a", 0.95, 0.7)
for _k in range(8):
    sfx("tick", 1.1 + _k * 0.19, 0.55)
sfx("ding", 2.65, 0.5)
sfx("pop_b", 2.68, 0.6)''')
rep('''for i, (_, _, off) in enumerate(MUSCLES):
    sfx("pop_a" if i % 2 == 0 else "pop_b", T["s3"] + off + 0.02, 0.6)''', '''for i in range(len(SPEEDS)):
    sfx("tick", T["s3"] + SROW0 + i * SROWSTEP + 0.02, 0.7)
sfx("pop_a", T["s3"] + SROW0 + len(SPEEDS) * SROWSTEP + 0.2, 0.55)''')

# ------------------------------------------------------------------ hook graphic: step counter ring
cut("SHIRT = '''", "FLAME = ", """COUNTER = '''<svg id="s1-ring" viewBox="0 0 300 300" width="300" height="300">
  <circle cx="150" cy="150" r="136" fill="rgba(11,11,18,.86)" stroke="#000" stroke-width="10"/>
  <circle cx="150" cy="150" r="112" fill="none" stroke="rgba(255,255,255,.16)" stroke-width="24"/>
  <circle id="s1-arc" cx="150" cy="150" r="112" fill="none" stroke="#00D1FF" stroke-width="24" stroke-linecap="round"
          stroke-dasharray="703.7" stroke-dashoffset="703.7" transform="rotate(-90 150 150)"/>
  <g id="s1-feet" fill="#fff">
    <ellipse cx="136" cy="78" rx="9" ry="14" transform="rotate(-12 136 78)"/><circle cx="132" cy="96" r="6"/>
    <ellipse cx="166" cy="68" rx="9" ry="14" transform="rotate(12 166 68)"/><circle cx="169" cy="86" r="6"/>
  </g>
</svg>'''

""")
rep('''        fill="#FF5A36" stroke="#000" stroke-width="5"/><path d="M30 40''', '''        fill="#FF6B00" stroke="#000" stroke-width="5"/><path d="M30 40''') if '''        fill="#FF5A36" stroke="#000" stroke-width="5"/><path d="M30 40''' in s else None

# ------------------------------------------------------------------ s2 rows: kcal colour -> accent; s3 rows
cut('pills3 = "\\n".join(', 'audios = []', '''srows = []
for i, (kmh, km, mins) in enumerate(SPEEDS):
    srows.append(f\'\'\'          <div class="srow" id="s3-row{i}">
            <div class="spd">{dec(kmh)}<small>KM/J</small></div>
            <div class="dist"><div class="dtrack"><div class="dfill" id="s3-dfill{i}" style="width:{km / DMAX * 100:.1f}%"></div></div><div class="dval" id="s3-dval{i}">{dec(km)}<small>KM</small></div></div>
            <div class="tm" id="s3-tm{i}">{hm(mins)}</div>
          </div>\'\'\')

''')

# ------------------------------------------------------------------ css
rep('''      #s1-shirtwrap {{ position: absolute; left: 60px; top: 650px; width: 340px; height: 340px; }}
      #s1-shirt {{ width: 340px; height: 340px; }}''', '''      #s1-ringwrap {{ position: absolute; left: 60px; top: 660px; width: 320px; height: 320px; }}
      #s1-ring {{ position: absolute; left: 10px; top: 10px; width: 300px; height: 300px; }}
      #s1-num {{ position: absolute; left: 0; width: 320px; top: 126px; text-align: center; font-size: 62px; line-height: 1; color: #fff; }}
      #s1-lbl {{ position: absolute; left: 0; width: 320px; top: 198px; text-align: center; font-family: "MontserratX", sans-serif; font-weight: 900;
        font-size: 20px; letter-spacing: 2px; color: var(--cyan); }}''')
rep('.kc {{ width: 130px; text-align: right; font-size: 68px; line-height: 1; color: var(--yellow); }}',
    '.kc {{ width: 150px; text-align: right; font-size: 68px; line-height: 1; color: var(--cyan); }}')
cut('      /* s3 otot */', '      /* s4 tips */', '''      /* s3 jarak & masa */
      #s3-panel {{ position: absolute; left: 76px; top: 470px; width: 928px; padding: 18px 30px 22px; background: rgba(11,11,18,.86);
        border: 5px solid #000; border-radius: 30px; box-shadow: 0 0 0 5px var(--orange), 0 14px 0 rgba(0,0,0,.45); }}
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
      #s3-note {{ position: absolute; left: 76px; width: 928px; top: 1250px; text-align: center; font-family: "MontserratX", sans-serif;
        font-weight: 800; font-size: 24px; line-height: 1.35; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}

''')
rep('''      #s2-note {{ position: absolute; left: 108px; width: 864px; top: 1300px; text-align: center; font-family: "MontserratX", "Montserrat", sans-serif;
        font-weight: 800; font-size: 24px; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}''',
    '''      #s2-note {{ position: absolute; left: 108px; width: 864px; top: 1200px; text-align: center; font-family: "MontserratX", "Montserrat", sans-serif;
        font-weight: 800; font-size: 24px; line-height: 1.35; color: #fff; text-shadow: 0 2px 6px rgba(0,0,0,.9); }}''')

# ------------------------------------------------------------------ html
cut('        <div id="s1-hl" class="center hl stroke">', '      <!-- S2 EDUCATION 1: KALORI -->', '''        <div id="s1-hl" class="center hl stroke"><div id="s1-l1" class="c-cyan">10,000 LANGKAH</div><div id="s1-l2">SEHARI</div></div>
        <div id="s1-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">TARGET <span class="c-cyan">TAHUN 2027!</span></div></div>
        <div id="s1-ringwrap">{COUNTER}
          <div id="s1-num">0</div><div id="s1-lbl">LANGKAH</div>
          <div id="s1-st0" class="star" style="left:-18px;top:-14px">{STAR}</div>
          <div id="s1-st1" class="star" style="left:268px;top:6px">{STAR}</div>
          <div id="s1-st2" class="star" style="left:-14px;top:250px">{STAR}</div>
        </div>
      </div>

''')
rep('KALORI TERBAKAR<br><span class="c-cyan">10 MINIT BRISKWALK</span>', 'KALORI TERBAKAR<br><span class="c-cyan">10,000 LANGKAH SEHARI</span>')
rep('<div id="s2-note">*Anggaran untuk 10 minit briskwalk · MET 4.8 (2024 Adult Compendium)</div>',
    '<div id="s2-note">*Anggaran pada speed {dec(REF_MPH * 1.609344)} km/j (±{int(round(REF_MIN))} minit) · formula ACSM<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div>')
cut('      <!-- S3 EDUCATION 2: OTOT -->', '      <!-- S4 TIPS -->', '''      <!-- S3 EDUCATION 2: JARAK & MASA -->
      <div id="s3" class="clip scene" data-start="{T['s3']}" data-duration="{DU['s3']}" data-track-index="2">
        <div id="s3-ttl" class="ttl">
          <div class="badge" id="s3-badge">2</div>
          <div class="blk" id="s3-blk"><div class="blk-bg"></div><div class="blk-txt">JARAK &amp; MASA 10,000 LANGKAH<br><span class="c-cyan">IKUT SPEED TREADMILL</span></div></div>
        </div>
        <div id="s3-panel">
          <div class="thead"><span>SPEED</span><span>JARAK*</span><span>MASA*</span></div>
{chr(10).join(srows)}
        </div>
        <div id="s3-note">*Anggaran ikut purata langkah seminit di treadmill<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div>
      </div>

''')

# ------------------------------------------------------------------ js
cut('      tl.fromTo("#s1-shirtwrap"', '      // ---- S2 kalori table', '''      tl.fromTo("#s1-ringwrap", {{ opacity: 0, scale: 0.3, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, 0.9);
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

''')
cut('      // ---- S3 muscles', '      // ---- S4 tips', '''      // ---- S3 jarak & masa
      const s3 = S.s3;
      tl.fromTo("#s3-badge", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, s3 + 0.15);
      tl.fromTo("#s3-blk", {{ opacity: 0, x: -400 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, s3 + 0.25);
      tl.fromTo("#s3-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s3 + 0.35);
      for (let i = 0; i < {len(SPEEDS)}; i++) {{
        const t0 = s3 + {SROW0} + i * {SROWSTEP};
        tl.fromTo("#s3-row" + i, {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, t0);
        tl.fromTo("#s3-dfill" + i, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.55, ease: "power2.out" }}, t0 + 0.08);
        tl.fromTo("#s3-tm" + i, {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: POP }}, t0 + 0.3);
      }}
      tl.fromTo("#s3-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s3 + 1.0);

''')
rep('tl.fromTo(sel, {{ fill: "#55556e" }}, {{ fill: "#FF5A36", duration: 0.2 }}', 'void 0') if 'tl.fromTo(sel, {{ fill: "#55556e" }}, {{ fill: "#FF5A36", duration: 0.2 }}' in s else None

# ------------------------------------------------------------------ palette
rep('''for _a, _b in {"#7B2FFF": "#1F3BFF", "#FF6B00": "#00C46A", "#00D1FF": "#7CFFC4", "#FF2D55": "#E4002B"}.items():''',
    '''for _a, _b in {"#7B2FFF": "#E5007D", "#FF6B00": "#00BFA6", "#00D1FF": "#B8FF1F", "#FF2D55": "#FF3B1F", "#1F3BFF": "#E5007D", "#00C46A": "#00BFA6", "#FF5A36": "#FF3B1F", "#7CFFC4": "#B8FF1F"}.items():''')
rep('print("kcal", KCAL, "sfx", len(SFX))', 'print("kcal", KCAL, "speeds", [(dec(a), dec(b), hm(c)) for a, b, c in SPEEDS], "sfx", len(SFX))')

# ------------------------------------------------------------------ infographic scale (user: kecilkan sikit)
rep('<div id="s2-panel">', '<div class="igwrap" id="s2-ig"><div id="s2-panel">')
rep('formula ACSM<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div>', 'formula ACSM<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div></div>')
rep('<div id="s3-panel">', '<div class="igwrap" id="s3-ig"><div id="s3-panel">')
rep('di treadmill<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div>', 'di treadmill<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div></div>')
rep('    </style>', '      .igwrap {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform: scale(0.85); transform-origin: 540px 470px; }}\n    </style>')
open('scripts/gen_index_v3.py', 'w').write(s)
print("ok")
