"""AI Hack Guy reel engine: word timing, cues, subtitles, mouth level, audio mix, preview sheet and render.

A reel gives LINES = [[(hindi, roman), ...], ...] and one scene function per line. Without files/narrator.wav + files/words.json
it renders a music-only preview at the estimated pace; with them, everything follows the real voice."""
import json
import math
import os
import subprocess
import sys
import wave

import cairo
import numpy as np

import hackguy as hg
from hackguy import GOLD, INK, WHITE, clamp, sh, text
import lanes as ln

W, H, FPS, SR = 1080, 1920, 30, ln.SR
BASE = os.path.dirname(os.path.abspath(__file__))


class Reel:
    def __init__(self, name, lines, hot):
        self.name, self.lines, self.hot = name, lines, hot
        self.out = os.path.join(BASE, "output", name)
        self.files = os.path.join(self.out, "files")
        os.makedirs(self.files, exist_ok=True)
        self.narr, wj = os.path.join(self.files, "narrator.wav"), os.path.join(self.files, "words.json")
        self.voiced = os.path.exists(self.narr) and os.path.exists(wj)
        if self.voiced:
            with open(wj) as f:
                flat = json.load(f)
        else:
            flat, t = [], 0.05
            for row in lines:
                for hi, _ in row:
                    d = 0.13 + 0.036 * len(hi)
                    flat.append([t, t + d])
                    t += d + (0.2 if hi.endswith(",") else 0.0)
                t += 0.40
        assert len(flat) == sum(map(len, lines)), (len(flat), sum(map(len, lines)))
        self.tw, i = [], 0
        for row in lines:
            self.tw.append(flat[i:i + len(row)])
            i += len(row)
        self.start = [0.0] + [w[0][0] - 0.10 for w in self.tw[1:]]
        self.dur = round((self.tw[-1][-1][1] + 1.15) * FPS) / FPS
        self.env, self.first, self.scenes, self.sfx = None, None, [], []

    def cue(self, line, word, nth=0):
        k = [i for i, w in enumerate(self.lines[line]) if w[1].strip(",.") == word][nth]
        return self.tw[line][k][0]

    def loud(self, t):
        """Mouth opening: the real voice level, or a stand-in before the voice exists."""
        if self.voiced:
            if self.env is None:
                with wave.open(self.narr) as w:
                    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
                    n = w.getframerate() // FPS
                e = np.sqrt(np.mean(a[:len(a) // n * n].reshape(-1, n) ** 2, 1))
                self.env = np.clip(e / np.percentile(e, 92), 0, 1)
            i = int(t * FPS)
            return float(self.env[i]) if 0 <= i < len(self.env) else 0.0
        if any(a <= t <= b for row in self.tw for a, b in row):
            return 0.15 + 0.85 * abs(math.sin(t * 13)) * (0.6 + 0.4 * math.sin(t * 5.1))
        return 0.0

    @staticmethod
    def groups(row):
        """Up to 4 words, break at a comma, no single word left alone."""
        out, g = [], []
        for k, (_, ro) in enumerate(row):
            g.append(k)
            if len(g) == 4 or ro.endswith(",") or k == len(row) - 1:
                if len(g) == 1 and out:
                    out[-1] += g
                else:
                    out.append(g)
                g = []
        return out

    def subtitles(self, ctx, t):
        for row, tw in zip(self.lines, self.tw):
            gs = self.groups(row)
            for i, g in enumerate(gs):
                a = tw[g[0]][0] - 0.05
                b = tw[gs[i + 1][0]][0] - 0.05 if i + 1 < len(gs) else tw[g[-1]][1] + 0.32
                if not a <= t < b:
                    continue
                ws, size = [row[k][1].rstrip(",.") for k in g], 94
                while True:
                    tot = sum(ln.text_w(ctx, w, size) for w in ws) + 36 * (len(ws) - 1)
                    if tot <= 840:
                        break
                    size -= 2
                x = 520 - tot / 2
                sh.soft(ctx, 520, 1440, tot * 0.72, 110, (0, 0, 0.05), 0.75)
                for k, w in zip(g, ws):
                    ww = ln.text_w(ctx, w, size)
                    on = t >= tw[k][0] - 0.03
                    p = 1 + 0.14 * (1 - clamp((t - tw[k][0]) / 0.14)) if on else 1
                    text(ctx, w, x + ww / 2, 1440, size * p, (GOLD if w in self.hot else WHITE) if on else (0.80, 0.82, 0.90), INK, 17)
                    x += ww + 36
                return

    def draw(self, ctx, t):
        k = max(i for i, s in enumerate(self.start) if t >= s)
        ctx.save()
        self.scenes[k](ctx, t)
        ctx.restore()
        dt = t - self.start[k]
        if k and dt < 0.12:
            ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - dt / 0.12))
            ctx.paint()
        self.subtitles(ctx, t)
        lt = self.dur - 0.35
        if t >= lt:                                            # fade into frame 0
            if self.first is None:
                self.first = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
                self.scenes[0](cairo.Context(self.first), 0.0)
            ctx.set_source_surface(self.first, 0, 0)
            ctx.paint_with_alpha(clamp((t - lt) / 0.31))

    def audio(self, path, style, beat_no):
        """self.sfx = [(kind, time)], kind: ding / pop / thud / whoosh / cash."""
        from beats import music_bed
        tone, noise = ln.tone, ln.noise
        n = int(SR * self.dur)
        out = np.zeros(n)

        def put(sig, at, vol=1.0):
            i = int(at * SR)
            j = min(n, i + len(sig))
            if 0 <= i < n:
                out[i:j] += sig[:j - i] * vol

        if style:                                              # None = no music (added later in Instagram)
            put(music_bed(self.dur, style=style, beat_no=beat_no, seed=beat_no), 0, 0.20 if self.voiced else 0.45)
        v = 0.45 if self.voiced else 0.9
        for kind, at in self.sfx + [("whoosh", s - 0.22) for s in self.start[1:]]:
            if kind == "ding":
                put(tone([1046, 1568], 0.4, 8, 0.32), at, v)
            elif kind == "pop":
                put(tone([520, 780], 0.14, 22, 0.32), at, v)
            elif kind == "thud":
                put(tone([95, 140], 0.3, 12, 0.6), at, v)
                put(noise(0.08, 4, 3) * 0.6, at, v)
            elif kind == "cash":
                for j, f in enumerate((1318, 1760, 2093)):
                    put(tone([f], 0.5, 7, 0.28), at + 0.06 * j, v)
            else:
                sig = noise(0.25, 3, int(at * 10) % 97)
                put(sig * np.linspace(0, 1, len(sig)) ** 2, at, 0.25 * v)
        if self.voiced:
            with wave.open(self.narr) as w:
                assert w.getframerate() == SR and w.getnchannels() == 1
                a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
            put(a / (np.max(np.abs(a)) + 1e-9), 0, 1.0)
        out = np.tanh(out / (np.max(np.abs(out)) + 1e-9) * 1.4)
        ln._lane_finish(out, path)

    def main(self, stills, style, beat_no):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(surf)
        if "--preview" in sys.argv:
            cols = (len(stills) + 1) // 2
            sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 432 * cols, 768 * 2)
            sc = cairo.Context(sheet)
            for i, t in enumerate(stills):
                self.draw(ctx, t)
                sc.save()
                sc.translate(432 * (i % cols), 768 * (i // cols))
                sc.scale(0.4, 0.4)
                sc.set_source_surface(surf, 0, 0)
                sc.get_source().set_filter(cairo.FILTER_BEST)
                sc.paint()
                sc.restore()
            sheet.write_to_png(os.path.join(self.out, "sheet.png"))
            print("DUR", self.dur, "starts", [round(s, 2) for s in self.start])
            return
        wav = os.path.join(self.out, "audio.wav")
        self.audio(wav, style, beat_no)
        mp4 = os.path.join(self.out, self.name + ("" if self.voiced else "_preview") + ".mp4")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                              "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-2:LRA=9", "-ar", "48000",
                              "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
        for f in range(round(self.dur * FPS)):
            self.draw(ctx, f / FPS)
            surf.flush()
            p.stdin.write(bytes(surf.get_data()))
        p.stdin.close()
        p.wait()
        self.draw(ctx, 0.0)
        surf.write_to_png(os.path.join(self.out, "cover.png"))
        print("done:", mp4, self.dur)
