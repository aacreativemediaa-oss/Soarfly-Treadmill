import subprocess, re, sys, os
FOOT = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
# name, source, start, dur, reverse
CLIPS = [
 ("z1_hook",   "video_20260908_185941", 0.3, 4.0, False),
 ("z2_beza",   "video_20260908_185419", 0.5, 10.0, False),
 ("z3_kasut",  "video_20260908_185312", 0.0, 6.0, False),
 ("z4_tips",   "video_20260908_185941", 13.8, 5.0, False),
 ("z5_tv",     "video_20260908_190344", 0.0, 4.0, False),
 ("z6_remote", "video_20260908_185124", 8.3, 3.5, False),
 ("z7_senyap", "video_20260908_184343", 17.0, 4.0, False),
 ("z8_harga",  "video_20260908_190451", 7.0, 3.5, False),
 ("z9_cta",    "video_20260908_184343", 0.0, 4.0, False),
]
TARGET = -57.0
def lufs(path):
    r = subprocess.run(["ffmpeg","-nostats","-i",path,"-map","0:a","-af","ebur128","-f","null","-"],capture_output=True,text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None
for name, src, ss, dur, rev in CLIPS:
    raw = f"{OUT}/{name}_raw.mp4"; fin = f"{OUT}/{name}.mp4"
    vf = "fps=60,format=yuv420p" + (",reverse" if rev else "")
    af = "areverse" if rev else "anull"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-t",str(dur),"-i",f"{FOOT}/{src}.mp4",
        "-vf",vf,"-af",af,"-c:v","libx264","-crf","12","-preset","medium","-g","30",
        "-c:a","pcm_s16le","-ar","48000","-ac","2",raw.replace(".mp4",".mov")],check=True)
    raw = raw.replace(".mp4",".mov")
    L = lufs(raw)
    gain = 0.0 if L is None or L < -70 else max(min(TARGET - L, 12.0), -60.0)
    subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-c:v","copy","-af",f"volume={gain}dB",
        "-c:a","aac","-b:a","192k","-movflags","+faststart",fin],check=True)
    for _ in range(4):
      L2 = lufs(fin)
      if L2 is not None and abs(L2 - TARGET) > 0.7 and gain < 12:
        gain = max(min(gain + (TARGET - L2), 12.0), -60.0)
        subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-c:v","copy","-af",f"volume={gain}dB",
            "-c:a","aac","-b:a","192k","-movflags","+faststart",fin],check=True)
      else:
        break
    os.remove(raw)
    print(f"{name}: src {src} @{ss}s {dur}s rev={rev} measured {L} LUFS gain {gain:+.1f} dB -> {lufs(fin)} LUFS")
