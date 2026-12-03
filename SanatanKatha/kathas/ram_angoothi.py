"""Ram Angoothi Patal Rahasya: Bhagwan Ram ne apni angoothi dharti mein kyun girai (~22s, 5 scenes).

Ananda Ramayana & Puranic/folk Ramayana tradition: when Yama came to Ayodhya at the end of Treta Yuga,
Hanuman guarded the gate so fiercely Yama could not enter. Shri Ram dropped His golden ring into a crack
in the earth and sent Hanuman to Patal Loka to fetch it. There, Nagraj Vasuki showed Hanuman a mountain
of identical Ram rings - revealing that in every Yuga, Shri Ram drops His ring here before departing.
"""

import math
import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import ell, gem, hand, ink, limb, sheen, smooth, eye, palm
from kathas.hanumad_ramayana import hanuman, shri_ram as _base_shri_ram


def shri_ram(ctx, x, y, s, t, pose="bless", flip=False, a=1.0):
    """Shri Ram with a gentle divine smile."""
    _base_shri_ram(ctx, x, y, s, t, pose=pose, flip=flip, a=a)
    def draw_smile():
        dv.place(ctx, x, y, s, t, flip)
        ctx.move_to(-18, -598)
        ctx.curve_to(-6, -588, 6, -588, 18, -598)
        ctx.set_line_width(4.5)
        rgba(ctx, hexc("#14223D"))
        ctx.stroke()
        ctx.restore()
    dv.group(ctx, a, draw_smile)

TOPIC = "RAM ANGOOTHI PATAL RAHASYA"
OUTPUTS = {"edge": "ram_angoothi_short.mp4", "files": "ram_angoothi_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 84
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

RING_GOLD = hexc("#FFD54F")
RING_CORE = hexc("#FFF8DC")
PATAL_DEEP = hexc("#0A0D24")
PATAL_MID = hexc("#181E4A")
PATAL_GLOW = hexc("#2B59FF")
AYODHYA_SKY_TOP = hexc("#2B1638")
AYODHYA_SKY_MID = hexc("#8B3E3B")
AYODHYA_SKY_BOT = hexc("#F2A65A")
YAMA_SKIN = hexc("#4A4458")
YAMA_ROBE = hexc("#1D1829")
VASUKI_SKIN = hexc("#1B7A6E")
VASUKI_HOOD = hexc("#13524A")
RED_GEM = hexc("#D61F3A")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "Ananda Ramayana & traditional Puranic/folk Ramayana retellings (Hanuman in Patal Loka): at the end of "
    "Treta Yuga, Yama could not enter Ayodhya while Hanuman stood guard; Shri Ram dropped His ring into a "
    "fissure and asked Hanuman to retrieve it from Patal.",
    "Same tradition: Nagraj Vasuki led Hanuman to a mountain of identical rings, explaining that in every "
    "epoch Shri Ram drops a ring there as His earthly leela concludes.",
]

SPEC = [
    {
        "key": "hook",
        "text": "ANGOOTHI PATAL MEIN",
        "visual": "Shri Ram drops glowing golden ring into an earth crack; Hanuman watches in shock",
        "vo": [
            ("punch", [("भगवान राम ने", "BHAGWAN RAM NE"),
                       ("अपनी अंगूठी", "APNI ANGOOTHI"),
                       ("धरती में गिराकर", "DHARTI MEIN GIRAKAR"),
                       ("हनुमान को पाताल भेज दिया।", "HANUMAN KO PATAL BHEJ DIYA.")], 0.04),
        ],
    },
    {
        "key": "yama",
        "text": "YAMRAJ KA DAR",
        "visual": "Ayodhya palace gate: Yamraj hesitates outside in fear of Hanuman with gada; Shri Ram's golden glow inside",
        "vo": [
            ("build", [("यमराज द्वार पर खड़े थे", "YAMRAJ DWAAR PAR KHADE THE"),
                       ("पर हनुमान के डर से", "PAR HANUMAN KE DAR SE"),
                       ("अंदर नहीं आते थे।", "ANDAR NAHI AATE THE.")], 0.04),
        ],
    },
    {
        "key": "patal",
        "text": "ANGOOTHIYON KA PAHAAD",
        "visual": "Patal Loka cavern: Hanuman lands and sees a glowing mountain of identical golden rings; divine Ram aura above",
        "vo": [
            ("awe", [("हनुमान पाताल पहुंचे तो", "HANUMAN PATAL PAHUCHE TO"),
                     ("वहां एक जैसी", "WAHAN EK JAISI"),
                     ("अंगूठियों का", "ANGOOTHIYON KA"),
                     ("पहाड़ पड़ा मिला।", "PAHAAD PADA MILA.")], 0.04),
        ],
    },
    {
        "key": "vasuki",
        "text": "HAR YUG KE RAM",
        "visual": "Nagraj Vasuki points to the glowing ring mountain; cosmic golden Shri Ram silhouette smiles above",
        "vo": [
            ("low", [("वासुकि बोले", "VASUKI BOLE"),
                     ("हर युग के राम", "HAR YUG KE RAM"),
                     ("यहीं अंगूठी गिराकर", "YAHIN ANGOOTHI GIRAKAR"),
                     ("वापस लौटते हैं।", "WAAPAS LAUTTE HAIN.")], 0.04),
        ],
    },
    {
        "key": "payoff",
        "text": "HANUMAN KE AANSU",
        "visual": "Hanuman folds hands in tears of devotion; radiant Shri Ram blesses him with Abhaya mudra; cross-fades to hook",
        "vo": [
            ("awe", [("ये सुनते ही हनुमान जी की", "YE SUNTE HI HANUMAN JI KI"),
                     ("आंखों में आंसू आ गए।", "AANKHON MEIN AANSU AA GAYE.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "BHAGWAN": GOLD_HI, "RAM": GOLD_HI, "ANGOOTHI": RING_GOLD, "DHARTI": hexc("#FF9E64"),
    "HANUMAN": hexc("#FF8A3D"), "PATAL": hexc("#82C4FF"), "YAMRAJ": hexc("#CE93D8"),
    "DAR": hexc("#FF5555"), "PAHAAD": RING_GOLD, "VASUKI": hexc("#64FFDA"),
    "YUG": GOLD_HI, "AANSU": hexc("#82C4FF"),
})


# ============================================================ backgrounds & props

def ayodhya_bg(ctx, t, gate=False):
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    g.add_color_stop_rgba(0.0, *AYODHYA_SKY_TOP, 1.0)
    g.add_color_stop_rgba(0.55, *AYODHYA_SKY_MID, 1.0)
    g.add_color_stop_rgba(1.0, *AYODHYA_SKY_BOT, 1.0)
    ctx.rectangle(-80, 0, W + 160, GROUND)
    ctx.set_source(g)
    ctx.fill()

    dv.stars(ctx, t, n=40, a=0.55)
    dv.sun_disc(ctx, 540, 420, 170, t, a=0.35, rays=16)

    # Distant Ayodhya palace spires
    palace_c = hexc("#2B1328")
    for px, pw, ph in ((60, 160, 290), (260, 140, 220), (680, 140, 230), (850, 170, 310)):
        rrect(ctx, px, GROUND - ph, pw, ph, 10)
        rgba(ctx, palace_c, 0.92)
        ctx.fill()
        # shikhar dome
        smooth(ctx, [(px - 8, GROUND - ph + 10), (px + pw / 2, GROUND - ph - 85), (px + pw + 8, GROUND - ph + 10)])
        rgba(ctx, palace_c, 0.95)
        ctx.fill()
        circle(ctx, px + pw / 2, GROUND - ph - 92, 9, GOLD)

    if gate:
        # Grand golden archway in center
        rrect(ctx, 350, GROUND - 580, 380, 580, 180)
        rgba(ctx, GOLD, 0.14)
        ctx.fill()
        for gx in (340, 740):
            rrect(ctx, gx - 26, GROUND - 560, 52, 560, 12)
            rgba(ctx, hexc("#5B2B29"), 0.95)
            ctx.fill()
            line(ctx, [(gx, GROUND - 560), (gx, GROUND)], GOLD, 4)

    # Marble floor
    g_fl = cairo.LinearGradient(0, GROUND - 20, 0, H)
    g_fl.add_color_stop_rgba(0.0, *hexc("#4A2622"), 1.0)
    g_fl.add_color_stop_rgba(1.0, *hexc("#1E0E14"), 1.0)
    ctx.rectangle(-80, GROUND - 12, W + 160, H - GROUND + 20)
    ctx.set_source(g_fl)
    ctx.fill()
    line(ctx, [(-80, GROUND - 10), (W + 80, GROUND - 10)], GOLD, 3, a=0.45)


def patal_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0.0, *PATAL_DEEP, 1.0)
    g.add_color_stop_rgba(0.55, *PATAL_MID, 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#090B1A"), 1.0)
    ctx.rectangle(-80, 0, W + 160, H)
    ctx.set_source(g)
    ctx.fill()

    # Mystical subterranean crystals
    for cx, ch, cw in ((90, 520, 55), (210, 390, 40), (880, 480, 50), (980, 360, 38)):
        smooth(ctx, [(cx - cw, GROUND), (cx - cw * 0.4, GROUND - ch), (cx + cw * 0.3, GROUND - ch - 40), (cx + cw, GROUND)])
        rgba(ctx, PATAL_GLOW, 0.22)
        ctx.fill()

    # Divine golden beam descending from above (Shri Ram's presence)
    glow(ctx, 540, 340, 420, GOLD_HI, 0.22 + 0.06 * math.sin(t * 2.5))

    # Patal floor
    ctx.rectangle(-80, GROUND - 12, W + 160, H - GROUND + 20)
    rgba(ctx, hexc("#101432"), 1.0)
    ctx.fill()
    line(ctx, [(-80, GROUND - 10), (W + 80, GROUND - 10)], hexc("#4A6FFF"), 3, a=0.4)


def earth_crack(ctx, x, y, t, open_u=1.0):
    w = 95 * clamp(open_u)
    glow(ctx, x, y + 10, 120 * clamp(open_u), RING_GOLD, 0.45 + 0.15 * math.sin(t * 5))
    smooth(ctx, [(x - w, y), (x - w * 0.4, y + 18), (x, y + 32), (x + w * 0.45, y + 15), (x + w, y),
                 (x + w * 0.5, y - 8), (x, y - 4), (x - w * 0.5, y - 9)])
    rgba(ctx, hexc("#09040C"), 0.96)
    ctx.fill()
    line(ctx, [(x - w, y), (x, y + 22), (x + w, y)], RING_GOLD, 3, a=0.75)


def golden_ring(ctx, x, y, r, t, a=1.0):
    def draw():
        glow(ctx, x, y, r * 2.8, RING_GOLD, 0.65 + 0.2 * math.sin(t * 6))
        ctx.save()
        ctx.translate(x, y)
        ctx.arc(0, 0, r, 0, math.tau)
        ctx.set_line_width(max(4.0, r * 0.35))
        rgba(ctx, RING_GOLD, 1.0)
        ctx.stroke()
        ctx.arc(0, 0, r, 0, math.tau)
        ctx.set_line_width(max(1.5, r * 0.14))
        rgba(ctx, RING_CORE, 0.9)
        ctx.stroke()
        gem(ctx, 0, -r, max(4.0, r * 0.25), RED_GEM)
        ctx.restore()
    dv.group(ctx, a, draw)


def ring_mountain(ctx, cx, y, s, t):
    """Shining mound of identical golden rings in Patal Loka."""
    ctx.save()
    ctx.translate(cx, y)
    ctx.scale(s, s)
    glow(ctx, 0, -140, 340, RING_GOLD, 0.38 + 0.1 * math.sin(t * 3))

    # Base mound silhouette
    smooth(ctx, [(-290, 0), (-210, -140), (-90, -250), (0, -290), (100, -240), (220, -130), (290, 0)])
    rgba(ctx, hexc("#9E6B12"), 0.92)
    ctx.fill()

    # Rows of individual golden rings piled up
    rows = [
        (-220, -24, 18), (-150, -28, 19), (-80, -25, 20), (-10, -30, 20), (65, -24, 19), (140, -28, 18), (210, -22, 17),
        (-170, -76, 18), (-100, -82, 19), (-30, -78, 20), (45, -82, 19), (120, -76, 18), (180, -70, 17),
        (-115, -134, 18), (-45, -142, 19), (28, -138, 19), (100, -130, 18),
        (-65, -194, 17), (5, -200, 18), (72, -190, 17),
        (-22, -248, 16), (32, -244, 16),
    ]
    for idx, (rx, ry, rr) in enumerate(rows):
        ctx.save()
        ctx.translate(rx, ry + math.sin(t * 2 + idx) * 1.5)
        ctx.arc(0, 0, rr, 0, math.tau)
        ctx.set_line_width(6)
        rgba(ctx, RING_GOLD, 0.96)
        ctx.stroke()
        ctx.arc(0, 0, rr, -0.8, 0.8)
        ctx.set_line_width(2.5)
        rgba(ctx, RING_CORE, 0.9)
        ctx.stroke()
        ctx.restore()
    ctx.restore()


# ============================================================ custom rigs (Yamraj & Vasuki)

def yamraj(ctx, x, y, s, t, pose="hesitate", flip=False, a=1.0):
    """Dharmaraja Yamraj: dark slate skin, obsidian-gold armor, horned crown, Yamadanda staff."""
    def draw():
        dv.place(ctx, x, y, s, t, flip)
        skin = YAMA_SKIN
        # Dark cloak/dhoti
        smooth(ctx, [(-120, -340), (120, -340), (145, -45), (0, -65), (-145, -45)])
        ink(ctx, YAMA_ROBE)
        line(ctx, [(-140, -48), (0, -68), (140, -48)], GOLD, 6)

        # Torso
        smooth(ctx, [(-125, -500), (125, -500), (110, -340), (-110, -340)])
        ink(ctx, hexc("#2B233D"))
        line(ctx, [(-85, -490), (0, -420), (85, -490)], GOLD, 6)

        # Head & fierce-yet-hesitant brows
        rrect(ctx, -32, -570, 64, 56, 12)
        ink(ctx, skin)
        ell(ctx, 0, -640, 88, 94)
        ink(ctx, skin)

        for side in (-1, 1):
            eye(ctx, side * 32, -646, 20, 22, t, look=(0.4, 0.0), iris=hexc("#FF9E40"), seed=2)
            line(ctx, [(side * 12, -672), (side * 36, -680), (side * 56, -668)], hexc("#140E1C"), 6)

        # Moustache
        smooth(ctx, [(-42, -600), (-12, -612), (0, -604), (12, -612), (42, -600), (14, -592), (0, -598), (-14, -592)])
        rgba(ctx, hexc("#120C18"), 0.95)
        ctx.fill()

        # Horned Crown
        smooth(ctx, [(-70, -715), (-55, -805), (0, -845), (55, -805), (70, -715)])
        ink(ctx, GOLD, 5)
        for side in (-1, 1):
            smooth(ctx, [(side * 65, -745), (side * 125, -810), (side * 110, -850), (side * 75, -780)])
            ink(ctx, hexc("#2A2235"))
        gem(ctx, 0, -780, 11, RED_GEM)

        # Arms + Yamadanda staff
        tremble = math.sin(t * 22) * 4 if pose == "hesitate" else 0.0
        limb(ctx, [(-112, -485), (-155 + tremble, -410), (-140 + tremble, -310)], skin, 34)
        hand(ctx, -140 + tremble, -305, skin, 20)

        limb(ctx, [(112, -485), (165 + tremble, -420), (155 + tremble, -350)], skin, 34)
        # Yamadanda staff
        sx = 160 + tremble
        line(ctx, [(sx, -50), (sx, -640)], GOLD, 12)
        circle(ctx, sx, -665, 24, GOLD)
        gem(ctx, sx, -665, 10, RED_GEM)
        hand(ctx, sx, -350, skin, 20)

        ctx.restore()
    dv.group(ctx, a, draw)


def vasuki(ctx, x, y, s, t, pose="point", flip=False, a=1.0):
    """Nagraj Vasuki: emerald-teal Naga king with 5-headed serpent hood behind crown."""
    def draw():
        dv.place(ctx, x, y, s, t, flip)
        skin = VASUKI_SKIN

        # 5-headed serpent hood behind head
        for ang, hx, hy in ((-0.55, -135, -760), (-0.28, -72, -835), (0.0, 0, -865), (0.28, 72, -835), (0.55, 135, -760)):
            ctx.save()
            ctx.translate(hx, hy + math.sin(t * 3 + ang * 4) * 5)
            ctx.rotate(ang)
            smooth(ctx, [(-22, 65), (-32, 0), (0, -45), (32, 0), (22, 65)])
            ink(ctx, VASUKI_HOOD)
            circle(ctx, -10, -10, 5, GOLD_HI)
            circle(ctx, 10, -10, 5, GOLD_HI)
            ctx.restore()

        # Royal teal dhoti
        smooth(ctx, [(-110, -340), (110, -340), (138, -44), (0, -64), (-138, -44)])
        ink(ctx, hexc("#D4AF37"))

        # Torso
        smooth(ctx, [(-118, -495), (118, -495), (105, -340), (-105, -340)])
        ink(ctx, skin)
        line(ctx, [(-80, -485), (0, -415), (80, -485)], GOLD, 6)

        # Head
        rrect(ctx, -30, -565, 60, 54, 12)
        ink(ctx, skin)
        ell(ctx, 0, -636, 86, 92)
        ink(ctx, skin)

        for side in (-1, 1):
            eye(ctx, side * 32, -642, 20, 22, t, look=(-0.3, 0.0), iris=GOLD, seed=3)
            line(ctx, [(side * 12, -668), (side * 34, -676), (side * 54, -668)], hexc("#0A2B26"), 5)

        # Calm knowing smile
        ctx.move_to(-16, -582)
        ctx.curve_to(-5, -574, 5, -574, 16, -582)
        ctx.set_line_width(4)
        rgba(ctx, hexc("#0A2B26"))
        ctx.stroke()

        # Crown
        smooth(ctx, [(-68, -710), (-48, -792), (0, -835), (48, -792), (68, -710)])
        ink(ctx, GOLD, 5)
        gem(ctx, 0, -775, 10, hexc("#00E5FF"))

        # Arms: pointing toward the mountain of rings
        limb(ctx, [(-110, -480), (-185, -450), (-245, -430)], skin, 34)
        hand(ctx, -250, -430, skin, 20)
        limb(ctx, [(110, -480), (140, -400), (115, -320)], skin, 34)
        hand(ctx, 115, -315, skin, 20)

        ctx.restore()
    dv.group(ctx, a, draw)


# ============================================================ scenes

class Hook(Cued):
    def beats(self, d):
        return {"drop": self.cue("GIRAKAR", d * 0.35)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "shimmer", 0.5), (b["drop"], "whoosh", 0.65)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ayodhya_bg(ctx, t, gate=False)
        u = ease_out_cubic(clamp(t / max(0.3, b["drop"])))
        earth_crack(ctx, 520, GROUND - 8, t, open_u=u)

        # Shri Ram on the right, gently dropping the ring
        glow(ctx, 790, GROUND - 260, 280, GOLD_HI, 0.35 + 0.1 * math.sin(t * 3))
        shri_ram(ctx, 790, GROUND - 10, 0.72, t, pose="bless", flip=True)

        # Hanuman on the left, leaning/watching in shock
        hanuman(ctx, 255, GROUND - 10, 0.72, t, pose="namaste", flip=False)

        # Falling golden ring with luminous arc into the crack
        u_ring = clamp(t / max(1.0, d * 0.72))
        ring_x = lerp(640, 520, u_ring)
        ring_y = lerp(800, GROUND - 26, u_ring * u_ring)
        line(ctx, [(640, 800), (ring_x, ring_y)], RING_GOLD, 4, a=0.45)
        golden_ring(ctx, ring_x, ring_y, 32, t, a=1.0)


class Yama(Cued):
    def beats(self, d):
        return {"step": self.cue("DAR", d * 0.48)}

    def events(self, d):
        return [(0.1, "soft_thud", 0.5)]

    def draw(self, ctx, t, d):
        ayodhya_bg(ctx, t, gate=True)
        # Shri Ram's golden presence glowing inside the Ayodhya palace archway
        glow(ctx, 540, GROUND - 290, 260, GOLD_HI, 0.42 + 0.12 * math.sin(t * 3))
        shri_ram(ctx, 540, GROUND - 20, 0.52, t, pose="bless", flip=False, a=0.78)

        # Hanuman standing firm at the gate
        hanuman(ctx, 315, GROUND - 10, 0.72, t, pose="abhaya", flip=False)

        # Yamraj outside on the right, hesitating / stepping back slightly
        step_x = 810 + 25 * ease_out_cubic(clamp(t / 1.8))
        yamraj(ctx, step_x, GROUND - 10, 0.70, t, pose="hesitate", flip=True)


class Patal(Cued):
    def beats(self, d):
        return {"reveal": self.cue("PAHAAD", d * 0.55)}

    def events(self, d):
        return [(self.beats(d)["reveal"], "shimmer", 0.7)]

    def draw(self, ctx, t, d):
        patal_bg(ctx, t)
        # Subtle golden Shri Ram aura watching from above
        glow(ctx, 540, 360, 240, GOLD_HI, 0.30)
        shri_ram(ctx, 540, 590, 0.38, t, pose="bless", flip=False, a=0.38)

        # Mountain of identical golden rings on the right
        ring_mountain(ctx, 730, GROUND - 10, 0.92, t)

        # Hanuman arrives on the left, stunned
        hx = lerp(180, 260, ease_out_cubic(clamp(t / 0.8)))
        hanuman(ctx, hx, GROUND - 10, 0.72, t, pose="namaste", flip=False)


class Vasuki(Cued):
    def beats(self, d):
        return {"truth": self.cue("YUG", d * 0.40)}

    def events(self, d):
        return [(self.beats(d)["truth"], "shimmer", 0.65)]

    def draw(self, ctx, t, d):
        patal_bg(ctx, t)
        # Cosmic Shri Ram silhouette smiling above the rings
        glow(ctx, 540, 340, 320, GOLD_HI, 0.42 + 0.1 * math.sin(t * 3))
        shri_ram(ctx, 540, 610, 0.46, t, pose="bless", flip=False, a=0.55)

        ring_mountain(ctx, 540, GROUND - 10, 0.75, t)
        hanuman(ctx, 225, GROUND - 10, 0.70, t, pose="namaste", flip=False)
        vasuki(ctx, 835, GROUND - 10, 0.72, t, pose="point", flip=False)


class Payoff(Cued):
    def beats(self, d):
        return {"bless": self.cue("AANSU", d * 0.35)}

    def events(self, d):
        return [(0.15, "ghanti", 0.55)]

    def draw(self, ctx, t, d):
        patal_bg(ctx, t)
        dv.petals(ctx, t, n=26, seed=7, a=0.75)

        # Radiant Shri Ram blessing Hanuman
        glow(ctx, 770, GROUND - 280, 360, GOLD_HI, 0.52 + 0.12 * math.sin(t * 3))
        shri_ram(ctx, 770, GROUND - 10, 0.75, t, pose="bless", flip=True)

        # Hanuman bowing with folded hands & glowing tears
        hanuman(ctx, 275, GROUND - 10, 0.72, t, pose="namaste", flip=False)
        tear_y = GROUND - 455 + (t * 26) % 34
        circle(ctx, 292, tear_y, 5, hexc("#9EE6FF"), a=0.85)

        # Seamless loop cross-fade into Hook frame 0 in the last 0.45s
        x = clamp((t - (d - 0.45)) / 0.45)
        if x > 0:
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(x)


SCENE_CLASSES = {
    "hook": Hook,
    "yama": Yama,
    "patal": Patal,
    "vasuki": Vasuki,
    "payoff": Payoff,
}


# ============================================================ thumbnail + upload kit

def thumbnail(ctx):
    patal_bg(ctx, 0.5)
    glow(ctx, 540, 520, 460, GOLD_HI, 0.38)
    ring_mountain(ctx, 680, GROUND - 10, 0.96, 0.5)
    hanuman(ctx, 295, GROUND - 10, 0.78, 0.5, pose="namaste", flip=False)
    golden_ring(ctx, 535, 690, 56, 0.5, a=1.0)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.9)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.rectangle(0, 0, W, 560)
    ctx.set_source(g)
    ctx.fill()

    text(ctx, "RAM NE ANGOOTHI", 540, 225, 108, RING_GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "KYUN GIRAI?", 540, 360, 128, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=24)
    text(ctx, "DIVYA RAHASYA", 540, 1820, 42, GOLD_HI, a=0.85)


UPLOAD = {
    "thumb_text": "RAM NE ANGOOTHI KYUN GIRAI?",
    "titles": [
        "Shri Ram Ne Khud Apni Angoothi Patal Mein Kyun Girai... #shorts",
        "Hanuman Jab Patal Pahuche To Wahan Kya Mila... #shorts",
        "Ram Ki Angoothi Aur Vasuki Ka Rahasya #shorts",
        "Yamraj Bhi Hanuman Se Kyun Dar Gaye The... #shorts",
        "Har Yug Ke Ram Ki Angoothi Yahan Milti Hai #shorts",
    ],
    "queries": [
        "ram ki angoothi patal lok kahani",
        "hanuman vasuki angoothi rahasya",
        "ram ne angoothi kyun girai",
    ],
    "description": (
        "Bhagwan Shri Ram ne khud apni angoothi dharti ki darar mein kyun girai aur Hanuman ji ko Patal kyun bheja?\n\n"
        "Jab Yamraj Ayodhya ke dwaar par aaye, to Hanuman ji ke bhay se andar nahi aa pa rahe the. "
        "Patal Loka mein Nagraj Vasuki ne Hanuman ji ko ek aisi jagah dikhayi jahan ek jaisi angoothiyon ka pahaad tha!\n\n"
        "Source: Ananda Ramayana aur paramparik Puranic/folk Ramayana katha.\n\n"
        "Agar aap bhi Prabhu Shri Ram aur Hanuman ji ke bhakt hain, to comment mein JAI SHRI RAM zaroor likhein!\n\n"
        "#Shorts #JaiShriRam #HanumanJi #Ramayana #DivyaRahasya"
    ),
    "tags": [
        "shri ram", "hanuman ji", "ram ki angoothi", "patal lok", "vasuki", "yamraj",
        "ramayana rahasya", "anjaani ramayan", "hindu mythology shorts", "sanatan katha", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#JaiShriRam", "#HanumanJi"],
}
