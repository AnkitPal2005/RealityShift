"""AI Hack Guy reel 01 - "Ye ladka asli nahi hai": the boy is code, one line changes him; DM me REEL.

Usage:  python reels/code_boy_01.py --preview     stills sheet
        python reels/code_boy_01.py               full reel (music only until files/narrator.wav + files/words.json exist)
words.json = [[start, end], ...] one pair per spoken word below.
"""
import json
import math
import os
import subprocess
import sys
import wave

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
import hackguy as hg  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, ease_out_back, guy, rrect, sh, text, typed  # noqa: E402
import lanes as ln  # noqa: E402

NAME = "code_boy_01"
OUT = os.path.join(_BASE, "output", NAME)
FILES = os.path.join(OUT, "files")
os.makedirs(FILES, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, ln.SR
ROOT = os.path.dirname(_BASE)
CLIPS = [(os.path.join(ROOT, "SanatanKatha/output/shorts/krishna_karna_sona_short.mp4"), 16.4),
         (os.path.join(ROOT, "BrainBlitz/output/train_switch_01/train_switch_01.mp4"), 7.8),
         (os.path.join(ROOT, "RealityShift/output/shorts/meghdoot_1984_short.mp4"), 12.4)]

# (hindi, roman) word by word; one list = one spoken line
LINES = [
    [("ये", "YE"), ("लड़का", "LADKA"), ("असली", "ASLI"), ("नहीं", "NAHI"), ("है,", "HAI,"), ("इसे", "ISE"), ("ए आई", "AI"), ("ने", "NE"), ("कोड", "CODE"), ("लिखकर", "LIKHKAR"), ("बनाया", "BANAYA"), ("है।", "HAI.")],
    [("मैंने", "MAINE"), ("एक", "EK"), ("लाइन", "LINE"), ("बदली,", "BADLI,"), ("तो", "TO"), ("इसकी", "ISKI"), ("हुडी", "HOODIE"), ("का", "KA"), ("रंग", "RANG"), ("बदल", "BADAL"), ("गया।", "GAYA.")],
    [("दूसरी", "DOOSRI"), ("लाइन", "LINE"), ("बदली,", "BADLI,"), ("तो", "TO"), ("ये", "YE"), ("सीधा", "SEEDHA"), ("चाँद", "CHAAND"), ("पर", "PAR"), ("पहुंच", "PAHUNCH"), ("गया।", "GAYA.")],
    [("फिर", "PHIR"), ("मैंने", "MAINE"), ("आवाज", "AAWAZ"), ("डाली,", "DAALI,"), ("तो", "TO"), ("ये", "YE"), ("लड़का", "LADKA"), ("खुद", "KHUD"), ("बोलने", "BOLNE"), ("लगा।", "LAGA.")],
    [("मैं", "MAIN"), ("ऐसे", "AISE"), ("ही", "HI"), ("कहानी", "KAHANI"), ("और", "AUR"), ("पहेली", "PAHELI"), ("की", "KI"), ("पूरी", "POORI"), ("रील", "REEL"), ("बना", "BANA"), ("देता", "DETA"), ("हूँ।", "HOON.")],
    [("आपको", "AAPKO"), ("भी", "BHI"), ("ऐसी", "AISI"), ("रील", "REEL"), ("चाहिए,", "CHAHIYE,"), ("तो", "TO"), ("मुझे", "MUJHE"), ("रील", "REEL"), ("लिखकर", "LIKHKAR"), ("डी एम", "DM"), ("करो।", "KARO.")],
]
HOT = {"ASLI", "CODE", "AI", "LINE", "RANG", "HOODIE", "CHAAND", "AAWAZ", "BOLNE", "KAHANI", "PAHELI", "REEL", "DM"}
WJ, NARR = os.path.join(FILES, "words.json"), os.path.join(FILES, "narrator.wav")
VOICED = os.path.exists(WJ) and os.path.exists(NARR)


def timing():
    if VOICED:
        with open(WJ) as f:
            flat = json.load(f)
    else:                                                      # estimate at the natural pace
        flat, t = [], 0.12
        for row in LINES:
            for hi, _ in row:
                d = 0.16 + 0.042 * len(hi)
                flat.append([t, t + d])
                t += d + (0.16 if hi.endswith(",") else 0.0)
            t += 0.42
    out, i = [], 0
    for row in LINES:
        out.append(flat[i:i + len(row)])
        i += len(row)
    return out


TW = timing()
START = [0.0] + [w[0][0] - 0.10 for w in TW[1:]]
DUR = round((TW[-1][-1][1] + 1.15) * FPS) / FPS
LOOP_T = DUR - 0.35


def cue(line, word, nth=0):
    k = [i for i, w in enumerate(LINES[line]) if w[1].strip(",.") == word][nth]
    return TW[line][k][0]


C_RED, C_GREEN, C_ORANGE = cue(1, "RANG"), cue(1, "BADAL") + 0.05, cue(1, "GAYA") + 0.12
C_MOON, C_VOICE = cue(2, "CHAAND"), cue(3, "DAALI") + 0.1
_ENV = []


def loud(t):
    """Mouth opening: the real voice level, or a stand-in before the voice exists."""
    if VOICED:
        if not _ENV:
            with wave.open(NARR) as w:
                a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
                n = w.getframerate() // FPS
            e = np.sqrt(np.mean(a[:len(a) // n * n].reshape(-1, n) ** 2, 1))
            _ENV.append(np.clip(e / np.percentile(e, 92), 0, 1))
        i = int(t * FPS)
        return float(_ENV[0][i]) if 0 <= i < len(_ENV[0]) else 0.0
    if any(a <= t <= b for row in TW for a, b in row):
        return 0.15 + 0.85 * abs(math.sin(t * 13)) * (0.6 + 0.4 * math.sin(t * 5.1))
    return 0.0


def zoom(ctx, z, cx=540, cy=800):
    ctx.translate(cx, cy)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def ripple(ctx, t, at, x, y, under, over, d=0.35, r1=1500):
    """over spreads out of (x, y) from time at."""
    if t < at + d:
        under()
    if t >= at:
        r = r1 * ease(clamp((t - at) / d))
        ctx.save()
        if t < at + d:
            ctx.new_path()
            ctx.arc(x, y, r, 0, math.tau)
            ctx.clip()
        over()
        ctx.restore()
        if t < at + d:
            ctx.new_path()
            ctx.arc(x, y, r, 0, math.tau)
            ctx.set_source_rgba(1, 1, 1, 0.9)
            ctx.set_line_width(14)
            ctx.stroke()


# ---------------------------------------------------------------- scenes
def s_hook(ctx, t):
    c = cue(0, "CODE")
    z = 1.06 - 0.06 * ease(clamp(t / 1.2)) + 0.07 * ease(clamp((t - c) / 1.2))
    x = 480 + 680 * ease(clamp((t - 0.35) / 0.7)) if t < c - 0.2 else 1160 - 1320 * ease(clamp((t - c + 0.2) / 0.75))
    waving = t < c - 0.1
    look = (clamp((x - 480) / 400, -1, 1) if t > c - 0.2 else 0, 0)

    def who(wire):
        hg.WIRE[0] = wire
        guy(ctx, 480, 820, 1.46, t, "blue", "down", "wave", "happy" if waving else "wow", 0, look, legs=True, swing=1.0 if waving else 0.15)
        hg.WIRE[0] = False
    ctx.save()
    zoom(ctx, z)
    hg.place(ctx, "room")
    sh.soft(ctx, 540, 900, 640, 800, (0.6, 0.4, 1), 0.22)
    if x > 0:
        who(False)
        hg.desk(ctx)
    if x < W:
        ctx.save()
        ctx.rectangle(x, -100, 1400, H + 300)
        ctx.clip()
        hg.blueprint(ctx, t)
        who(True)
        ctx.restore()
        sh.soft(ctx, x, 900, 70, 1300, CYAN, 0.8)
        ctx.rectangle(x - 4, -100, 8, H + 300)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()
    ctx.restore()
    if t < 3.0:
        a = 1 - clamp((t - 2.7) / 0.3)
        sh.soft(ctx, 540, 350, 620, 190, (0, 0, 0.06), 0.75 * a)
        text(ctx, "YE LADKA", 540, 300, 104, WHITE, INK, 18, alpha=a)
        text(ctx, "ASLI NAHI HAI!", 540, 420, 128, GOLD, INK, 20, alpha=a)


def rows(t):
    hood = "orange" if t >= C_ORANGE else "green" if t >= C_GREEN else typed("blue", "red", t, C_RED)
    return [("hoodie", hood), ("place", typed("room", "moon", t, C_MOON)), ("voice", typed("off", "on", t, C_VOICE))]


def s_color(ctx, t):
    at, cols = [C_RED, C_GREEN, C_ORANGE], ["blue", "red", "green", "orange"]
    k = sum(t >= a for a in at)
    z = 1 + 0.03 * (t - START[1]) / 3 + (0.07 * (1 - clamp((t - at[k - 1]) / 0.25)) if k else 0)
    ctx.save()
    zoom(ctx, z, 540, 1000)
    hg.place(ctx, "room")
    sh.soft(ctx, 540, 1000, 600, 700, hg.HOODIE[cols[k]], 0.30)

    def g(c):
        return lambda: guy(ctx, 540, 830, 1.08, t, c, "show" if k else "down", "show" if k else "point", "wow" if k else "happy", 0, (0, 1) if k else (0.3, -1), tilt=0 if k else 0.05, legs=True)
    if k:
        ripple(ctx, t, at[k - 1], 540, 1230, g(cols[k - 1]), g(cols[k]), 0.22, 900)
    else:
        g("blue")()
    hg.desk(ctx)
    ctx.restore()
    hg.editor(ctx, rows(t)[:2], t, 0, flash=1 - clamp((t - at[k - 1]) / 0.4) if k else 0)


def s_moon(ctx, t):
    def room():
        hg.place(ctx, "room")
        guy(ctx, 540, 890, 1.12, t, "orange", "down", "point", "happy", 0, (0.3, -1), tilt=0.05, legs=True)
        hg.desk(ctx)

    def moon():
        q = t - C_MOON
        ctx.save()
        zoom(ctx, 1.10 - 0.10 * ease(clamp(q / 1.4)), 540, 1100)
        hg.place(ctx, "moon")
        u = (q % 1.5) / 1.5
        h = 190 * 4 * u * (1 - u)
        sh.soft(ctx, 420, 1480, 170 - h * 0.35, 30, (0, 0, 0.1), 0.6)
        for k in range(8):                                     # moon dust on landing
            d = clamp(u / 0.35)
            sh.soft(ctx, 420 + (k - 3.5) * 46 * (0.6 + d), 1470 - 24 * d, 34 * (0.5 + d), 20 * (0.5 + d), (0.8, 0.8, 0.9), 0.5 * (1 - d))
        guy(ctx, 420, 870 - h, 0.60, t, "orange", "wave", "wave", "wow" if q < 0.9 else "happy", 0, (0.6, -0.2), helmet=True, legs=True, swing=0.6, kick=math.sin(math.pi * u), tilt=0.10 * math.sin(q * 3))
        ctx.restore()
    ripple(ctx, t, C_MOON, 540, 420, room, moon, 0.4, 1800)
    hg.editor(ctx, rows(t), t, 1, flash=1 - clamp((t - C_MOON) / 0.5) if t > C_MOON else 0)


def s_voice(ctx, t):
    talk_at = cue(3, "TO")
    live = t >= talk_at
    ctx.save()
    zoom(ctx, 1 + 0.08 * ease(clamp((t - talk_at) / 0.5)), 540, 900)
    hg.place(ctx, "moon")
    sh.soft(ctx, 540, 1000, 640, 700, CYAN, 0.22)
    if live:
        for s in (-1, 1):                                      # sound rings
            for k in range(3):
                u = (t * 1.6 + k / 3) % 1
                a0 = 0 if s > 0 else math.pi
                ctx.new_path()
                ctx.arc(520, 900, 210 + 280 * u, a0 - 0.42, a0 + 0.42)
                ctx.set_source_rgba(*CYAN, 0.85 * (1 - u))
                ctx.set_line_width(13)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.stroke()
    pose = "show" if live else "down"
    guy(ctx, 520, 900, 1.06, t, "orange", pose, pose, "happy" if live else "sus", loud(t) if live else 0, (0, 0) if live else (0, -0.9), tilt=0.04 * math.sin(t * 5) if live else 0, helmet=True, legs=True)
    ctx.restore()
    hg.editor(ctx, rows(t), t, 2, flash=1 - clamp((t - C_VOICE) / 0.5) if t > C_VOICE else 0)


_CL = {}


def clip(k, t):
    """Frames of our own finished Shorts, 12 fps, small."""
    d = os.path.join(FILES, f"clip{k}")
    if not os.path.isdir(d):
        os.makedirs(d)
        src, ss = CLIPS[k]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-i", src, "-t", "5", "-vf", "fps=12,scale=400:-2", os.path.join(d, "%03d.png")], check=True)
    i = min(len(os.listdir(d)), 1 + int(max(0, t) * 12))
    if (k, i) not in _CL:
        _CL[k, i] = cairo.ImageSurface.create_from_png(os.path.join(d, f"{i:03d}.png"))
    return _CL[k, i]


def phone(ctx, k, x, y, w, t, rot):
    h = w * 16 / 9
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    sh.soft(ctx, 14, 24, w * 0.75, h * 0.66, (0, 0, 0.06), 0.75)
    sh.box(ctx, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 42, (0.12, 0.12, 0.18), edge=3)
    rrect(ctx, -w / 2, -h / 2, w, h, 30)
    ctx.clip()
    s = clip(k, t)
    ctx.translate(-w / 2, -h / 2)
    ctx.scale(w / s.get_width(), h / s.get_height())
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint()
    ctx.restore()


A_KAH, A_PAH = cue(4, "KAHANI"), cue(4, "PAHELI")
PHONES = ((2, 840, 690, 300, 0.10, A_PAH + 0.45), (1, 240, 690, 300, -0.10, A_PAH), (0, 540, 640, 370, 0.0, A_KAH - 0.35))


def s_proof(ctx, t):
    hg.place(ctx, "room")
    sh.soft(ctx, 540, 700, 800, 900, (0, 0, 0.1), 0.6)
    for k, x, y, w, r, at in PHONES:
        if t >= at:
            q = ease_out_back(clamp((t - at) / 0.4))
            phone(ctx, k, x, y + (1 - q) * 1400 + 8 * math.sin(t * 2 + k), w, t - at, r)
    guy(ctx, 540, 1200, 0.92, t, "orange", "show", "show", "happy", loud(t), (0.3 * math.sin(t * 2), -0.7), tilt=0.03 * math.sin(t * 4), legs=True)
    hg.desk(ctx)


def bubble(ctx, x, y, w, h, col, q, s, size, ink):
    ctx.save()
    ctx.translate(x + w / 2, y + h / 2)
    ctx.scale(max(q, 0.01), max(q, 0.01))
    sh.box(ctx, -w / 2, -h / 2, w, h, 40, col, edge=0)
    text(ctx, s, 0, 0, size, ink)
    ctx.restore()


def s_dm(ctx, t):
    r, sent = cue(5, "REEL", 1), cue(5, "DM") + 0.02
    hg.place(ctx, "room")
    sh.soft(ctx, 540, 900, 700, 900, (0.6, 0.2, 0.9), 0.28)
    ctx.save()
    zoom(ctx, 1 + 0.06 * ease(clamp((t - r + 0.3) / 0.5)), 540, 1100)
    guy(ctx, 540, 1060, 1.12, t, "orange", "down", "point", "happy", loud(t), (0.1, -0.2 if t < r else -0.9), tilt=0.05, legs=True)
    hg.desk(ctx)
    ctx.restore()
    q = ease_out_back(clamp((t - START[5] - 0.15) / 0.4))
    ctx.save()
    ctx.translate(0, -860 * (1 - q))
    sh.soft(ctx, 510, 570, 560, 400, (0, 0, 0.05), 0.6)
    sh.box(ctx, 80, 250, 860, 560, 40, (0.97, 0.97, 1.0), edge=4)
    sh.orb(ctx, 156, 322, 42, 42, (0.55, 0.30, 0.95), edge=2)
    text(ctx, "</>", 156, 322, 36, WHITE)
    text(ctx, "AI HACK GUY", 220, 324, 58, INK, align="l")
    sh.line(ctx, [(96, 386), (500, 386), (924, 386)], 3, (0.80, 0.80, 0.88))
    if t >= sent:
        bubble(ctx, 620, 420, 280, 110, (0.48, 0.26, 0.96), ease_out_back(clamp((t - sent) / 0.25)), "REEL", 72, WHITE)
    if t >= sent + 0.45:
        bubble(ctx, 120, 555, 560, 110, (0.80, 0.82, 0.90), ease_out_back(clamp((t - sent - 0.45) / 0.25)), "CHALO BANATE HAIN!", 58, INK)
    rrect(ctx, 112, 700, 690, 82, 41)                          # input field
    ctx.set_source_rgb(0.86, 0.86, 0.93)
    ctx.fill()
    n = int(clamp((t - r + 0.05) / 0.35) * 4)
    if n and t < sent:
        text(ctx, "REEL"[:n], 150, 741, 60, INK, align="l")
    elif t < r:
        text(ctx, "MESSAGE...", 150, 741, 46, (0.55, 0.55, 0.66), align="l")
    pr = 1 - 0.2 * math.sin(math.pi * clamp((t - sent + 0.12) / 0.24))
    sh.orb(ctx, 864, 741, 44 * pr, 44 * pr, (0.48, 0.26, 0.96), edge=0)
    ctx.new_path()
    for p in ((848, 720), (888, 741), (848, 762), (856, 741)):
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()
    ctx.restore()


SCENES = [s_hook, s_color, s_moon, s_voice, s_proof, s_dm]


# ---------------------------------------------------------------- subtitles
def grouped(row):
    """Up to 4 words, break at a comma, no single word left alone."""
    out, g = [], []
    for k, (_, ro) in enumerate(row):
        g.append(k)
        if len(g) == 4 or ro.endswith(","):
            if len(g) == 1 and out:
                out[-1] += g
            else:
                out.append(g)
            g = []
    if g:
        if len(g) == 1 and out:
            out[-1] += g
        else:
            out.append(g)
    return out


def subtitles(ctx, t):
    for row, tw in zip(LINES, TW):
        gs = grouped(row)
        for i, g in enumerate(gs):
            a = tw[g[0]][0] - 0.05
            b = tw[gs[i + 1][0]][0] - 0.05 if i + 1 < len(gs) else tw[g[-1]][1] + 0.32
            if not a <= t < b:
                continue
            ws = [row[k][1].rstrip(",.") for k in g]
            size = 92
            while True:
                tot = sum(ln.text_w(ctx, w, size) for w in ws) + 36 * (len(ws) - 1)
                if tot <= 830:
                    break
                size -= 2
            x = 520 - tot / 2
            sh.soft(ctx, 520, 1440, tot * 0.72, 110, (0, 0, 0.05), 0.75)
            for k, w in zip(g, ws):
                ww = ln.text_w(ctx, w, size)
                on = t >= tw[k][0] - 0.03
                p = 1 + 0.14 * (1 - clamp((t - tw[k][0]) / 0.14)) if on else 1
                text(ctx, w, x + ww / 2, 1440, size * p, (GOLD if w in HOT else WHITE) if on else (0.74, 0.76, 0.86), INK, 16)
                x += ww + 36
            return


_FIRST = []


def draw(ctx, t):
    k = max(i for i, s in enumerate(START) if t >= s)
    ctx.save()
    SCENES[k](ctx, t)
    ctx.restore()
    dt = t - START[k]
    if k and dt < 0.12:                                        # light flick between shots
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - dt / 0.12))
        ctx.paint()
    subtitles(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            s_hook(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(clamp((t - LOOP_T) / (DUR - LOOP_T - 0.04)))


def audio(path):
    from beats import music_bed
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    out = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            out[i:j] += sig[:j - i] * vol

    put(music_bed(DUR, style="house", beat_no=60, seed=60), 0, 0.22 if VOICED else 0.45)
    v = 0.5 if VOICED else 1.0
    for s in START[1:]:
        sig = noise(0.25, 3, int(s * 10))
        put(sig * np.linspace(0, 1, len(sig)) ** 2, s - 0.22, 0.22 * v)
    for at in (C_RED, C_GREEN, C_ORANGE, C_MOON, C_VOICE):
        put(tone([880, 1320], 0.22, 14, 0.30), at, v)
    for at in (C_RED, C_MOON, C_VOICE):                        # keys
        for k in range(6):
            put(noise(0.02, 1, k) * 0.5, at - 0.72 + 0.11 * k, 0.5 * v)
    for p in PHONES:
        put(tone([520, 780], 0.14, 22, 0.30), p[5], v)
    put(tone([1046, 1568], 0.35, 9, 0.32), cue(5, "DM") + 0.02, v)
    put(tone([784, 1175], 0.35, 9, 0.28), cue(5, "DM") + 0.47, v)
    if VOICED:
        with wave.open(NARR) as w:
            assert w.getframerate() == SR and w.getnchannels() == 1
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
        put(a / (np.max(np.abs(a)) + 1e-9), 0, 1.0)
    out = np.tanh(out / (np.max(np.abs(out)) + 1e-9) * 1.4)
    ln._lane_finish(out, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    if "--preview" in sys.argv:
        ts = [0.0, 1.6, cue(0, "BANAYA"), cue(1, "BADLI"), cue(1, "BADAL"), C_MOON + 1.1, cue(3, "MAINE"), cue(3, "BOLNE") + 0.1, cue(4, "REEL") + 0.2, cue(5, "DM") + 0.9]
        sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 432 * 5, 768 * 2)
        sc = cairo.Context(sheet)
        for i, t in enumerate(ts):
            draw(ctx, t)
            sc.save()
            sc.translate(432 * (i % 5), 768 * (i // 5))
            sc.scale(0.4, 0.4)
            sc.set_source_surface(surf, 0, 0)
            sc.get_source().set_filter(cairo.FILTER_BEST)
            sc.paint()
            sc.restore()
        sheet.write_to_png(os.path.join(OUT, "sheet.png"))
        print("DUR", DUR, "starts", [round(s, 2) for s in START])
        return
    wav = os.path.join(OUT, "audio.wav")
    audio(wav)
    mp4 = os.path.join(OUT, NAME + ("" if VOICED else "_preview") + ".mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-af", "volume=-1dB" if VOICED else "volume=-3.2dB", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for f in range(round(DUR * FPS)):
        draw(ctx, f / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    draw(ctx, 0.0)
    surf.write_to_png(os.path.join(OUT, "cover.png"))
    print("done:", mp4, DUR)


if __name__ == "__main__":
    main()
