p='scripts/gen_index_v2.py'; s=open(p).read()
def rep(a,b,count=1):
    global s
    assert a in s, a[:80]
    s=s.replace(a,b) if count==0 else s.replace(a,b,count)

# clips
for i,n in enumerate(["hook","kalori","otot","tips","lipat","angkat","remote","harga","cta"],1):
    rep(f'"c{i}_{n}"', f'"w{i}_{n}"')
# data: 10 minit, 50-110kg
rep('''# Briskwalk 15 minit: kcal = MET x 3.5 x kg / 200 x minit, MET 4.8 (2024 Adult Compendium)
WEIGHTS = [55, 65, 75, 85, 95, 105, 115]
KCAL = [int(4.8 * 3.5 * w / 200 * 15 + 0.5) for w in WEIGHTS]  # 69 82 95 107 120 132 145
KMAX = 150''','''# Briskwalk 10 minit: kcal = MET x 3.5 x kg / 200 x minit, MET 4.8 (2024 Adult Compendium)
WEIGHTS = [50, 60, 70, 80, 90, 100, 110]
KCAL = [int(4.8 * 3.5 * w / 200 * 10 + 0.5) for w in WEIGHTS]  # 42 50 59 67 76 84 92
KMAX = 100''')
# hook sfx
rep('''sfx("pop_b", 1.95, 0.7)
sfx("pop_a", 2.85, 0.7)
sfx("ding", 2.9, 0.45)''','''sfx("tick", 1.25, 0.6)
sfx("tick", 1.45, 0.6)
sfx("pop_b", 1.9, 0.7)
sfx("ding", 1.95, 0.45)''')
# tips sfx
rep('''sfx("pop_b", T["s4"] + 0.3, 0.7)
sfx("swoosh", T["s4"] + 0.65, 0.55)''','''sfx("pop_b", T["s4"] + 0.3, 0.7)
sfx("swoosh", T["s4"] + 0.65, 0.55)
sfx("impact", T["s4"] + 1.22, 0.35)
sfx("pop_a", T["s4"] + 1.65, 0.6)''')
# baju raya svg
a=s.index("SHIRT = '''"); b=s.index("FLAME = ")
s=s[:a]+'''SHIRT = \'\'\'<svg id="s1-shirt" viewBox="0 0 300 300" width="300" height="300">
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
</svg>\'\'\'

'''+s[b:]
# flame coral
rep('fill="#FF6B00" stroke="#000" stroke-width="5"/><path d="M30 40','fill="#FF5A36" stroke="#000" stroke-width="5"/><path d="M30 40')
# tips illustration replaces gauge
a=s.index("GAUGE = '''"); b=s.index("FOLD = ")
s=s[:a]+'''GAUGE = \'\'\'<svg id="s4-shoe" viewBox="0 0 440 250" width="440" height="250">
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
</svg>\'\'\'

HOUSE = \'\'\'<svg id="s4-house" viewBox="0 0 140 140" width="130" height="130">
  <circle cx="70" cy="70" r="64" fill="#00C46A" stroke="#000" stroke-width="7"/>
  <path d="M30 70 L70 36 L110 70 L100 70 L100 104 L40 104 L40 70 Z" fill="#fff" stroke="#000" stroke-width="5" stroke-linejoin="round"/>
  <rect x="60" y="78" width="20" height="26" fill="#000"/>
</svg>\'\'\'

'''+s[b:]
# palette css + new class
rep('.c-cyan {{ color: var(--cyan); }}','.c-cyan {{ color: var(--cyan); }} .c-coral {{ color: #FF5A36; }}')
# hook layout & text
rep('#s1-shirtwrap {{ position: absolute; left: 640px; top: 640px; width: 340px; height: 340px; }}','#s1-shirtwrap {{ position: absolute; left: 60px; top: 650px; width: 340px; height: 340px; }}')
rep('<div id="s1-l1" class="c-cyan">15 MINIT</div>','<div id="s1-l1" class="c-coral">10 MINIT</div>')
rep('<div class="blk-txt">RAYA 2027 BOLEH PAKAI SAIZ S</div>','<div class="blk-txt">RAYA 2027 BOLEH PAKAI <span class="c-cyan">WANZAR</span></div>')
rep('<div id="s1-shirtwrap">{SHIRT}</div>','''<div id="s1-shirtwrap">{SHIRT}
          <div id="s1-st0" class="star" style="left:-18px;top:-10px">{STAR}</div>
          <div id="s1-st1" class="star" style="left:290px;top:20px">{STAR}</div>
          <div id="s1-st2" class="star" style="left:-10px;top:250px">{STAR}</div>
        </div>''')
# titles
rep('KALORI TERBAKAR<br><span class="c-yellow">15 MINIT BRISKWALK</span>','KALORI TERBAKAR<br><span class="c-cyan">10 MINIT BRISKWALK</span>')
rep('*Anggaran untuk 15 minit briskwalk · MET 4.8 (2024 Adult Compendium)','*Anggaran untuk 10 minit briskwalk · MET 4.8 (2024 Adult Compendium)')
rep('OTOT YANG<br><span class="c-yellow">DILATIH SEMASA BRISKWALK</span>','OTOT YANG<br><span class="c-cyan">DILATIH SEMASA BRISKWALK</span>')
# tips html/css
rep('MULA DENGAN SPEED<br><span class="c-cyan">PERLAHAN DAHULU</span></div></div>\n        <div id="s4-gwrap">{GAUGE}</div>',
    'PAKAI KASUT<br><span class="c-cyan">WALAUPUN DALAM RUMAH</span></div></div>\n        <div id="s4-gwrap">{GAUGE}</div>\n        <div id="s4-hwrap">{HOUSE}</div>')
rep('#s4-gwrap {{ position: absolute; left: 320px; top: 600px; width: 440px; height: 260px; }}',
    '#s4-gwrap {{ position: absolute; left: 270px; top: 1225px; width: 440px; height: 250px; }}\n      #s4-hwrap {{ position: absolute; left: 740px; top: 1245px; width: 130px; height: 130px; }}')
# hook js
a=s.index('      tl.fromTo("#s1-shirtwrap"'); b=s.index('      // ---- S2 kalori table')
s=s[:a]+'''      tl.fromTo("#s1-shirtwrap", {{ opacity: 0, scale: 0.3, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, 0.9);
      [0, 1, 2].forEach(i => {{
        tl.fromTo("#s1-st" + i, {{ scale: 0, rotation: 0 }}, {{ keyframes: [{{ scale: 1.2, rotation: 45, duration: 0.3 }}, {{ scale: 0.7, rotation: 90, duration: 0.4 }}, {{ scale: 1.1, rotation: 135, duration: 0.4 }}, {{ scale: 0.8, rotation: 180, duration: 0.4 }}, {{ scale: 1, rotation: 225, duration: 0.4 }}] }}, 1.2 + i * 0.15);
      }});
      tl.fromTo("#s1-ok", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: POP, svgOrigin: "252 240" }}, 1.88);
      tl.fromTo("#s1-shirt", {{ y: 0 }}, {{ keyframes: [{{ y: -10, duration: 0.4, ease: "sine.inOut" }}, {{ y: 0, duration: 0.4, ease: "sine.inOut" }}, {{ y: -10, duration: 0.4, ease: "sine.inOut" }}, {{ y: 0, duration: 0.4, ease: "sine.inOut" }}], immediateRender: false }}, 2.3);

'''+s[b:]
# tips js
a=s.index('      tl.fromTo("#s4-gwrap"'); b=s.index('      // ---- S5 lipat')
s=s[:a]+'''      tl.fromTo("#s4-gwrap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, s4 + 0.9);
      tl.fromTo("#s4-sneaker", {{ y: -90, rotation: -8 }}, {{ y: 0, rotation: 0, duration: 0.32, ease: "power3.in", svgOrigin: "220 180" }}, s4 + 0.9);
      tl.fromTo("#s4-waves", {{ opacity: 0, scale: 0.6 }}, {{ keyframes: [{{ opacity: 1, scale: 1.05, duration: 0.25 }}, {{ opacity: 0.25, scale: 1.2, duration: 0.6 }}, {{ opacity: 1, scale: 1.0, duration: 0.25 }}, {{ opacity: 0.25, scale: 1.2, duration: 0.6 }}, {{ opacity: 1, scale: 1.0, duration: 0.25 }}], svgOrigin: "220 230" }}, s4 + 1.22);
      tl.fromTo("#s4-hwrap", {{ opacity: 0, scale: 0, rotation: -30 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: POP }}, s4 + 1.62);

'''+s[b:]
# muscles coral
rep('tl.fromTo(sel, {{ fill: "#55556e" }}, {{ fill: "#FF6B00", duration: 0.2 }}','tl.fromTo(sel, {{ fill: "#55556e" }}, {{ fill: "#FF5A36", duration: 0.2 }}')
# palette swap on final html
rep('open(OUT, "w").write(html)','''for _a, _b in {"#7B2FFF": "#1F3BFF", "#FF6B00": "#00C46A", "#00D1FF": "#7CFFC4", "#FF2D55": "#E4002B"}.items():
    html = html.replace(_a, _b)
open(OUT, "w").write(html)''')
open(p,'w').write(s)
print("patched")
