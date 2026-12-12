s = open('scripts/gen_pace4.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
def block(a, b, new):
    global s
    assert s.count(a) == 1
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + s[j:]
rep('DUR = 46.18', 'DUR = 41.90')
rep('FIRST_CUT = 7.60', 'FIRST_CUT = 5.68')
rep('SUB_AT = 4.48      # VO "tapi tak ada masa nak pergi taman"', 'SUB_AT = 3.00      # VO "sebab raya pun nak dekat"')
rep('PMAX_AT = 31.46', 'PMAX_AT = 29.66')
rep('MARKER_AT = 30.70', 'MARKER_AT = 29.00')
block('HOOK_DY = ', 'HOOK_DY_END', '')  if 'HOOK_DY_END' in s else None
import re
s = re.sub(r'^HOOK_DY = .*$', 'HOOK_DY = -200     # first shot: presenter\'s face sits at y<160 (top edge); hook block sits on the shirt below the chin', s, count=1, flags=re.M)
block('PILLS = [', 'SLOT_Y = [', '''PILLS = [
    (6.16, 9.96, 0, "red", "TAKDE MASA KE TAMAN / GYM", "cross"),
    (8.80, 9.96, 1, "white", "ALASAN TAK BOLEH PAKAI!", None),
    (10.78, 12.38, 0, "green", "BRISKWALK KAT RUMAH JE", "check"),
    (13.34, 14.38, 0, "green", "SAIZ KOMPAK", "check"),
    (15.02, 18.88, 0, "green", "SENANG ALIH MANA-MANA", "check"),
    (16.52, 18.88, 1, "green", "ANGKAT SEORANG PUN BOLEH", "check"),
    (18.10, 18.88, 2, "green", "RINGAN SANGAT", "check"),
    (19.42, 24.76, 0, "white", "DUDUK APARTMENT?", None),
    (21.48, 24.76, 1, "green", "MOTOR SENYAP", "check"),
    (23.86, 24.76, 2, "green", "JIRAN BAWAH TAK DENGAR", "check"),
    (25.16, 27.90, 0, "green", "SIAP ADA REMOTE", "check"),
    (26.52, 27.90, 1, "green", "SENANG KAWAL SPEED", "check"),
    (35.36, 37.64, 0, "yellow", "HUJUNG TAHUN MURAH GILA", None),
    (36.50, 37.64, 1, "red", "RUGI TAK GRAB!", None),
    (38.04, DUR, 0, "red", "SEBELUM HARGA NAIK", None),
    (39.54, DUR, 1, "yellow", "CHECKOUT DI BEG KUNING", "down"),
]
''')
rep('SLOT_Y_LOW = [640, 712, 784]', 'SLOT_Y_LOW = [660, 732, 804]')
rep('LOW_RANGES = []', 'LOW_RANGES = [(5.68, 10.03)]  # running-track shot: face at y~460-620')
rep('INFO_START, INFO_END = 29.20, 37.78', 'INFO_START, INFO_END = 27.90, 34.60')
rep('GREEN, 33.32)', 'GREEN, 31.58)')
rep('YELLOW, 34.62)', 'YELLOW, 32.66)')
rep('PINK, 36.04)', 'PINK, 33.76)')
rep('<div id="chip">AZAM TAHUN BARU 2027?</div>', '<div id="chip">AZAM TAHUN BARU 2027</div>')
rep('<div class="l1">NAK START BRISKWALK?</div><div class="l2">TAPI TAK ADA MASA?</div>',
    '<div class="l1">KENA START BRISKWALK</div><div class="l2">ATAU JOGGING!</div>')
rep('<div id="sub-tx">TAK SEMPAT KE TAMAN / GYM</div>', '<div id="sub-tx">RAYA LAGI 2-3 BULAN JE!</div>')
rep('sub-headline lands when VO says "tapi tak ada masa"', 'sub-headline lands when VO says "sebab raya"')
open('scripts/gen_pace5.py', 'w').write(s)
print('ok')
