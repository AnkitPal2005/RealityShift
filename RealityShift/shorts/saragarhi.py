"""Reality Shift Short: Battle of Saragarhi (12 September 1897) - 21 Sikhs and the signaller who asked for his rifle.

Facts (see SOURCES): Saragarhi was a small signal post on the Samana range (NW Frontier) between Fort Lockhart and
Fort Gulistan. On 12 Sept 1897 its 21 soldiers of the 36th Sikh (Havildar Ishar Singh) were attacked by about 10,000
Afridi and Orakzai tribesmen (estimates vary). Signaller Sepoy Gurmukh Singh kept Fort Lockhart informed by
heliograph through the battle; after a breach in the wall the defenders fell one by one. At the end Gurmukh Singh
asked by heliograph for permission to take up his rifle, packed the heliograph, fixed his bayonet and fought alone to
the end - by tradition shouting "Jo Bole So Nihal, Sat Sri Akal". All 21 received the Indian Order of Merit.
Attackers are shown only as distant dusk silhouettes and dust (no gore, nobody mocked).
"""

import importlib
import json
import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core import delivery, engine, lego  # noqa: F401
from core.engine import *  # noqa: F401,F403
from shorts.chabahar import Cued

TOPIC = "1897 SARAGARHI 21 SIKHS GURMUKH SINGH HELIOGRAPH LAST STAND"
OUTPUTS = {"edge": "saragarhi_short.mp4"}
LEGO = {"header": "intel", "caption": "chip", "transition": "shutter", "palette": "amber", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.25
TAIL_PAD = 0.22
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 92            # >= 6 away from Patton Nagar (74), Ghazi (86), Mission Shakti (104)
MUSIC_STYLE = "ambient"   # patton march, ghazi pulse, mission shakti tension; a solemn last stand
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}   # natural speed, never sped up (AGENTS.md #19)
KIKI_PAUSE_MS = 0
MAX_SECONDS = 26.0               # RS target 20-23 s (AGENTS.md #19)

PAL = lego.PALETTES["amber"]
SAFFRON = hexc("#FF9933")
WHITE = (1.0, 1.0, 1.0)
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
FIRE = hexc("#FF6A1A")
KHAKI = hexc("#B49A62")
SKIN = hexc("#A87452")
STONE = hexc("#8A7660")
DUST = hexc("#C8A878")
BEAM = hexc("#FFF6C8")
GROUND_Y = 1080
LOCKHART = (930, 600)            # the far fort that answers the flashes

SOURCES = [
    "Wikipedia - Battle of Saragarhi: https://en.wikipedia.org/wiki/Battle_of_Saragarhi",
    "HistoryNet - When 21 Sikh soldiers fought the odds against 10,000 Pashtun warriors: "
    "https://historynet.com/when-21-sikh-soldiers-fought-the-odds-against-10000-pashtun-warriors/",
    "War History Online - Battle of Saragarhi: 21 Sikhs vs. 10,000: "
    "https://warhistoryonline.com/history/battle-of-saragarhi.html",
]

# Script v1 (29 Nov): 5 lines = 5 scenes, 58 words (RS 20-23 s, AGENTS.md #19). Every line an event with a result
# (#18), no nukta words (इजाजत, हजार). The last stand is the last line and loops into line 1 ("...आखिरी सांस तक
# लड़े" -> "इक्कीस सिख सिपाही..."); frame 0 = that same last-stand picture.
SPEC = [
    {"key": "hook", "accent": GOLD, "text": "",
     "visual": "A tiny stone signal post on a ridge, 21 turbaned soldiers on its wall; dust and a sea of distant "
               "silhouettes climbing from both sides",
     "vo": [("hook", [("इक्कीस सिख सिपाही", "IKKEES SIKH SIPAHI"),
                      ("दस हजार लड़ाकों के सामने", "DAS HAZAAR LADAKON KE SAAMNE"),
                      ("डटे रहे।", "DATE RAHE.")])]},
    {"key": "chamak", "accent": GOLD, "text": "",
     "visual": "Gurmukh Singh on the tower works a heliograph; sun flashes fly to a far fort on the next ridge",
     "vo": [("tell", [("गुरमुख सिंह", "GURMUKH SINGH"),
                      ("शीशे की चमक से", "SHEESHE KI CHAMAK SE"),
                      ("हर पल की खबर", "HAR PAL KI KHABAR"),
                      ("भेजते रहे।", "BHEJTE RAHE.")])]},
    {"key": "deewar", "accent": RED, "text": "",
     "visual": "The wall cracks and falls in dust on TOOTI; the defenders go down one by one (no blood)",
     "vo": [("build", [("दीवार टूटी तो", "DEEWAR TOOTI TO"),
                       ("बीस साथी", "BEES SAATHI"),
                       ("लड़ते लड़ते गिर गए।", "LADTE LADTE GIR GAYE.")])]},
    {"key": "poochha", "accent": SAFFRON, "text": "",
     "visual": "Close on Gurmukh alone at the heliograph, flashing his question; he looks at the rifle beside him",
     "vo": [("build", [("आखिर में गुरमुख सिंह ने", "AAKHIR MEIN GURMUKH SINGH NE"),
                       ("चमक से पूछा कि", "CHAMAK SE POOCHHA KI"),
                       ("अब बंदूक उठा लूं।", "AB BANDOOK UTHA LOON.")])]},
    {"key": "nihaal", "accent": SAFFRON, "text": "",
     "visual": "The far fort flashes back; he takes the rifle, bayonet up on NIHAAL, alone at the breach at sunset",
     "vo": [("punch", [("इजाजत मिली तो", "IJAAZAT MILI TO"),
                       ("जो बोले सो निहाल", "JO BOLE SO NIHAAL"),
                       ("कहते हुए अकेले", "KEHTE HUE AKELE"),
                       ("आखिरी सांस तक लड़े।", "AAKHIRI SAANS TAK LADE.")])]},
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {
    "IKKEES": GOLD, "SIKH": SAFFRON, "HAZAAR": RED, "DATE": GOLD, "GURMUKH": GOLD, "CHAMAK": GOLD,
    "KHABAR": GOLD, "DEEWAR": RED, "TOOTI": RED, "BEES": RED, "BANDOOK": SAFFRON, "IJAAZAT": GOLD,
    "NIHAAL": SAFFRON, "AKELE": GOLD, "SAANS": SAFFRON,
}


# ============================================================ places and props

def samana(ctx, t, dusk=0.0, haze=0.0):
    """Samana range: hot sky (dusk 0..1 turns it red-orange), sun, layered rocky ridges, the far fort on a peak."""
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    day = (("#4E7FB8", 0.0), ("#A8C4DA", 0.5), ("#E8D2A8", 1.0))
    eve = (("#2A1E3A", 0.0), ("#B0503A", 0.55), ("#F2A860", 1.0))
    for (c1, at), (c2, _) in zip(day, eve):
        a, b = hexc(c1), hexc(c2)
        g.add_color_stop_rgb(at, *(lerp(a[i], b[i], dusk) for i in range(3)))
    ctx.set_source(g)
    ctx.rectangle(-150, -150, W + 300, H + 300)
    ctx.fill()
    sy = lerp(360, 760, dusk)
    glow(ctx, 230, sy, 240, hexc("#FFE2A0"), 0.55)
    circle(ctx, 230, sy, 64, hexc("#FFF0C8"))
    # far ridge with Fort Lockhart
    ctx.move_to(-150, 760)
    for j in range(16):
        ctx.line_to(-150 + j * 90, 720 - 60 * abs(math.sin(j * 0.8)) - (90 if j in (12, 13) else 0))
    ctx.line_to(W + 150, 800)
    ctx.line_to(W + 150, 900)
    ctx.line_to(-150, 900)
    ctx.close_path()
    rgba(ctx, shade(hexc("#7A6A70"), 1 - 0.35 * dusk))
    ctx.fill()
    fx, fy = LOCKHART
    rrect(ctx, fx - 45, fy - 10, 90, 34, 3)
    rgba(ctx, shade(hexc("#6A5A58"), 1 - 0.3 * dusk))
    ctx.fill()
    rrect(ctx, fx - 14, fy - 40, 28, 34, 2)
    ctx.fill()
    # middle ridge
    ctx.move_to(-150, 900)
    for j in range(14):
        ctx.line_to(-150 + j * 105, 850 - 40 * abs(math.sin(j * 1.3 + 0.4)))
    ctx.line_to(W + 150, 900)
    ctx.line_to(W + 150, 1000)
    ctx.line_to(-150, 1000)
    ctx.close_path()
    rgba(ctx, shade(hexc("#8A6E52"), 1 - 0.35 * dusk))
    ctx.fill()
    # foreground rock
    g = cairo.LinearGradient(0, 940, 0, H)
    g.add_color_stop_rgb(0, *shade(hexc("#A08060"), 1 - 0.3 * dusk))
    g.add_color_stop_rgb(1, *shade(hexc("#5A4430"), 1 - 0.3 * dusk))
    ctx.set_source(g)
    ctx.move_to(-150, 980)
    for j in range(14):
        ctx.line_to(-150 + j * 105, 960 + 18 * math.sin(j * 2.1))
    ctx.line_to(W + 150, H + 150)
    ctx.line_to(-150, H + 150)
    ctx.close_path()
    ctx.fill()
    for k in range(10):                                        # scrub bushes
        bx = (k * 137 + 40) % (W + 100) - 50
        circle(ctx, bx, 1000 + (k * 37) % 70, 14 + (k % 3) * 5, hexc("#4A5A32"), 0.8)
    if haze > 0:
        rgba(ctx, DUST, 0.25 * haze)
        ctx.rectangle(-150, -150, W + 300, H + 300)
        ctx.fill()


def dust(ctx, x, y, t, r=80, a=0.6, n=6, seed=0):
    for k in range(n):
        u = (t * 0.4 + k / n + seed * 0.13) % 1.0
        circle(ctx, x + 70 * math.sin(k * 2.3 + seed) + 40 * u, y - 120 * u, r * (0.6 + u), DUST, a * (1 - u))


def horde(ctx, t, y0, rows=3, a=1.0, spread=(-120, 1200), creep=0.0):
    """Distant attackers: a wall of dark dusk silhouettes (heads, shoulders, raised long guns) and dust - no faces."""
    for r in range(rows):
        y = y0 + r * 38
        n = 26 + r * 4
        for k in range(n):
            x = lerp(spread[0], spread[1], (k + 0.5 * (r % 2)) / n) + 8 * math.sin(t * 3 + k + r)
            s = 0.7 + 0.25 * r
            bob = 4 * math.sin(t * 6 + k * 1.7)
            col = hexc("#2A2026")
            rrect(ctx, x - 11 * s, y - 40 * s + bob, 22 * s, 40 * s, 6 * s)
            rgba(ctx, col, a)
            ctx.fill()
            circle(ctx, x, y - 50 * s + bob, 10 * s, col, a)
            if k % 3 == 0:
                line(ctx, [(x + 8 * s, y - 40 * s + bob), (x + 20 * s, y - 95 * s + bob)], col, 3 * s, a)
        dust(ctx, (k * 97) % W, y + 10, t, r=50, a=0.25 * a, n=4, seed=r)


def post(ctx, x, y, s, t, breach=0.0, tower=True):
    """Saragarhi signal post: stone wall with loopholes, a signal tower on the right. breach 0..1 = a gap opening
    in the left wall with falling stones."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    wall = shade(STONE, 0.95)
    # main wall, left part may fall
    rrect(ctx, -380, -170, 760, 170, 4)
    rgba(ctx, wall)
    ctx.fill()
    for r in range(5):
        for c in range(15):
            bx = -380 + c * 52 + (26 if r % 2 else 0)
            if bx < 350:
                rrect(ctx, bx + 2, -168 + r * 34, 48, 30, 3)
                rgba(ctx, shade(STONE, 1.05 + 0.08 * math.sin(c * 3 + r)), 0.9)
                ctx.fill()
    for k in range(6):                                         # loopholes
        rrect(ctx, -330 + k * 120, -120, 16, 36, 3)
        rgba(ctx, hexc("#2A2018"))
        ctx.fill()
    for k in range(15):                                        # crenellations
        rrect(ctx, -380 + k * 52, -200, 34, 32, 2)
        rgba(ctx, wall)
        ctx.fill()
    if tower:
        rrect(ctx, 250, -430, 150, 430, 4)                     # signal tower
        rgba(ctx, shade(STONE, 0.85))
        ctx.fill()
        for k in range(4):
            rrect(ctx, 250 + k * 40, -462, 28, 34, 2)
            rgba(ctx, shade(STONE, 0.85))
            ctx.fill()
        rrect(ctx, 312, -330, 24, 50, 4)
        rgba(ctx, hexc("#2A2018"))
        ctx.fill()
    if breach > 0:
        b = ease_out_cubic(clamp(breach))
        ctx.move_to(-260, -210)                                # the gap (sky colour shows through as dark)
        ctx.line_to(-90, -210)
        ctx.line_to(-110 + 30 * b, -210 + 190 * b)
        ctx.line_to(-240 - 30 * b, -210 + 190 * b)
        ctx.close_path()
        rgba(ctx, hexc("#3A2A22"), 0.95)
        ctx.fill()
        for k in range(9):                                     # stones tumbling down and out
            u = clamp(breach * 1.3 - k * 0.04)
            sx = -240 + k * 18 + 80 * u * math.sin(k)
            sy = -180 + 200 * u * u
            ctx.save()
            ctx.translate(sx, sy)
            ctx.rotate(u * 3 + k)
            rrect(ctx, -18, -12, 36, 24, 3)
            rgba(ctx, STONE)
            ctx.fill()
            ctx.restore()
    ctx.restore()


def heliograph(ctx, x, y, s, flash=0.0, aim=LOCKHART):
    """Tripod heliograph: round mirror + sighting rod; flash 0..1 = a beam of sunlight to `aim` with a glint."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for dx in (-40, 0, 40):
        line(ctx, [(0, -110), (dx, 0)], hexc("#4A3A28"), 6)
    rrect(ctx, -10, -130, 20, 24, 3)
    rgba(ctx, hexc("#3A3A3A"))
    ctx.fill()
    circle(ctx, 0, -160, 34, hexc("#5A5A5A"))
    circle(ctx, 0, -160, 26, hexc("#DDE8F0"))
    circle(ctx, -8, -168, 8, WHITE, 0.8)
    ctx.restore()
    if flash > 0:
        mx, my = x, y - 160 * s
        ax, ay = aim
        ang = math.atan2(ay - my, ax - mx)
        nx, ny = -math.sin(ang), math.cos(ang)
        ctx.move_to(mx + nx * 14, my + ny * 14)
        ctx.line_to(ax + nx * 3, ay + ny * 3)
        ctx.line_to(ax - nx * 3, ay - ny * 3)
        ctx.line_to(mx - nx * 14, my - ny * 14)
        ctx.close_path()
        rgba(ctx, BEAM, 0.45 * flash)
        ctx.fill()
        glow(ctx, mx, my, 120 * s, BEAM, 0.9 * flash)
        for k in range(4):                                     # 4-point glint star
            a = k * math.pi / 2 + 0.3
            line(ctx, [(mx, my), (mx + 70 * s * math.cos(a), my + 70 * s * math.sin(a))], WHITE, 4, flash)


def reply_flash(ctx, a):
    """Fort Lockhart flashing back."""
    if a > 0:
        fx, fy = LOCKHART
        glow(ctx, fx, fy - 30, 110, BEAM, 0.95 * a)
        for k in range(4):
            ang = k * math.pi / 2 + 0.3
            line(ctx, [(fx, fy - 30), (fx + 55 * math.cos(ang), fy - 30 + 55 * math.sin(ang))], WHITE, 3, a)


def sikh(ctx, x, y, s, t, pose="aim", fall=0.0, look=0.0, rifle=1.0, shout=0.0, flip=False):
    """36th Sikh sepoy of 1897: khaki tunic, khaki pagri, dark beard, Martini-Henry with bayonet.
    pose: aim (rifle at the shoulder, pointing forward) | signal (both hands up at a heliograph, no rifle) |
    charge (rifle raised high, mouth open on the war cry). fall 0..1 tips him over at the feet (respectful, no
    blood); look 0..1 turns his head back over the shoulder."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    if fall > 0:
        ctx.rotate(-math.pi / 2 * ease_out_cubic(clamp(fall)))
    leg = hexc("#8C7448")
    if pose == "charge":
        rrect(ctx, -30, -130, 22, 130, 7)                      # wide stance
        rgba(ctx, leg)
        ctx.fill()
        ctx.save()
        ctx.translate(14, -125)
        ctx.rotate(-0.35)
        rrect(ctx, -10, 0, 22, 132, 7)
        rgba(ctx, leg)
        ctx.fill()
        ctx.restore()
    else:
        for side in (-1, 1):
            rrect(ctx, side * 14 - 11, -130, 22, 130, 7)
            rgba(ctx, leg)
            ctx.fill()
    for side in (-1, 1):                                       # puttees + boots
        rrect(ctx, side * 14 - 12, -14, 26, 14, 4)
        rgba(ctx, hexc("#2A1E14"))
        ctx.fill()
    rrect(ctx, -36, -255, 72, 135, 14)                         # tunic
    rgba(ctx, KHAKI)
    ctx.fill()
    line(ctx, [(-30, -250), (30, -140)], hexc("#5A4428"), 8)   # bandolier
    rrect(ctx, -36, -150, 72, 12, 3)                           # belt
    rgba(ctx, hexc("#5A4428"))
    ctx.fill()
    # head: beard, face, pagri
    hx = -6 * look
    circle(ctx, hx, -285, 27, SKIN)
    ctx.move_to(hx - 26, -285)
    ctx.curve_to(hx - 28, -240, hx + 28, -240, hx + 26, -285)
    ctx.line_to(hx + 18, -278)
    ctx.curve_to(hx + 10, -262, hx - 10, -262, hx - 18, -278)
    ctx.close_path()
    rgba(ctx, hexc("#1A1410"))
    ctx.fill()
    eye_x = hx + (12 if look < 0.5 else -12)
    circle(ctx, eye_x, -290, 3.5, hexc("#1A1A1A"))
    if shout > 0:
        ctx.save()
        ctx.translate(hx + 8, -266)
        ctx.scale(1, 1 + shout)
        circle(ctx, 0, 0, 7, hexc("#3A1410"))
        ctx.restore()
    ctx.move_to(hx - 30, -290)                                 # pagri
    ctx.curve_to(hx - 34, -345, hx + 34, -345, hx + 30, -290)
    ctx.close_path()
    rgba(ctx, hexc("#9A8050"))
    ctx.fill()
    for k in range(3):
        line(ctx, [(hx - 26, -300 - 12 * k), (hx + 26, -308 - 12 * k)], hexc("#7A6438"), 3)
    # arms + rifle
    if pose == "signal":
        for dy, dx in ((0, 60), (16, 70)):
            line(ctx, [(28, -236 + dy), (28 + dx, -280 + dy)], KHAKI, 15)
    elif pose == "charge":
        lift = clamp(rifle)
        ra = lerp(-0.2, -1.15, ease_out_back(lift))
        line(ctx, [(26, -236), (26 + 70 * math.cos(ra), -236 + 70 * math.sin(ra))], KHAKI, 15)
        line(ctx, [(-26, -236), (-10, -170)], KHAKI, 15)
        ctx.save()
        ctx.translate(26 + 60 * math.cos(ra), -236 + 60 * math.sin(ra))
        ctx.rotate(ra)
        line(ctx, [(-110, 0), (120, 0)], hexc("#5A3A20"), 11)  # rifle along the raised arm
        line(ctx, [(120, 0), (190, 0)], hexc("#D0D8E0"), 4)    # bayonet points forward/up
        ctx.restore()
    elif fall > 0.3:  # falling: the rifle has dropped from his hands (drawn on the ground by the scene)
        line(ctx, [(26, -236), (70, -200)], KHAKI, 15)
    else:  # aim
        line(ctx, [(26, -236), (70, -228)], KHAKI, 15)
        line(ctx, [(-20, -236), (40, -220)], KHAKI, 15)
        line(ctx, [(-10, -228), (180, -232)], hexc("#5A3A20"), 11)
        line(ctx, [(180, -232), (240, -233)], hexc("#D0D8E0"), 4)
    ctx.restore()


def last_stand(ctx, t, rifle=1.0, shout=1.0, reply=0.0):
    """The payoff picture: Gurmukh alone at the breach, bayonet raised, sunset, dust; silhouettes beyond."""
    samana(ctx, t, dusk=1.0, haze=0.4)
    reply_flash(ctx, reply)
    horde(ctx, t, 990, rows=2, a=0.8, spread=(-120, 1200))
    post(ctx, 560, 1120, 1.05, t, breach=1.0, tower=True)
    dust(ctx, 330, 1060, t, r=90, a=0.45, n=7, seed=3)
    heliograph(ctx, 860, 1080, 0.7)
    glow(ctx, 430, 900, 260, SAFFRON, 0.25 + 0.1 * math.sin(t * 4))
    sikh(ctx, 430, 1110, 0.95, t, pose="charge", rifle=rifle, shout=shout)


def from_end(ctx, t, fade=0.55):
    """Frame 0 = the payoff picture (the last stand); it dissolves into the live hook over the first `fade` s."""
    if t >= fade:
        return
    ctx.push_group()
    last_stand(ctx, 3.0)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(1 - ease_out_cubic(t / fade))


# ============================================================ scenes

class Hook(Cued):
    """Line 1 - wide: the tiny post on the ridge, 21 men on the wall, the horde climbing from below; they stand
    firm on DATE (rifles come up together)."""
    def beats(self, d):
        return {"date": self.cue("DATE", d * 0.75)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["date"], "soft_thud")]

    def draw(self, ctx, t, d):
        da = self.beats(d)["date"]
        up = ease_out_back(clamp((t - da) / 0.4))
        samana(ctx, t, dusk=0.35, haze=0.2)
        post(ctx, 540, 960, 0.78, t)
        for k in range(7):                                     # defenders on the wall (small, rifles come up)
            sikh(ctx, 290 + k * 60, 960 - 0.78 * 165, 0.32, t, pose="aim" if up > 0.5 else "signal",
                 flip=k % 2 == 1)
        creep = clamp(t / d)
        horde(ctx, t, lerp(1180, 1110, creep), rows=3, a=0.95)
        dust(ctx, 150, 1100, t, r=90, a=0.4, seed=1)
        dust(ctx, 930, 1100, t, r=90, a=0.4, seed=2)
        from_end(ctx, t)


class Chamak(Cued):
    """Line 2 - Gurmukh on the tower top works the heliograph: flashes on CHAMAK and through KHABAR."""
    def beats(self, d):
        return {"chamak": self.cue("CHAMAK", d * 0.3)}

    def flashes(self, d):
        c = self.beats(d)["chamak"]
        return [c + k * 0.42 for k in range(int(max(0, d - c) / 0.42) + 1)]

    def events(self, d):
        return [(f, "tick") for f in self.flashes(d)]

    def draw(self, ctx, t, d):
        fl = 0.0
        for k, f in enumerate(self.flashes(d)):
            on = 0.16 if k % 3 == 2 else 0.30                  # long and short flashes (a message)
            if f <= t < f + on:
                fl = 1.0
        samana(ctx, t, dusk=0.25)
        post(ctx, 134, 1260, 1.25, t)                           # low-angle: the tower (centre) rises into frame
        top = 1260 - 1.25 * 430
        sikh(ctx, 488, top, 0.62, t, pose="signal", flip=False)
        heliograph(ctx, 596, top, 0.7, flash=fl)


class Deewar(Cued):
    """Line 3 - the wall breaks on TOOTI; then the defenders fall one by one ('एक एक करके')."""
    XS = (150, 420, 700)

    def beats(self, d):
        return {"tooti": self.cue("TOOTI", d * 0.15)}

    def times(self, d):
        b = self.beats(d)["tooti"]
        return [b + 0.25 * d + i * 0.18 * d for i in range(len(self.XS))]

    def events(self, d):
        return [(self.beats(d)["tooti"], "boom")] + [(tt, "soft_thud") for tt in self.times(d)]

    def draw(self, ctx, t, d):
        b = self.beats(d)["tooti"]
        br = clamp((t - b) / 0.7)
        shake = 12 * math.exp(-(t - b) * 5) if t >= b else 0.0
        ctx.save()
        ctx.translate(shake * math.sin(t * 70), shake * math.cos(t * 61))
        samana(ctx, t, dusk=0.6, haze=0.35 * br)
        post(ctx, 560, 1000, 0.95, t, breach=br, tower=True)
        if br > 0:
            dust(ctx, 330, 990, t, r=110, a=0.55 * br, n=8, seed=4)
        for x, tt in zip(self.XS, self.times(d)):
            if (t - tt) / 0.5 > 0.3:                           # dropped rifle on the ground
                line(ctx, [(x + 40, 1125), (x + 200, 1118)], hexc("#5A3A20"), 8)
            sikh(ctx, x + 120, 1120, 0.62, t, pose="aim", fall=(t - tt) / 0.5, flip=True)
        ctx.restore()


class Poochha(Cued):
    """Line 4 - close: Gurmukh alone at the heliograph, long flashes = his question; he looks at his rifle on
    BANDOOK."""
    def beats(self, d):
        return {"chamak": self.cue("CHAMAK", d * 0.35), "bandook": self.cue("BANDOOK", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["chamak"] + k * 0.5, "tick") for k in range(3)] + [(b["bandook"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        fl = 0.0
        for k in range(3):
            f = b["chamak"] + k * 0.5
            if f <= t < f + 0.34:
                fl = 1.0
        look = ease_out_cubic(clamp((t - b["bandook"]) / 0.35))
        z = 1.0 + 0.08 * clamp(t / d)
        ctx.save()
        ctx.translate(500, 1000)
        ctx.scale(z, z)
        ctx.translate(-500, -1000)
        samana(ctx, t, dusk=0.8, haze=0.3)
        dust(ctx, 150, 1000, t, r=90, a=0.35, seed=5)
        rrect(ctx, -150, 1010, W + 300, 200, 0)                 # roof of the tower he stands on
        rgba(ctx, shade(STONE, 0.75))
        ctx.fill()
        # the rifle leaning on the parapet behind him (glows a little on BANDOOK)
        glow(ctx, 220, 860, 90, GOLD, 0.35 * look)
        line(ctx, [(170, 1020), (260, 700)], hexc("#5A3A20"), 12)
        line(ctx, [(260, 700), (278, 640)], hexc("#D0D8E0"), 4)
        sikh(ctx, 480, 1110, 0.92, t, pose="signal", look=look)
        heliograph(ctx, 660, 1110, 0.95, flash=fl)
        ctx.restore()


class Nihaal(Cued):
    """Line 5 - the payoff: the far fort flashes back on IJAAZAT; he lifts the rifle, bayonet high on NIHAAL,
    alone at the breach. Ends on the same picture as frame 0 (loop)."""
    def beats(self, d):
        return {"ok": self.cue("IJAAZAT", d * 0.05) + 0.15, "nihaal": self.cue("NIHAAL", d * 0.35)}

    def events(self, d):
        b = self.beats(d)
        return [(b["ok"], "shimmer"), (b["nihaal"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        reply = 1.0 if b["ok"] <= t < b["ok"] + 0.6 and int((t - b["ok"]) / 0.15) % 2 == 0 else 0.0
        rifle = clamp((t - b["ok"] - 0.2) / 0.5) * 0.45 + 0.55 * clamp((t - b["nihaal"]) / 0.4)
        shout = clamp((t - b["nihaal"]) / 0.2)
        last_stand(ctx, t, rifle=rifle, shout=shout, reply=reply)


SCENE_CLASSES = {"hook": Hook, "chamak": Chamak, "deewar": Deewar, "poochha": Poochha, "nihaal": Nihaal}

UPLOAD = {
    "titles": [
        "21 Sikh vs 10,000: Aakhri Sipahi Ne Sheeshe Se Poochha... Bandook Utha Loon? #shorts",
        "Saragarhi 1897: Gurmukh Singh Ki Aakhri Chamak #shorts",
        "Jo Bole So Nihal: Saragarhi Ke 21 Sikh Sipahi #shorts",
    ],
    "thumb_text": "21 vs 10,000",
    "queries": ["saragarhi", "battle of saragarhi", "gurmukh singh saragarhi"],
    "description": """12 September 1897 - Saragarhi (Samana range) ki chhoti si signal post par 36th Sikh ke 21 sipahi karib 10,000
ladakon ke saamne date rahe. Signaller Gurmukh Singh heliograph (sheeshe ki chamak) se Fort Lockhart ko har pal ki
khabar bhejte rahe. Deewar tooti to ek ek karke 20 saathi ladte hue gir gaye. Aakhir mein Gurmukh Singh ne chamak se
poochha ki ab bandook utha loon - ijaazat mili to "Jo Bole So Nihal" kehte hue wo akele aakhri saans tak lade.
Sabhi 21 ko Indian Order of Merit mila. (Hamlawaron ki ginti ke anumaan alag alag hain.)

Debate: Saragarhi ki sabse badi baat kya thi - 21 ka akhiri dam tak datna ya Gurmukh Singh ki aakhri chamak tak khabar
bhejte rehna?

Sources:
- Wikipedia: Battle of Saragarhi
- HistoryNet: When 21 Sikh soldiers fought the odds against 10,000 Pashtun warriors
- War History Online: Battle of Saragarhi
""",
    "tags": ["saragarhi", "battle of saragarhi", "gurmukh singh", "36th sikh", "21 sikh", "sikh regiment",
             "jo bole so nihal", "kesari", "indian army history", "reality shift", "defence shorts"],
    "hashtags": ["#Shorts", "#Saragarhi", "#SikhRegiment"],
    "pinned_comment": "Saragarhi ki sabse badi baat kya thi - 21 sipahiyon ka AAKHRI DAM TAK DATNA, ya Gurmukh Singh "
                      "ka AAKHRI CHAMAK TAK KHABAR bhejte rehna? 🤔 Comments mein likhein! 🙏🇮🇳",
}


def thumbnail(ctx):
    last_stand(ctx, 0.5, rifle=1.0, shout=1.0, reply=1.0)
    text(ctx, "21 vs 10,000", 540, 210, 130, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "AAKHRI SIPAHI", 540, 345, 100, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "SARAGARHI 1897", 540, 1340, 104, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=18)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, PAL["ui"], a=0.85)


def write_alignment(final: Path) -> None:
    out = [
        {"scene": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
         "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]}
        for spec, s in zip(SPEC, engine.SCENES)
    ]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.saragarhi")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    total = sum(s["dur"] for s in engine.SCENES)
    write_alignment(final)
    upload_kit.build(story, final, total)
    if total > MAX_SECONDS:
        raise SystemExit(f"[length] {total:.1f}s is over the {MAX_SECONDS:.0f}s lock")


if __name__ == "__main__":
    main()
