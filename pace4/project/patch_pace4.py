import sys
s = open('scripts/gen_pace3.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
def block(a, b, new):
    global s
    i = s.index(a); j = s.index(b, i)
    assert s.count(a) == 1
    s = s[:i] + new + s[j:]
rep('DUR = 42.84', 'DUR = 46.18')
rep('FIRST_CUT = 5.59', 'FIRST_CUT = 7.60')
rep('SUB_AT = 4.16      # VO "pakai je treadmill"', 'SUB_AT = 4.48      # VO "tapi tak ada masa nak pergi taman"')
rep('PMAX_AT = 21.94    # VO "14km"', 'PMAX_AT = 31.46    # VO "14km"')
rep('MARKER_AT = 21.3', 'MARKER_AT = 30.70')
block('PILLS = [', 'SLOT_Y = [', '''PILLS = [
    (8.40, 9.66, 0, "green", "BRISKWALK KAT RUMAH JE", "check"),
    (11.40, 12.62, 0, "green", "SAIZ KOMPAK", "check"),
    (13.22, 15.72, 0, "green", "SENANG ALIH MANA-MANA", "check"),
    (14.54, 15.72, 1, "green", "ANGKAT SEORANG PUN BOLEH", "check"),
    (17.42, 20.08, 0, "white", "DUDUK APARTMENT?", None),
    (18.66, 20.08, 1, "green", "TAK RISAU BUNYI BISING", "check"),
    (20.86, 24.92, 0, "green", "MOTOR SENYAP", "check"),
    (22.82, 24.92, 1, "green", "JIRAN BAWAH TAK DENGAR", "check"),
    (25.72, 29.20, 0, "green", "DAPAT REMOTE CONTROL", "check"),
    (27.60, 29.20, 1, "green", "SENANG KAWAL SPEED", "check"),
    (38.72, 41.10, 0, "yellow", "HUJUNG TAHUN MURAH GILA", None),
    (40.62, 41.10, 1, "red", "RUGI TAK GRAB!", None),
    (41.54, DUR, 0, "red", "SEBELUM HARGA NAIK", None),
    (42.60, DUR, 1, "yellow", "CHECKOUT DI LINK BAWAH", "down"),
]
''')
rep('INFO_START, INFO_END = 20.80, 27.30', 'INFO_START, INFO_END = 29.20, 37.78')
rep('("BRISKWALK", 5.0, 7.0, GREEN, 23.94)', '("BRISKWALK", 5.0, 7.0, GREEN, 33.32)')
rep('("JOGGING", 7.0, 9.5, YELLOW, 25.28)', '("JOGGING", 7.0, 9.5, YELLOW, 34.62)')
rep('("RUNNING", 9.5, 14.0, PINK, 26.62)', '("RUNNING", 9.5, 14.0, PINK, 36.04)')
rep('<div class="l1">NAK START BERSENAM</div><div class="l2">TAPI MALAM JE ADA MASA?</div>',
    '<div class="l1">NAK START BRISKWALK?</div><div class="l2">TAPI TAK ADA MASA?</div>')
rep('<div id="sub-tx">PAKAI JE TREADMILL NI</div>', '<div id="sub-tx">TAK SEMPAT KE TAMAN / GYM</div>')
rep('sub-headline lands when VO says "pakai je treadmill"', 'sub-headline lands when VO says "tapi tak ada masa"')
open('scripts/gen_pace4.py', 'w').write(s)
print('ok')
