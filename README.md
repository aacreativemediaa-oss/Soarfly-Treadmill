# Soarfly-Treadmill
## Video: 15 Minit Briskwalk (Format B — tanpa VO)

- `project/` — komposisi Hyperframes (`index.html`, font, SFX disintesis sendiri)
- `scripts/gen_index.py` — jana `project/index.html` (masa babak, data kalori, SFX)
- `scripts/prep_clips.py` — potong 9 klip dari footage Drive + selaras audio ke −57 LUFS
- `scripts/gen_sfx.py` — sintesis sound effect (whoosh, pop, tick, impact, ding, cha-ching, riser)
- `preview/` — contoh gambar (satu frame setiap babak) sebelum render

Bina semula: muat turun footage (ID dalam `scripts/footage_ids.txt`) ke `footage/`, kemudian
`python3 scripts/prep_clips.py footage project/assets/clips && python3 scripts/gen_index.py project/index.html`
dan `cd project && npx hyperframes render -f 60 --crf 14 -o ../final/<nama>.mp4`.
