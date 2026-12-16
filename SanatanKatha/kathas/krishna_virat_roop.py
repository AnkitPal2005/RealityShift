"""Arjun Ne Krishna Ka Asli Roop Maanga (~24 s, 6 scenes / 12 shots, loop). Story-first rewrite, 16 Dec 2026.

  1. maang - the Virat Roop towers over tiny Arjun -> close-up: Arjun's terrified face
  2. divya - Krishna's hand sends light into Arjun's eyes -> a thousand suns open over Kurukshetra
  3. mukh  - the blazing face, armies streaming in -> inside the mouth's fire: Bhishma and Karna
  4. kaun  - Arjun on his knees, shaking -> over his shoulder: "who are you"
  5. kaal  - the wheel of time turns -> the whole army crumbles into ash
  6. kanha - close-up: tears, folded hands -> moonlit Kanha with the flute; loop
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back, rnd  # noqa: F401
from core.hook_text import hook_text
from core import murti as m
import core.devta as dv
from core.devta import ell, gem, group, ink, smooth  # noqa: F401
from core.kurukshetra import dust, kurukshetra
from core.murti import GOLD_L, mix, soft

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.ghatotkach_akshauhini import soldier
from longform.mahabharat_3_shrap import _grad_poly

TOPIC = "ARJUN NE KRISHNA KA ASLI ROOP MAANGA VIRAT ROOP DARSHAN"
OUTPUTS = {"edge": "krishna_virat_roop_short.mp4", "files": "krishna_virat_roop_short.mp4"}
FULL_BLEED = True          # the battlefield runs down to the bottom edge
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura (user, 16 Dec 2026)
MUSIC_BPM = 72
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6            # keep the booms soft under the sweet tune
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Bhagavad Gita 11.3-11.4 (Arjuna asks to see the divine form) and 11.8 (Shri Krishna gives him divine eyes).",
    "Bhagavad Gita 11.12 (splendour of a thousand suns), 11.26-11.27 (Bhishma, Drona, Karna enter the mouths).",
    "Bhagavad Gita 11.31 (Arjuna asks: who are you?) and 11.32 ('I am Time'; even without you they will not survive).",
    "Bhagavad Gita 11.45-11.50 (Arjuna begs for the familiar gentle form, and Shri Krishna returns to it).",
]

SPEC = [
    {
        "key": "maang", "text": "",
        "visual": "The Virat Roop towers over tiny Arjun; cut to Arjun's terrified face",
        "vo": [("build", [("अर्जुन ने कृष्ण का", "ARJUN NE KRISHNA KA"), ("असली रूप मांगा,", "ASLI ROOP MAANGA,"),
                          ("और देखते ही कांप गया।", "AUR DEKHTE HI KAANP GAYA.")], 0.04)],
    },
    {
        "key": "divya", "text": "",
        "visual": "Light from Shri Krishna's hand enters Arjun's eyes; a thousand suns open over the battlefield",
        "vo": [("awe", [("कृष्ण ने दिव्य आंखें दी,", "KRISHNA NE DIVYA AANKHEIN DI,"), ("तो आसमान में", "TO AASMAAN MEIN"),
                        ("हजार सूरज चमक उठे।", "HAZAAR SURAJ CHAMAK UTHE.")], 0.04)],
    },
    {
        "key": "mukh", "text": "",
        "visual": "The blazing cosmic face: the armies, Bhishma and Karna stream into the fire of its mouth",
        "vo": [("low", [("भीष्म और कर्ण,", "BHISHMA AUR KARNA,"), ("उसके जलते मुंह में", "USKE JALTE MUNH MEIN"),
                        ("समा रहे थे।", "SAMA RAHE THE.")], 0.04)],
    },
    {
        "key": "kaun", "text": "",
        "visual": "Arjun on his knees, shaking; over his shoulder the cosmic form",
        "vo": [("low", [("अर्जुन ने कांपते हुए पूछा,", "ARJUN NE KAANPTE HUE POOCHHA,"), ("कि आप हो कौन।", "KI AAP HO KAUN.")], 0.04)],
    },
    {
        "key": "kaal", "text": "",
        "visual": "The wheel of time turns behind the Virat Roop; the army crumbles into glowing ash",
        "vo": [("punch", [("कृष्ण बोले मैं काल हूँ,", "KRISHNA BOLE MAIN KAAL HOON,"), ("तू ना लड़े तब भी", "TU NA LADE TAB BHI"),
                          ("ये सब मरेंगे।", "YE SAB MARENGE.")], 0.04)],
    },
    {
        "key": "kanha", "text": "",
        "visual": "Tears in Arjun's eyes, hands folded; moonlit Kanha returns with his flute",
        "vo": [("awe", [("अर्जुन हाथ जोड़कर बोला,", "ARJUN HAATH JODKAR BOLA,"), ("मुझे मेरा वही", "MUJHE MERA VAHI"),
                        ("कान्हा लौटा दो।", "KANHA LAUTA DO.")], 0.04)],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "KANHA": hexc("#82C4FF"), "ARJUN": hexc("#69F0AE"), "ASLI": GOLD_A, "DIVYA": GOLD_A,
    "SURAJ": SAFF, "BHISHMA": hexc("#E0E6F0"), "KARNA": SAFF, "KAANP": hexc("#FF8A80"), "JALTE": SAFF, "KAUN": GOLD_A,
    "KAAL": hexc("#FF8A80"), "MARENGE": hexc("#FF8A80"),
})

FY = FEET + 10


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def camera(ctx, z, fx=540, fy=700, sx=540, sy=700):
    """World point (fx, fy) lands on screen point (sx, sy) at zoom z."""
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def vgrad(ctx, stops, y1=H):
    g = cairo.LinearGradient(0, 0, 0, y1)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()


def chakra(ctx, x, y, r, t):
    glow(ctx, x, y, r * 2.2, GOLD_A, 0.6)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(t * 5)
    for k in range(10):
        ctx.rotate(math.tau / 10)
        ctx.move_to(r * 0.7, -r * 0.2)
        ctx.line_to(r * 1.3, 0)
        ctx.line_to(r * 0.7, r * 0.2)
        ctx.close_path()
        rgba(ctx, GOLD_A)
        ctx.fill()
    circle(ctx, 0, 0, r * 0.82, hexc("#FF8A1A"))
    circle(ctx, 0, 0, r * 0.45, hexc("#FFF0B0"))
    ctx.restore()


def ayudh(ctx, kind, x, y, t):
    """What each hand of the cosmic form carries."""
    if kind == "chakra":
        chakra(ctx, x, y - 40, 26, t)
    elif kind == "gada":
        line(ctx, [(x, y + 26), (x, y - 74)], hexc("#C8901E"), 10)
        ell(ctx, x, y - 98, 28, 34)
        ink(ctx, GOLD_A, 3)
        gem(ctx, x, y - 98, 8, hexc("#E23A4A"))
    elif kind == "shankh":
        smooth(ctx, [(x - 6, y + 4), (x - 28, y - 26), (x - 14, y - 60), (x, y - 76), (x + 16, y - 58), (x + 26, y - 26)],
               k=0.18)
        ink(ctx, hexc("#FFF6E6"), 3)
        line(ctx, [(x - 14, y - 44), (x + 16, y - 36)], hexc("#D8B890"), 3)
        line(ctx, [(x - 18, y - 28), (x + 18, y - 20)], hexc("#D8B890"), 3)
    elif kind == "lotus":
        for k in range(-2, 3):
            ell(ctx, x + 11 * k, y - 34 + 4 * abs(k), 9, 26, 0.34 * k)
            rgba(ctx, hexc("#F48FB1") if k % 2 else hexc("#FFC1D6"))
            ctx.fill()
    elif kind == "sword":
        _grad_poly(ctx, [(x - 8, y - 14), (x - 7, y - 118), (x, y - 140), (x + 7, y - 118), (x + 8, y - 14)],
                   hexc("#FFFFFF"), hexc("#9AA8C0"), x - 8, 0, x + 8, 0, k=0.02)
        line(ctx, [(x - 22, y - 12), (x + 22, y - 12)], GOLD_A, 9)
    elif kind == "trishul":
        line(ctx, [(x, y + 40), (x, y - 96)], GOLD_A, 7)
        for dx in (-22, 0, 22):
            line(ctx, [(0.4 * dx + x, y - 78), (x + dx, y - 96), (x + dx, y - 130 - (14 if dx == 0 else 0))], GOLD_A, 7)


ITEMS = {-1: ("chakra", "trishul", "gada", "lotus", "shankh"), 1: ("shankh", "sword", "lotus", "gada", "chakra")}
BLUE_FAR = (hexc("#6A9AD8"), hexc("#2E5CA8"), hexc("#14295C"))


def virat(ctx, x, y, s, t, a=1.0, rings=True, fire=1.0):
    """The cosmic form: five crowned faces, a double fan of arms with ayudhs, turning light rings, flame halo."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        glow(ctx, 0, -700, 760, GOLD_A, 0.55)
        if rings:
            for k in range(28):                                                               # turning sun rays
                an = k * math.tau / 28 + t * 0.12
                r1, r2 = 300, 560 + 46 * math.sin(t * 3 + k * 1.7)
                ctx.move_to(math.cos(an - 0.045) * r1, -700 + math.sin(an - 0.045) * r1)
                ctx.line_to(math.cos(an) * r2, -700 + math.sin(an) * r2)
                ctx.line_to(math.cos(an + 0.045) * r1, -700 + math.sin(an + 0.045) * r1)
                ctx.close_path()
                rgba(ctx, GOLD_A if k % 2 else hexc("#FF8A2A"), 0.5 * fire)
                ctx.fill()
            for r, c, n, sp in ((300, GOLD_A, 24, 0.25), (420, hexc("#FFB050"), 36, -0.18)):
                ctx.new_sub_path()
                ctx.arc(0, -700, r, 0, math.tau)
                rgba(ctx, c, 0.75)
                ctx.set_line_width(5)
                ctx.stroke()
                for k in range(n):
                    an = k * math.tau / n + t * sp
                    circle(ctx, math.cos(an) * r, -700 + math.sin(an) * r, 7 if k % 3 == 0 else 4, hexc("#FFF0B0"))
        for side in (-1, 1):                                                                  # far fan of arms
            for k in range(6):
                an = math.radians(-82 + 24 * k) + 0.03 * math.sin(t * 1.6 + k)
                ex, ey = side * (70 + 168 * math.cos(an)), -690 + 168 * math.sin(an)
                hx, hy = ex + side * 150 * math.cos(an - 0.35), ey + 150 * math.sin(an - 0.35)
                m.arm(ctx, (side * 70, -690), (ex, ey), (hx, hy), BLUE_FAR, r=(20, 15, 9), kind="open", side=-side, hs=0.9,
                      armlet=False, layers=8)
        _grad_poly(ctx, [(-60, -850), (-96, -720), (-104, -560), (-60, -540), (60, -540), (104, -560), (96, -720), (60, -850)],
                   hexc("#14192E"), hexc("#0A0D1A"), 0, -850, 0, -540, k=0.16)                  # flowing hair
        m.dhoti(ctx, t, hexc("#FFF0A0"), hexc("#FFC52E"), hexc("#B4690A"), spread=112, border=hexc("#D8323E"))
        for side in (-1, 1):                                                                  # near arms carry the ayudhs
            for k in range(4, -1, -1):
                an = math.radians(-66 + 29 * k) + 0.03 * math.sin(t * 1.4 + k * 2)
                ex, ey = side * (84 + 118 * math.cos(an)), -688 + 118 * math.sin(an)
                hx, hy = ex + side * 112 * math.cos(an - 0.5), ey + 112 * math.sin(an - 0.5)
                ayudh(ctx, ITEMS[side][k], hx + side * 14 * math.cos(an - .5), hy + 14 * math.sin(an - .5), t)
                m.arm(ctx, (side * 84, -688), (ex, ey), (hx, hy), m.BLUE, kind="fist", side=-side, hs=0.85, layers=8)
        m.torso(ctx, m.BLUE)
        m.belt(ctx)
        m.haar(ctx, 44, 8, beads=9)
        m.haar(ctx, 74, 6, beads=13)
        m.flower_mala(ctx, t, n=30)
        for off, hs, rot in ((148, 0.72, 0.20), (84, 0.86, 0.10)):                              # side faces, far to near
            for side in (-1, 1):
                ctx.save()
                ctx.translate(side * off, -744 + off * 0.06)
                ctx.rotate(side * rot)
                ctx.scale(hs, hs)
                ctx.translate(0, 744)
                m.krishna_head(ctx, t + off + side, look=side * 0.6)
                ctx.restore()
        m.krishna_head(ctx, t)
        ctx.restore()

    group(ctx, a, draw)


def cosmos(ctx, t, red=0.0):
    vgrad(ctx, ((0, "#0A0820"), (0.32, "#3A1450"), (0.56, "#A83A2A"), (0.72, "#5A1A20"), (1, "#12060E")))
    for k in range(70):
        x, y = rnd(k, 1) * W, rnd(k, 2) * 1150
        circle(ctx, x, y, 1.5 + 2.5 * rnd(k, 3), hexc("#FFF4D0"), 0.35 + 0.35 * math.sin(t * 2.4 + k))
    for k, (px, py, r, c1, c2) in enumerate(((112, 470, 46, "#F2A86A", "#7A3420"), (985, 520, 34, "#9AD0FF", "#26467A"),
                                             (950, 1010, 26, "#E8C8F2", "#5A3478"), (84, 985, 30, "#A8E0B8", "#2A5A48"))):
        yy = py + 12 * math.sin(t * 0.9 + k)
        g = cairo.RadialGradient(px - r * 0.4, yy - r * 0.4, 2, px, yy, r)
        g.add_color_stop_rgb(0, *hexc(c1))
        g.add_color_stop_rgb(1, *hexc(c2))
        ctx.new_sub_path()
        ctx.arc(px, yy, r, 0, math.tau)
        ctx.set_source(g)
        ctx.fill()
        if k == 0:
            ell(ctx, px, yy, r * 1.7, r * 0.42, -0.3)
            rgba(ctx, hexc("#FFD9A0"), 0.8)
            ctx.set_line_width(5)
            ctx.stroke()
    if red > 0:
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("#7A0A0A"), 0.35 * red)
        ctx.fill()


def suns(ctx, u):
    """A thousand suns: they open one after another from the centre outwards."""
    for k in range(46):
        q = clamp(u * 2.2 - 1.1 * k / 46)
        if q <= 0:
            continue
        an, d = k * 2.39996, 92 * math.sqrt(k)
        x, y = 540 + d * math.cos(an), 620 + d * math.sin(an) * 1.05
        r = (26 + 22 * rnd(k, 5)) * ease_out_back(q)
        for j in range(12):
            a2 = j * math.tau / 12 + k
            line(ctx, [(x + r * 1.2 * math.cos(a2), y + r * 1.2 * math.sin(a2)),
                       (x + r * 1.75 * math.cos(a2), y + r * 1.75 * math.sin(a2))], hexc("#FFD36A"), 4, 0.9 * q)
        glow(ctx, x, y, r * 4.2, hexc("#FFC24A"), 0.6 * q)
        circle(ctx, x, y, max(0.1, r), hexc("#FFF4C8"))


def kaal_chakra(ctx, x, y, r, t, a=1.0):
    """The wheel of time turning behind the cosmic form."""
    ctx.save()
    ctx.translate(x, y)
    glow(ctx, 0, 0, r * 1.5, hexc("#FF5A1A"), 0.55 * a)
    ctx.rotate(-t * 0.5)
    for rr, w in ((r, 18), (r * 0.8, 6), (r * 0.62, 6)):
        ctx.new_sub_path()
        ctx.arc(0, 0, rr, 0, math.tau)
        rgba(ctx, hexc("#FFB03A"), a)
        ctx.set_line_width(w)
        ctx.stroke()
    for k in range(24):
        an = k * math.tau / 24
        c, s_ = math.cos(an), math.sin(an)
        line(ctx, [(r * 0.62 * c, r * 0.62 * s_), (r * c, r * s_)], hexc("#FFD98A"), 9 if k % 2 == 0 else 4, a)
        ctx.move_to(r * 1.02 * math.cos(an - 0.07), r * 1.02 * math.sin(an - 0.07))
        ctx.line_to(r * 1.17 * c, r * 1.17 * s_)
        ctx.line_to(r * 1.02 * math.cos(an + 0.07), r * 1.02 * math.sin(an + 0.07))
        ctx.close_path()
        rgba(ctx, hexc("#FF7A2A"), a)
        ctx.fill()
    ctx.restore()


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, c, a * (1 - (t - at) / dur))
        ctx.fill()


# =============================================================================
# Shots
# =============================================================================
def wide_virat(ctx, t, shiver=0.5):
    """The payoff picture: Virat Roop over the battlefield, Arjun tiny in front."""
    kurukshetra(ctx, t, "gold", sun=False)
    glow(ctx, 540, 720, 640, hexc("#FFE9A8"), 0.75)
    virat(ctx, 540, 1330, 0.84, t)
    dust(ctx, t, 1110, hexc("#FFD98A"), 0.55, n=9, r=260)
    glow(ctx, 540, 1060, 200, hexc("#3A1606"), 0.55)                                           # lifts Arjun off the gold
    _contact_shadow(ctx, 540, FEET + 60, rx=90, a=0.5)
    m.arjun(ctx, 540, FY + 60, 0.40, t, shiver=shiver, back=True)


def face_shot(ctx, t, s, mood, pose="namaste", bg="gold", cy=640, flick=0.6, shade=0.35, **kw):
    """Close-up of Arjun: soft battlefield behind, light from the cosmic form on his face."""
    ctx.save()
    camera(ctx, 1.7, 540, 980, 540, 1000)
    kurukshetra(ctx, t, bg, sun=False)
    ctx.restore()
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("#1A0804") if bg != "night" else hexc("#060A1E"), shade)
    ctx.fill()
    glow(ctx, 540, cy, 760, hexc("#FFC860") if bg != "night" else hexc("#B8C8FF"), 0.45 + 0.1 * math.sin(t * 13))
    m.arjun(ctx, 540, cy + 800 * s, s, t, pose=pose, mood=mood, lit=flick + 0.25 * math.sin(t * 11), **kw)


def sparks(ctx, t, n, c, y0=1300, y1=200, seed=0, a=1.0):
    for i in range(n):
        q = (t * (0.22 + 0.2 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        circle(ctx, rnd(i, seed + 2) * W + 24 * math.sin(t * 2 + i), lerp(y0, y1, q), 2.5 + 4 * rnd(i, seed + 3), c, a * math.sin(math.pi * q))


class Maang(Cued):
    def beats(self, d):
        return {"f": max(0.8, self.cue("DEKHTE", d * 0.55) - 0.05)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["f"], "boom")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        if t < f:
            ctx.save()
            camera(ctx, lerp(1.0, 1.09, ease_in_out(clamp(t / f))), 540, 760, 540, 760)
            wide_virat(ctx, t)
            ctx.restore()
            sparks(ctx, t, 26, GOLD_L)
            hook_text(ctx, t, "ASLI ROOP DEKHA", "TO KAANP GAYA!", hold=f - 0.25, fade=0.2, y=196)
        else:
            u = t - f
            face_shot(ctx, t, lerp(3.1, 3.5, ease_in_out(clamp(u / (d - f)))), "fear", pose="namaste", cy=690, shiver=0.8, look=(0, -0.5))
            sparks(ctx, t, 30, GOLD_L, seed=5)
            flash(ctx, t, f, (1, 0.93, 0.7), 0.7, 0.3)
        _film_grain(ctx, t)


class Divya(Cued):
    def beats(self, d):
        return {"e": self.cue("DIVYA", 0.5), "s": max(1.2, self.cue("AASMAAN", d * 0.5) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(b["e"], "shimmer"), (b["s"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["s"]:
            e = ease_in_out(clamp((t - b["e"] + 0.1) / 0.7))
            face_shot(ctx, t, lerp(2.5, 2.75, ease_in_out(clamp(t / b["s"]))), "awe" if e > 0.3 else "calm", bg="dusk", cy=600,
                      flick=0.2 + 0.6 * e, shine=e)
            hx, hy = lerp(-80, 170, ease_in_out(clamp(t / 0.5))), 1120                          # Krishna's blessing hand
            glow(ctx, hx + 60, hy - 230, 330, GOLD_L, 0.75)
            m.arm(ctx, (hx - 420, hy + 620), (hx - 190, hy + 330), (hx, hy), m.BLUE, r=(110, 88, 52), kind="open", side=1, hs=4.6, armlet=False)
            for k in range(60):
                q = (t * 0.9 + k / 60) % 1
                if q < e + 0.15:
                    side = -1 if k % 2 else 1
                    x1, y1 = 540 + side * 19 * 2.7, 600
                    circle(ctx, lerp(hx + 80, x1, q) + 26 * math.sin(k * 2.1 + t * 5) * (1 - q), lerp(hy - 240, y1, q) - 90 * math.sin(math.pi * q),
                           3 + 6 * rnd(k, 3) * (1 - 0.5 * q), hexc("#FFF0B0"), 0.95)
        else:
            u = clamp((t - b["s"]) / max(0.8, d - b["s"] - 0.3))
            ctx.save()
            camera(ctx, lerp(1.12, 1.0, ease_in_out(clamp((t - b["s"]) / (d - b["s"])))), 540, 1100, 540, 1100)
            kurukshetra(ctx, t, "gold", sun=False)
            ctx.save()
            ctx.rectangle(-200, -200, W + 400, 1240)
            ctx.clip()
            suns(ctx, u)
            ctx.restore()
            dust(ctx, t, 1090, hexc("#FFF0B0"), 0.6, n=9, r=280)
            _contact_shadow(ctx, 540, FEET + 70, rx=120, a=0.5)
            m.arjun(ctx, 540, FY + 70, 0.62, t, back=True)
            ctx.restore()
            flash(ctx, t, b["s"], (1, 0.95, 0.75), 0.8, 0.4)
        _film_grain(ctx, t)


class Mukh(Cued):
    def beats(self, d):
        return {"m": max(1.0, self.cue("JALTE", d * 0.45) - 0.05)}

    def events(self, d):
        return [(0.2, "whoosh"), (self.beats(d)["m"], "boom")]

    def draw(self, ctx, t, d):
        cut = self.beats(d)["m"]
        near = t >= cut
        cosmos(ctx, t, red=0.8)
        for k in range(32):                                                                   # light shafts behind the crown
            an = k * math.tau / 32 + t * 0.1
            ctx.move_to(540, 560)
            ctx.line_to(540 + 1500 * math.cos(an - .035), 560 + 1500 * math.sin(an - .035))
            ctx.line_to(540 + 1500 * math.cos(an + .035), 560 + 1500 * math.sin(an + .035))
            ctx.close_path()
            rgba(ctx, hexc("#FFB04A"), 0.22)
            ctx.fill()
        if near:
            z = lerp(8.2, 9.6, ease_in_out(clamp((t - cut) / (d - cut))))
            my = 720
        else:
            z = lerp(4.3, 4.7, ease_in_out(clamp(t / cut)))
            my = 800
        cy = my - 46 * z
        glow(ctx, 540, cy, 160 * z, hexc("#FF9A2A"), 0.7)
        if not near:                                                                          # shoulders under the face
            m.form(ctx, [(330, cy + 60 * z), (750, cy + 60 * z), (900, cy + 100 * z), (1250, cy + 130 * z), (1300, 2100), (-220, 2100), (-170, cy + 130 * z),
                         (180, cy + 100 * z)], hexc("#5A92E0"), hexc("#12265A"), (200, cy + 60 * z), (760, 1900))
        ctx.save()
        ctx.translate(540, cy)
        ctx.scale(z, z)
        m.ugra_face(ctx, t, 1.0)
        ctx.restore()
        for r, c, a in ((300, "#FF8A2A", 0.5), (130, "#FFE08A", 0.7)):
            glow(ctx, 540, my, r * (1 + 0.05 * math.sin(t * 9)) * (1.5 if near else 1), hexc(c), a)

        def stream(q, side, i, fn, s0, span):
            """Spiral from the lower corners into the fire, shrinking and glowing."""
            if not 0 < q < 1:
                return
            e = q ** 1.4
            s = lerp(s0, 0.03, e)
            ctx.save()
            ctx.translate(540 + side * (1 - e) * (span + 70 * math.sin(i * 2.2)) * math.cos(1.3 * q), lerp(1240 + 60 * math.sin(i * 1.7), my, e))
            ctx.rotate(-side * 0.9 * q)
            glow(ctx, 0, -380 * s, 420 * s, hexc("#FFB03A"), 0.5)
            group(ctx, clamp((1 - q) * 5) * clamp(q * 8), lambda: fn(s))
            ctx.restore()

        for i in range(22):                                                                   # the armies, endless
            stream((t * 0.40 + i / 22) % 1, -1 if i % 2 else 1, i, lambda s, i=i: m.silhouette(ctx, lambda: soldier(ctx, 0, 0, s, t, i, mode="panic"), hexc("#3A0E10"), hexc("#FFC25A"), dx=-3, dy=-3), 0.80, 420)
        p = clamp(t / d)
        stream(0.04 + 0.86 * p ** 1.2, -1, 0.4, lambda s: m.arjun(ctx, 0, 0, s, t, pose="stand", mood="calm", who="bhishma"), 0.54, 330)
        stream(0.02 + 0.84 * p ** 1.2, 1, 0.4, lambda s: m.arjun(ctx, 0, 0, s, t, pose="stand", mood="awe", who="karna"), 0.52, 330)
        for i in range(40):                                                                   # sparks pulled in
            q = (t * 0.8 + rnd(i, 1)) % 1
            an, r = rnd(i, 2) * math.tau, 560 * (1 - q)
            circle(ctx, 540 + r * math.cos(an + q * 2), my + r * 0.9 * math.sin(an + q * 2), 3 + 4 * rnd(i, 3), GOLD_L, q)
        if near:
            flash(ctx, t, cut, hexc("#FFB03A"), 0.6, 0.3)
        _film_grain(ctx, t)


class Kaun(Cued):
    def beats(self, d):
        return {"o": max(0.9, self.cue("KI", d * 0.6) - 0.05)}

    def events(self, d):
        return [(0.35, "thud"), (self.beats(d)["o"], "shimmer")]

    def draw(self, ctx, t, d):
        o = self.beats(d)["o"]
        if t < o:
            ctx.save()
            camera(ctx, lerp(1.15, 1.28, ease_in_out(clamp(t / o))), 540, 900, 540, 860)
            kurukshetra(ctx, t, "gold", sun=False)
            for k in range(7):                                                                # light falling from the form above
                x = 80 + 150 * k + 20 * math.sin(t + k)
                ctx.move_to(x + 300, -200)
                ctx.line_to(x + 380, -200)
                ctx.line_to(x + 60, 1300)
                ctx.line_to(x - 90, 1300)
                ctx.close_path()
                rgba(ctx, hexc("#FFF0B0"), 0.13)
                ctx.fill()
            soft(ctx, 540, FEET + 14, 230, 34, (0.1, 0.03, 0.01), 0.75)
            m.arjun(ctx, 540, FY + 10, 0.98, t, pose="shield", mood="fear", down=ease_in_out(clamp((t + 0.15) / 0.5)), shiver=1.2, lit=0.6)
            dust(ctx, t, 1170, hexc("#FFD98A"), 0.4)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - o) / (d - o)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 800, 540, 800)
            kurukshetra(ctx, t, "gold", sun=False)
            glow(ctx, 600, 640, 620, hexc("#FFE9A8"), 0.7)
            virat(ctx, 600, 1370, 0.92, t)
            dust(ctx, t, 1120, hexc("#FFD98A"), 0.5)
            ctx.restore()
            soft(ctx, 190, 1250, 360, 560, hexc("#2A0E04"), 0.75)
            m.arjun(ctx, 190, 2010, 1.28, t, back=True, shiver=1.0)                             # over his shoulder
            flash(ctx, t, o, (1, 0.93, 0.7), 0.5, 0.25)
        sparks(ctx, t, 26, GOLD_L, seed=9)
        _film_grain(ctx, t)


class Kaal(Cued):
    def beats(self, d):
        return {"k": self.cue("KAAL", d * 0.3), "w": max(1.4, self.cue("TU", d * 0.48) - 0.05), "a": self.cue("SAB", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"], "boom"), (b["a"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["w"]:
            k = ease_out_back(clamp((t - b["k"]) / 0.5)) if t > b["k"] else 0.0
            sh = 12 * math.exp(-(t - b["k"]) * 4) * math.sin(t * 50) if t >= b["k"] else 0
            ctx.save()
            ctx.translate(sh, 0)
            cosmos(ctx, t, red=1.0)
            kaal_chakra(ctx, 540, 690, 470 * (1 + 0.10 * k), t)
            virat(ctx, 540, 1530 + 70 * k, 1.12 + 0.12 * k, t, rings=False)
            dust(ctx, t, 1330, hexc("#FF6A2A"), 0.4, r=300)
            ctx.restore()
            sparks(ctx, t, 40, hexc("#FFB03A"), y0=1700)
            flash(ctx, t, b["k"], hexc("#FFB03A"), 0.5, 0.35)
        else:
            u = clamp((t - b["a"] + 0.1) / max(0.6, d - b["a"] - 0.15))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, clamp((t - b["w"]) / (d - b["w"]))), 540, 900, 540, 900)
            kurukshetra(ctx, t, "dusk", flags=u < 0.5)
            kaal_chakra(ctx, 540, 560, 300, t, a=0.75)
            cast = [(90, 0.56, "stand"), (330, 0.62, "shield"), (760, 0.62, "stand"), (1000, 0.56, "shield"), (210, 0.80, "stand"),
                    (880, 0.80, "shield"), (545, 0.90, "stand")]
            for i, (x, s, pose) in enumerate(cast):                                           # warriors as burning cut-outs
                q = clamp(u * 1.7 - 0.11 * ((i * 5) % 7))
                fy = FY + 70 * (s - 0.5)
                soft(ctx, x, fy, 120 * s + 30, 16, (0, 0, 0), 0.6 * (1 - q))

                def man(x=x, s=s, pose=pose, i=i, fy=fy):
                    m.arjun(ctx, x, fy, s, t + i, pose=pose, flip=bool(i % 2))
                    line(ctx, [(x + 128 * s, fy), (x + 128 * s, fy - 1120 * s)], (0, 0, 0), 9 * s)
                    ctx.move_to(x + 108 * s, fy - 1110 * s)
                    ctx.line_to(x + 128 * s, fy - 1220 * s)
                    ctx.line_to(x + 148 * s, fy - 1110 * s)
                    ctx.fill()
                if q < 1:                                                                     # he turns to ash from the top down
                    edge = lerp(fy - 1230 * s, fy + 20, q)
                    ctx.save()
                    ctx.rectangle(x - 400, edge, 800, 1300)
                    ctx.clip()
                    m.silhouette(ctx, man, mix(hexc("#2A1016"), hexc("#5A2426"), 0.9 - s), hexc("#FFB45A"))
                    ctx.restore()
                    if q > 0:
                        glow(ctx, x, edge, 110 * s + 40, hexc("#FF8A2A"), 0.8)
                if q > 0:
                    for j in range(46):
                        r = clamp(q * 1.5 - 0.5 * rnd(j, i))
                        if 0 < r < 1:
                            y = lerp(fy - 950 * s, fy, rnd(j, i + 3))
                            circle(ctx, x + 130 * s * (rnd(j, i + 5) - .5) + 170 * r * (0.4 + rnd(j, i + 6)), y - 260 * r, 3 + 5 * rnd(j, i + 7) * (1 - r),
                                   hexc("#FFB04A") if j % 3 else hexc("#4A3A38"), 1 - r)
            dust(ctx, t, 1150, hexc("#FFB070"), 0.35)
            ctx.restore()
            sparks(ctx, t, 34, hexc("#FFB03A"), seed=3)
            flash(ctx, t, b["w"], hexc("#FFB03A"), 0.45, 0.25)
        _film_grain(ctx, t)


class Kanha(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("VAHI", d * 0.55) - 0.1)}

    def events(self, d):
        return [(self.beats(d)["c"], "shimmer"), (self.beats(d)["c"] + 0.5, "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            face_shot(ctx, t, lerp(2.55, 2.85, ease_in_out(clamp(t / c))), "bhakti", cy=590, tear=clamp((t - 0.2) / 1.3), flick=0.5, look=(0, -0.4))
            sparks(ctx, t, 22, GOLD_L, seed=7)
        else:
            u = clamp((t - c) / (d - c))
            ctx.save()
            camera(ctx, lerp(1.16, 1.05, ease_in_out(u)), 560, 800, 540, 800)
            kurukshetra(ctx, t, "night", flags=False)
            glow(ctx, 690, 640, 480, hexc("#FFE9A8"), 0.55)
            soft(ctx, 690, FEET + 8, 130, 18, (0, 0, 0), 0.6)
            m.krishna(ctx, 690, FY, 0.84, t, pose="flute", a=ease_in_out(clamp((t - c + 0.2) / 0.5)))
            soft(ctx, 300, FEET + 8, 150, 18, (0, 0, 0), 0.6)
            m.arjun(ctx, 300, FY, 0.84, t, down=1, mood="bhakti", tear=1.0)
            dust(ctx, t, 1150, hexc("#C8D4FF"), 0.35)
            ctx.restore()
            sparkle_burst(ctx, 700, 620, clamp((t - c) / 0.9), n=24, r=420)
            dv.petals(ctx, t, n=24, seed=8, a=0.85)
            flash(ctx, t, c, (1, 0.97, 0.85), 0.85, 0.5)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            wide_virat(ctx, 0.0)
            hook_text(ctx, 0.0, "ASLI ROOP DEKHA", "TO KAANP GAYA!", y=232)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Maang, Divya, Mukh, Kaun, Kaal, Kanha]
SCENE_CLASSES = {"maang": Maang, "divya": Divya, "mukh": Mukh, "kaun": Kaun, "kaal": Kaal, "kanha": Kanha}

UPLOAD = {
    "titles": [
        "Arjun Ne Asli Roop Maanga... Phir Krishna Bole Main Kaal Hoon #shorts",
        "Krishna Ka Virat Roop Dekhkar Arjun Kyun Kaanp Gaya? #shorts",
        "Shri Krishna Ne Arjun Ko Virat Roop Kyun Dikhaya? #shorts",
    ],
    "thumb_text": "MAIN KAAL HOON",
    "queries": ["krishna virat roop", "arjun virat roop", "main kaal hoon"],
    "description": (
        "Krishna ka Virat Roop dekhkar Arjun kyun kaanp gaya? Arjun ne khud asli roop maanga tha. Divya aankhein milte hi "
        "aasmaan mein hazaar suraj chamak uthe, aur Bhishma aur Karna us jalte mukh mein samate dikhe. Tab awaaz aayi: Main "
        "Kaal hoon. Ant mein Arjun ne haath jodkar bas ek cheez maangi: apna wahi Kanha.\n\n"
        "Aap hote to kya maangte: Virat Roop ke darshan, ya bansuri wala Kanha?\n\n"
        "Srot: Shrimad Bhagavad Gita, Adhyay 11 (shlok 3-8, 12, 26-27, 31-32, 45-50)."
    ),
    "tags": [
        "krishna virat roop", "arjun virat roop", "main kaal hoon", "vishwaroop", "bhagavad gita adhyay 11", "arjun krishna geeta",
        "mahabharat", "shri krishna", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#ShriKrishna", "#Mahabharat"],
    "pinned_comment": (
        "Aapko kaunsa roop chahiye: hazaar suraj wala VIRAT ROOP, ya bansuri wala KANHA? 🙏 Ek chuno aur wajah likho. "
        "Jai Shri Krishna!"
    ),
}


def thumbnail(ctx):
    """The blazing face: the armies, Bhishma and Karna stream into the fire (user's pick, 16 Dec 2026)."""
    t, z, cy = 0.5, 6.3, 850
    my = cy + 46 * z
    cosmos(ctx, t, red=0.9)
    for k in range(32):
        an = k * math.tau / 32
        ctx.move_to(540, my)
        ctx.line_to(540 + 1700 * math.cos(an - .045), my + 1700 * math.sin(an - .045))
        ctx.line_to(540 + 1700 * math.cos(an + .045), my + 1700 * math.sin(an + .045))
        ctx.close_path()
        rgba(ctx, hexc("#FFB04A"), 0.28)
        ctx.fill()
    glow(ctx, 540, cy, 900, hexc("#FF9A2A"), 0.6)
    ctx.save()
    ctx.translate(540, cy)
    ctx.scale(z, z)
    m.ugra_face(ctx, t, 1.0)
    ctx.restore()
    m.soft(ctx, 540, 1640, 760, 330, hexc("#FF8A2A"), 0.85)                                   # firelit ground haze under the chin
    glow(ctx, 540, my + 10, 120, hexc("#FFF0B0"), 0.6)

    def man(q, side, span, s0, fn):
        s = lerp(s0, 0.07, q)
        ctx.save()
        ctx.translate(540 + side * (1 - q) * span, lerp(1850, my + 40, q ** 0.85))
        ctx.rotate(-side * 0.75 * q)
        glow(ctx, 0, -420 * s, 330 * s, hexc("#FFC25A"), 0.10)
        fn(s)
        ctx.restore()

    for i in range(40):                                                                        # warriors with spears, far to near
        q = 0.90 - 0.89 * i / 39
        side = -1 if i % 2 else 1

        def yoddha(s, i=i):
            m.arjun(ctx, 0, 0, s, t + i, pose="shield" if i % 3 else "stand", flip=i % 4 > 1)
            line(ctx, [(120 * s, 40 * s), (120 * s, -1050 * s)], (0, 0, 0), 14 * s)
            ctx.move_to(92 * s, -1040 * s)
            ctx.line_to(120 * s, -1180 * s)
            ctx.line_to(148 * s, -1040 * s)
            ctx.fill()
        man(q, side, 250 + 270 * rnd(i, 2), 0.46, lambda s, f=yoddha: m.silhouette(ctx, lambda: f(s), hexc("#3A0E10"), hexc("#FFE08A"), dx=-3, dy=-3))
    man(0.42, -1, 400, 0.80, lambda s: m.arjun(ctx, 0, 0, s, t, pose="stand", who="bhishma"))
    man(0.42, 1, 400, 0.80, lambda s: m.arjun(ctx, 0, 0, s, t, pose="stand", mood="awe", who="karna"))
    for i in range(60):
        an, r = rnd(i, 2) * math.tau, 120 + 620 * rnd(i, 1)
        circle(ctx, 540 + r * math.cos(an), my + r * math.sin(an), 3 + 5 * rnd(i, 3), GOLD_L, 0.9)
    hook_text(ctx, 0.0, "MAIN HI", "KAAL HOON!", y=150)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)
