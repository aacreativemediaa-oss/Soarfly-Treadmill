"""Build gen_index_v4.py ("Target 10,000 langkah 2027?") from gen_index_v3.py."""
s = open('scripts/gen_index_v3.py').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:100]
    s = s.replace(a, b)


rep('''Format B (tanpa voiceover), "10,000 langkah sehari" version, bold palette:
  magenta #E5007D · teal #00BFA6 · lime #B8FF1F · vermilion #FF3B1F · yellow #FFD400 (harga/CTA only)''',
    '''Format B (tanpa voiceover), "Target 10,000 langkah sehari tahun 2027?" version, bold palette:
  electric blue #0057FF · blaze orange #FF5A00 · ice cyan #7DF9FF · red #FF1F3D · yellow #FFD400 (harga/CTA only)''')

# ------------------------------------------------------------------ timing
rep('''    ("s1", "x1_hook", 4.0),
    ("s2", "x2_kalori", 10.0),
    ("s3", "x3_jarak", 10.0),
    ("s4", "x4_tips", 5.0),
    ("s5", "x5_lipat", 4.0),
    ("s6", "x6_angkat", 4.0),
    ("s7", "x7_remote", 4.0),
    ("s8", "x8_harga", 3.5),
    ("s9", "x9_cta", 4.0),''', '''    ("s1", "y1_hook", 4.0),
    ("s2", "y2_kalori", 10.0),
    ("s3", "y3_laju", 6.5),
    ("s4", "y4_tips", 5.0),
    ("s5", "y5_tv", 4.0),
    ("s6", "y6_remote", 3.5),
    ("s7", "y7_senyap", 4.0),
    ("s8", "y8_harga", 3.5),
    ("s9", "y9_cta", 4.0),''')

# ------------------------------------------------------------------ data
rep('WEIGHTS = [60, 70, 80, 90, 100, 110]', 'WEIGHTS = [65, 75, 85, 95, 105, 115]')
rep('# 370 430 495 555 615 680\nKMAX = 700', '# 400 460 525 585 645 710\nKMAX = 750')
rep('''SROW0, SROWSTEP = 0.9, 0.8  # speed rows''', '''SROW0, SROWSTEP = 0.9, 0.85  # pace rows (briskwalk / jogging / running)

# Edu 2: 2024 Adult Compendium of Physical Activities (Herrmann et al. 2024, pacompendium.com)
#   17358 walking, treadmill, 3.5-3.9 mph (5.6-6.3 km/h) "brisk"          MET 4.8
#   12405/12408 running/jogging (treadmill) 4.0-4.9 mph (6.4-7.9 km/h)      MET 6.5
#   12030+ running, 5.0 mph (8.0 km/h) and faster                           MET 8.5+
PACES = [  # key, label, intensity, lo km/j, hi km/j (None = and above)
    ("walk", "BRISKWALK", "INTENSITI SEDERHANA", 5.6, 6.3),
    ("jog", "JOGGING", "INTENSITI TINGGI", 6.4, 7.9),
    ("run", "RUNNING", "INTENSITI SANGAT TINGGI", 8.0, None),
]
PMIN, PMAX = 4.0, 10.0  # scale of the range bars (km/j)''')

# ------------------------------------------------------------------ sfx
rep('''sfx("swoosh", T["s3"] + 0.3, 0.6)
for i in range(len(SPEEDS)):
    sfx("tick", T["s3"] + SROW0 + i * SROWSTEP + 0.02, 0.7)
sfx("pop_a", T["s3"] + SROW0 + len(SPEEDS) * SROWSTEP + 0.2, 0.55)''', '''sfx("swoosh", T["s3"] + 0.3, 0.6)
for i in range(len(PACES)):
    sfx("tick", T["s3"] + SROW0 + i * SROWSTEP + 0.02, 0.7)
    sfx("pop_a", T["s3"] + SROW0 + i * SROWSTEP + 0.4, 0.5)''')
rep('''sfx("pop_a", T["s5"] + 0.35, 0.65)
sfx("pop_b", T["s5"] + 0.8, 0.65)
sfx("impact", T["s6"] + 0.3, 0.55)
sfx("pop_a", T["s6"] + 0.8, 0.65)
sfx("pop_b", T["s7"] + 0.35, 0.65)
sfx("pop_a", T["s7"] + 1.2, 0.6)
sfx("pop_b", T["s7"] + 1.6, 0.6)''', '''sfx("impact", T["s5"] + 0.3, 0.5)
sfx("pop_b", T["s5"] + 0.75, 0.65)
sfx("pop_a", T["s5"] + 1.05, 0.6)
sfx("pop_b", T["s6"] + 0.3, 0.65)
sfx("pop_a", T["s6"] + 0.75, 0.6)
for _k in range(6):
    sfx("tick", T["s6"] + 1.2 + _k * 0.28, 0.6)
sfx("ding", T["s6"] + 2.9, 0.4)
sfx("swoosh", T["s7"] + 0.3, 0.55)
sfx("pop_b", T["s7"] + 0.75, 0.6)
sfx("pop_a", T["s7"] + 1.1, 0.5)''')

# ------------------------------------------------------------------ svg pieces
rep('''FOLD = \'\'\'''', '''def runner(kind):
    """Stick figure: walk / jog / run (more lean + stride each step)."""
    P = {
        "walk": dict(lean=4, head=(52, 20), hip=(50, 62), arms="M52 36 L40 54 M52 36 L64 52", legs="M50 62 L40 92 M50 62 L62 92"),
        "jog": dict(lean=10, head=(56, 20), hip=(50, 60), arms="M54 34 L38 46 L44 58 M54 34 L68 44 L76 34", legs="M50 60 L36 78 L30 94 M50 60 L66 76 L64 94"),
        "run": dict(lean=18, head=(62, 20), hip=(50, 58), arms="M58 34 L38 40 L40 56 M58 34 L74 46 L86 36", legs="M50 58 L28 70 L18 88 M50 58 L72 76 L70 96"),
    }[kind]
    hx, hy = P["head"]; px, py = P["hip"]
    return (f\'<svg class="pico" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#FF6B00" stroke="#000" stroke-width="5"/>\'
            f\'<g fill="none" stroke="#000" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">\'
            f\'<path d="M{hx - 4} {hy + 10} L{px} {py}"/><path d="{P["arms"]}"/><path d="{P["legs"]}"/></g>\'
            f\'<circle cx="{hx}" cy="{hy}" r="9" fill="#000"/></svg>\')


TV = \'\'\'<svg id="s5-tv" viewBox="0 0 170 150" width="150" height="132">
  <rect x="8" y="8" width="154" height="96" rx="10" fill="#0b0b12" stroke="#fff" stroke-width="7"/>
  <rect x="20" y="20" width="130" height="72" rx="4" fill="#00D1FF"/>
  <path d="M70 92 L100 92 L104 108 L66 108 Z" fill="#fff"/>
  <g id="s5-mini"><rect x="40" y="122" width="90" height="16" rx="7" fill="#7B2FFF" stroke="#fff" stroke-width="4"/></g>
</svg>\'\'\'

REMOTE_LCD = \'\'\'<div id="s6-lcd"><div class="lab">SPEED</div><div id="s6-spd">3,0</div><div class="unit">KM/J</div></div>\'\'\'

QUIET = \'\'\'<svg id="s7-ico" viewBox="0 0 160 160" width="150" height="150">
  <circle cx="80" cy="80" r="74" fill="#00D1FF" stroke="#000" stroke-width="7"/>
  <path d="M38 64 L58 64 L82 42 L82 118 L58 96 L38 96 Z" fill="#000"/>
  <g id="s7-waves" fill="none" stroke="#000" stroke-width="7" stroke-linecap="round">
    <path d="M96 66 Q104 80 96 94"/><path d="M108 56 Q122 80 108 104"/>
  </g>
  <path id="s7-slash" d="M34 126 L126 34" stroke="#FF2D55" stroke-width="12" stroke-linecap="round"/>
</svg>\'\'\'

FOLD = \'\'\'''')

# ------------------------------------------------------------------ rows html
rep('''srows = []
for i, (kmh, km, mins) in enumerate(SPEEDS):
    srows.append(f\'\'\'          <div class="srow" id="s3-row{i}">
            <div class="spd">{dec(kmh)}<small>KM/J</small></div>
            <div class="dist"><div class="dtrack"><div class="dfill" id="s3-dfill{i}" style="width:{km / DMAX * 100:.1f}%"></div></div><div class="dval" id="s3-dval{i}">{dec(km)}<small>KM</small></div></div>
            <div class="tm" id="s3-tm{i}">{hm(mins)}</div>
          </div>\'\'\')''', '''srows = []
for i, (key, lab, inten, lo, hi) in enumerate(PACES):
    left = (lo - PMIN) / (PMAX - PMIN) * 100
    right = ((hi if hi else PMAX) - PMIN) / (PMAX - PMIN) * 100
    val = f"{dec(lo)}–{dec(hi)}" if hi else f"{dec(lo)}+"
    srows.append(f\'\'\'          <div class="prow" id="s3-row{i}">
            <div class="ptop"><div class="picw" id="s3-ic{i}">{runner(key)}</div>
              <div class="pname"><div class="pl">{lab}</div><div class="pi">{inten}</div></div>
              <div class="pval" id="s3-val{i}">{val}<small>KM/J</small></div></div>
            <div class="ptrack"><div class="pseg{" open" if not hi else ""}" id="s3-seg{i}" style="left:{left:.1f}%;width:{right - left:.1f}%"></div></div>
          </div>\'\'\')
ticks = "".join(f\'<span style="left:{(k - PMIN) / (PMAX - PMIN) * 100:.1f}%">{k}</span>\' for k in range(int(PMIN), int(PMAX) + 1, 2))''')

# ------------------------------------------------------------------ css
rep('''      /* s3 jarak & masa */''', '''      /* s3 pace (briskwalk / jogging / running) */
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

      /* s3 jarak & masa (unused) */''')
rep('''      #s3-note {{ position: absolute; left: 76px; width: 928px; top: 1250px;''', '''      #s3-note {{ position: absolute; left: 76px; width: 928px; top: 1215px;''')
rep('''      #s3-panel {{ position: absolute; left: 76px; top: 470px; width: 928px; padding: 18px 30px 22px; background: rgba(11,11,18,.86);
        border: 5px solid #000; border-radius: 30px; box-shadow: 0 0 0 5px var(--orange), 0 14px 0 rgba(0,0,0,.45); }}
''', '')
rep('''      /* s5-s7 usp */''', '''      /* s5 kompak depan TV */
      #s5-hl {{ top: 860px; }}
      #s5-sub {{ top: 978px; }}
      #s5-tvwrap {{ position: absolute; left: 836px; top: 830px; width: 150px; height: 132px; }}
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
      #s7-icowrap {{ position: absolute; left: 465px; top: 560px; width: 150px; height: 150px; }}
      .zz {{ position: absolute; font-size: 54px; color: #fff; -webkit-text-stroke: 8px #000; paint-order: stroke fill; }}

      /* s5-s7 usp (v3, unused) */''')

# ------------------------------------------------------------------ html scenes
rep('''        <div id="s1-hl" class="center hl stroke"><div id="s1-l1" class="c-cyan">10,000 LANGKAH</div><div id="s1-l2">SEHARI</div></div>
        <div id="s1-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">TARGET <span class="c-cyan">TAHUN 2027!</span></div></div>''',
    '''        <div id="s1-hl" class="center hl stroke"><div id="s1-l1">TARGET <span class="c-cyan">10,000</span></div><div id="s1-l2">LANGKAH SEHARI</div></div>
        <div id="s1-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">TAHUN <span class="c-cyan">2027?</span></div></div>''')
rep('''<div class="blk-txt">JARAK &amp; MASA 10,000 LANGKAH<br><span class="c-cyan">IKUT SPEED TREADMILL</span></div>''',
    '''<div class="blk-txt">SPEED BERAPA NAK SET?<br><span class="c-cyan">BRISKWALK · JOGGING · RUNNING</span></div>''')
rep('''          <div class="thead"><span>SPEED</span><span>JARAK*</span><span>MASA*</span></div>
{chr(10).join(srows)}
        </div>
        <div id="s3-note">*Anggaran ikut purata langkah seminit di treadmill<br>Sumber: CADENCE-Adults (Tudor-Locke et al. 2019)</div></div>''',
    '''          <div class="thead"><span>JENIS</span><span>SPEED TREADMILL*</span></div>
{chr(10).join(srows)}
          <div class="pscale">{ticks}</div>
        </div>
        <div id="s3-note">*Anggaran untuk dewasa, treadmill rata (0% incline)<br>Sumber: 2024 Adult Compendium of Physical Activities</div></div>''')
rep('''      <!-- S5 USP: LIPAT -->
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
      </div>''', '''      <!-- S5 USP: KOMPAK DEPAN TV -->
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
          <div class="pill pill-cyan" id="s6-pill0">{CHECK}<span>SPEED +</span></div>
          <div class="pill pill-cyan" id="s6-pill1">{CHECK}<span>SPEED −</span></div>
        </div>
      </div>

      <!-- S7 USP: SENYAP -->
      <div id="s7" class="clip scene" data-start="{T['s7']}" data-duration="{DU['s7']}" data-track-index="2">
        <div id="s7-hl" class="center hl stroke"><span class="c-cyan">TAK BISING!</span></div>
        <div id="s7-sub" class="blk"><div class="blk-bg"></div><div class="blk-txt">JIRAN BAWAH TAK DENGAR</div></div>
        <div id="s7-icowrap">{QUIET}
          <div class="zz" id="s7-z0" style="left:150px;top:-10px">Z</div>
          <div class="zz" id="s7-z1" style="left:190px;top:-60px;font-size:44px">Z</div>
          <div class="zz" id="s7-z2" style="left:222px;top:-102px;font-size:34px">Z</div>
        </div>
      </div>''')

# ------------------------------------------------------------------ timeline
rep('''      tl.fromTo("#s3-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s3 + 0.35);
      for (let i = 0; i < {len(SPEEDS)}; i++) {{
        const t0 = s3 + {SROW0} + i * {SROWSTEP};
        tl.fromTo("#s3-row" + i, {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, t0);
        tl.fromTo("#s3-dfill" + i, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.55, ease: "power2.out" }}, t0 + 0.08);
        tl.fromTo("#s3-tm" + i, {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: POP }}, t0 + 0.3);
      }}
      tl.fromTo("#s3-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s3 + 1.0);''', '''      tl.fromTo("#s3-panel", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, s3 + 0.35);
      for (let i = 0; i < {len(PACES)}; i++) {{
        const t0 = s3 + {SROW0} + i * {SROWSTEP};
        tl.fromTo("#s3-row" + i, {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, t0);
        tl.fromTo("#s3-ic" + i, {{ scale: 0, rotation: -40 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: POP }}, t0 + 0.05);
        tl.fromTo("#s3-seg" + i, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, t0 + 0.15);
        tl.fromTo("#s3-val" + i, {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: POP }}, t0 + 0.38);
        tl.fromTo("#s3-ic" + i, {{ y: 0 }}, {{ keyframes: [{{ y: -8, duration: 0.18 - i * 0.04 }}, {{ y: 0, duration: 0.18 - i * 0.04 }}, {{ y: -8, duration: 0.18 - i * 0.04 }}, {{ y: 0, duration: 0.18 - i * 0.04 }}, {{ y: -8, duration: 0.18 - i * 0.04 }}, {{ y: 0, duration: 0.18 - i * 0.04 }}], immediateRender: false }}, s3 + 3.6);
      }}
      tl.fromTo(".pscale", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, s3 + 0.9);
      tl.fromTo("#s3-note", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, s3 + 1.0);''')
rep('''      // ---- S5 lipat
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
      tl.to("#s7-ring", {{ keyframes: [{{ scale: 1.08, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}, {{ scale: 1.08, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}, {{ scale: 1.08, duration: 0.3 }}, {{ scale: 1, duration: 0.3 }}] }}, s7 + 1.8);''',
    '''      // ---- S5 kompak depan TV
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
      }});''')

# ------------------------------------------------------------------ palette
rep('''for _a, _b in {"#7B2FFF": "#E5007D", "#FF6B00": "#00BFA6", "#00D1FF": "#B8FF1F", "#FF2D55": "#FF3B1F", "#1F3BFF": "#E5007D", "#00C46A": "#00BFA6", "#FF5A36": "#FF3B1F", "#7CFFC4": "#B8FF1F"}.items():''',
    '''for _a, _b in {"#7B2FFF": "#0057FF", "#FF6B00": "#FF5A00", "#00D1FF": "#7DF9FF", "#FF2D55": "#FF1F3D", "#1F3BFF": "#0057FF", "#00C46A": "#FF5A00", "#FF5A36": "#FF1F3D", "#7CFFC4": "#7DF9FF"}.items():''')
rep('print("kcal", KCAL, "speeds", [(dec(a), dec(b), hm(c)) for a, b, c in SPEEDS], "sfx", len(SFX))', 'print("kcal", KCAL, "paces", PACES, "total", TOTAL, "sfx", len(SFX))')

# ------------------------------------------------------------------ layout fixes after first snapshot
rep("""      /* s5-s7 usp (v3, unused) */
      #s5-hl, #s7-hl {{ top: 300px; }}
      #s5-sub {{ top: 418px; }}
      #s5-foldwrap {{ position: absolute; left: 410px; top: 540px; width: 260px; height: 170px; }}
      #s6-hl {{ top: 1250px; }}
      #s6-sub {{ top: 1368px; }}
      #s6-iconwrap {{ position: absolute; left: 852px; top: 1236px; width: 150px; height: 150px; }}
      #s7-pills {{ position: absolute; left: 0; width: 1080px; top: 525px; display: flex; justify-content: center; gap: 18px; }}
      #s7-ring {{ position: absolute; left: 330px; top: 900px; width: 340px; height: 340px; border-radius: 50%; border: 10px solid var(--cyan);
        box-shadow: 0 0 0 6px #000, inset 0 0 0 6px #000; }}
""", "")
rep("#s5-hl {{ top: 860px; }}", "#s5-hl {{ top: 300px; }}")
rep("#s5-sub {{ top: 978px; }}", "#s5-sub {{ top: 418px; }}")
rep("#s5-tvwrap {{ position: absolute; left: 836px; top: 830px;", "#s5-tvwrap {{ position: absolute; left: 846px; top: 520px;")
rep("#s7-icowrap {{ position: absolute; left: 465px; top: 560px;", "#s7-icowrap {{ position: absolute; left: 110px; top: 640px;")

rep("""<div class="pill pill-cyan" id="s6-pill0">{CHECK}<span>SPEED +</span></div>""",
    """<div class="pill pill-cyan" id="s6-pill0"><svg class="ico-check" viewBox="0 0 40 40"><path d="M20 6 L36 32 L4 32 Z" fill="#000"/></svg><span>SPEED +</span></div>""")
rep("""<div class="pill pill-cyan" id="s6-pill1">{CHECK}<span>SPEED −</span></div>""",
    """<div class="pill pill-cyan" id="s6-pill1"><svg class="ico-check" viewBox="0 0 40 40"><path d="M4 8 L36 8 L20 34 Z" fill="#000"/></svg><span>SPEED −</span></div>""")

# ------------------------------------------------------------------ user: kecilkan semua tulisan 20%
rep("transform: scale(0.85); transform-origin: 540px 470px; }}", "transform: scale(0.68); transform-origin: 540px 450px; }}")
rep("""    </style>""", """      /* ---- text -20% (user request) */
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
    </style>""")
rep('<div class="zz" id="s7-z1" style="left:190px;top:-60px;font-size:44px">Z</div>', '<div class="zz" id="s7-z1" style="left:186px;top:-52px;font-size:35px">Z</div>')
rep('<div class="zz" id="s7-z2" style="left:222px;top:-102px;font-size:34px">Z</div>', '<div class="zz" id="s7-z2" style="left:214px;top:-88px;font-size:27px">Z</div>')
open('scripts/gen_index_v4.py', 'w').write(s)
print("ok")
