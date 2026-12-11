"""Remove the printed 'SOARFLY' wordmark (light text on the dark belt / deck) inside per-clip regions.

Per frame, inside the clip's ROI polygon(s):
  text  = white top-hat of V (kernel K, larger than a letter stroke) > TH, low saturation
  minus = big bright blobs (white shoes) and anything near saturated colour (neon shoes + socks, skin, LEDs), dilated
  minus = KEEP boxes (console display)
  mask dilated, filled with cv2.inpaint (Telea).
Usage: debrand2.py clip_in.mp4 clip_out.mp4 CONFIG_NAME [--preview t1,t2 prefix]
"""
import sys, subprocess
import numpy as np, cv2
from scipy import ndimage as ndi

HOOK_ROI = [[(505, 1375), (925, 1385), (720, 1790), (470, 1790), (420, 1700), (250, 1660)]]
CFG = {
    "x1_hook":   dict(roi=HOOK_ROI, K=41, TH=28, SATD=21),
    "x8_harga":  dict(roi=HOOK_ROI, K=41, TH=28, SATD=21),
    "x9_cta":    dict(roi=HOOK_ROI, K=41, TH=28, SATD=21),
    "x2_kalori": dict(roi=[[(0, 900), (480, 150), (1000, 150), (640, 1440), (430, 1700), (0, 1700)]], K=61, TH=30, BIG=20000),
    "x3_jarak":  dict(roi=[[(0, 1235), (690, 1235), (720, 1920), (0, 1920)], [(0, 975), (80, 975), (80, 1095), (0, 1095)]], K=121, TH=30, BIG=10**9),
    "x4_tips":   dict(roi=[[(90, 300), (720, 300), (1010, 1400), (960, 1495), (700, 1495), (680, 1450), (250, 1450)]], K=61, TH=30, BIG=9000, VMIN=185, EXD=25, OPEN=45),
    "x5_lipat":  dict(roi=[[(560, 1330), (930, 1390), (790, 1780), (440, 1730)]], K=41, TH=28, keep=[(370, 1620, 460, 1690)]),
    "x7_remote": [dict(roi=[[(600, 1330), (1080, 1330), (1080, 1720), (600, 1720)]], K=151, TH=18, VMIN=130, SATD=1, BIG=10**9, HUE=(85, 130), FILL="deck"),
                  dict(roi=[[(0, 200), (330, 200), (330, 620), (0, 620)]], K=121, TH=40, VMIN=110, BIG=10**9),
                  dict(roi=[[(230, 280), (1020, 280), (1020, 1520), (230, 1520)]], K=121, TH=40, VMIN=150, BIG=10**9, t0=99)],
}
DIL, RAD, MIN_AREA, BIG = 7, 9, 12, 6000


def build_roi(shape, cfg):
    m = np.zeros(shape[:2], np.uint8)
    for poly in cfg["roi"]:
        cv2.fillPoly(m, [np.array(poly, np.int32)], 255)
    for x0, y0, x1, y1 in cfg.get("keep", []):
        m[y0:y1, x0:x1] = 0
    return m > 0


def text_mask(f, cfg, roi):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    V = hsv[..., 2]; S = hsv[..., 1]
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (cfg["K"], cfg["K"]))
    th = cv2.morphologyEx(V, cv2.MORPH_TOPHAT, k)
    if cfg.get("DECK"):  # only light pixels enclosed by dark grey deck
        deck = ((V < 115) & (S < 60)).astype(np.uint8)
        enc = cv2.morphologyEx(deck, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (cfg["DECK"],) * 2))
        roi = roi & (enc > 0) & (deck == 0)
    if cfg.get("HUE"):  # bluish-grey print only (skin is warm)
        H = hsv[..., 0]; hb = ((H >= cfg["HUE"][0]) & (H <= cfg["HUE"][1])).astype(np.uint8)
        roi = roi & (cv2.erode(hb, np.ones((5, 5), np.uint8)) > 0)
    cand = (th > cfg["TH"]) & (S < 70) & (V > cfg.get("VMIN", 0)) & roi
    # exclusions: big white blobs (white shoes) and saturated colour (neon shoes, skin, LEDs) + their neighbourhood
    bright = ((V > 165) & (S < 60)).astype(np.uint8)
    if cfg.get("OPEN"):  # keep only thick bright shapes (shoes), letter strokes vanish
        bright = cv2.morphologyEx(bright, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (cfg["OPEN"],) * 2))
    lab, n = ndi.label(bright)
    excl = np.zeros(V.shape, np.uint8)
    if n:
        area = ndi.sum(bright, lab, np.arange(1, n + 1))
        big = np.zeros(n + 1, bool); big[1:] = area > cfg.get("BIG", BIG)
        excl |= (big[lab]).astype(np.uint8)
    e = cfg.get("EXD", 41); excl = cv2.dilate(excl, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (e, e)))
    sat = ((S > 110) & (V > 90)).astype(np.uint8)
    d = cfg.get("SATD", 61); sat = cv2.dilate(sat, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d)))
    cand &= ~((excl > 0) | (sat > 0))
    lab, n = ndi.label(cand)
    if n == 0:
        return np.zeros(V.shape, np.uint8)
    area = ndi.sum(cand, lab, np.arange(1, n + 1))
    keep = np.zeros(n + 1, bool); keep[1:] = area >= MIN_AREA
    m = keep[lab].astype(np.uint8) * 255
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * DIL + 1, 2 * DIL + 1)))


def deck_fill(f, m):
    """Fill mask with a normalized-convolution blur of nearby dark bluish deck pixels only (keeps skin colour out)."""
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    src = ((hsv[..., 0] >= 85) & (hsv[..., 0] <= 130) & (hsv[..., 2] < 135) & (m == 0)).astype(np.float32)
    ff = f.astype(np.float32)
    num = cv2.GaussianBlur(ff * src[..., None], (0, 0), 18); den = cv2.GaussianBlur(src, (0, 0), 18)[..., None]
    fill = num / np.maximum(den, 1e-4)
    a = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 4)[..., None]
    ok = (den > 1e-3).astype(np.float32)
    a = a * ok
    return np.clip(ff * (1 - a) + fill * a, 0, 255).astype(np.uint8)


def clean(f, cfgs, rois, t=0.0):
    M = np.zeros(f.shape[:2], np.uint8)
    for cfg, roi in zip(cfgs, rois):
        if t < cfg.get("t0", -1):
            continue
        m = text_mask(f, cfg, roi)
        if m.any():
            f = deck_fill(f, m) if cfg.get("FILL") == "deck" else cv2.inpaint(f, m, RAD, cv2.INPAINT_TELEA); M |= m
    return f, M


def main():
    src, out, name = sys.argv[1], sys.argv[2], sys.argv[3]
    cfg = CFG[name]
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS); W = int(cap.get(3)); H = int(cap.get(4))
    cfg = cfg if isinstance(cfg, list) else [cfg]
    roi = [build_roi((H, W), c) for c in cfg]
    if len(sys.argv) > 4 and sys.argv[4] == "--preview":
        for t in [float(x) for x in sys.argv[5].split(",")]:
            cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
            if not ok:
                continue
            c, m = clean(f, cfg, roi, t)
            ov = f.copy(); ov[m > 0] = (0, 0, 255)
            cnt, _ = cv2.findContours(np.any(roi, 0).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            cv2.drawContours(ov, cnt, -1, (0, 255, 255), 3)
            row = np.hstack([cv2.resize(x, (W // 2, H // 2)) for x in (f, ov, c)])
            cv2.imwrite(f"{out}_{t}.jpg", row, [cv2.IMWRITE_JPEG_QUALITY, 85])
        return
    tmp = out + ".v.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}",
                            "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-g", "30", "-pix_fmt", "yuv420p", tmp],
                           stdin=subprocess.PIPE)
    k = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        c, _ = clean(f, cfg, roi, k / fps)
        enc.stdin.write(np.ascontiguousarray(c).tobytes()); k += 1
    enc.stdin.close(); enc.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", src, "-map", "0:v", "-map", "1:a", "-c", "copy",
                    "-movflags", "+faststart", out], check=True)
    subprocess.run(["rm", "-f", tmp])
    print(name, k, "frames ->", out)


if __name__ == "__main__":
    main()
