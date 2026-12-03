"""Divya Rahasya faith long (16:9, ~6 min): Maa Ki Aakhri Roti. Kalpanik prerak katha.

Mystery hook first (0:00-0:50s): empty grain box found brimming with golden wheat + a morpankh at dawn,
and who was the little child who asked for one roti at midnight?
Kanha ji present in every scene (home altar + diya, child in rain, golden aura, morpankh, temple darshan).

    python make_long.py maa_ki_roti --kiki-export
    python make_long.py maa_ki_roti --preview
    python make_long.py maa_ki_roti
"""

import math
import cairo

import core.devta as dv
from core.devta import ell, hand, ink, limb, smooth, eye, group, place
from core.engine import circle, clamp, ease_in_out, ease_out_back, ease_out_cubic, glow, hexc, lerp, line, rgba, \
    rnd, rrect, text
from core.longform import H, W
from kathas.daadi_morpankh import boy, papa, home_altar, kanha_light
from longform.rickshaw_bharosa import sky, petals, rain, sparkles, bg_street, bg_temple

TITLE = "बूढ़ी माँ की आखिरी रोटी... पर वो बच्चा कौन था?"
CHROME = False
MUSIC_STYLE = "divine"
MUSIC_BPM = 74
MUSIC_SEED = 3011
MUSIC_LO, MUSIC_HI = 0.07, 0.15
KIKI_TEMPO = 1.0

GROUND = 960
GOLD, GOLD_HI = dv.GOLD, dv.GOLD_HI
GOLDEN = hexc("#FFD27A")
SAFF = hexc("#FF8C1A")
WHITE = (1, 1, 1)
SKIN_M = hexc("#B5794E")
SKIN_D = hexc("#5B82C4")

HOT = {
    "KANHA": GOLD_HI, "MORPANKH": hexc("#38BDF8"), "ROTI": GOLD_HI, "GEHUN": GOLD_HI,
    "CHAMATKAR": GOLD_HI, "DARSHAN": GOLD_HI, "KRISHNA": GOLD_HI, "JAI": SAFF,
    "SETH": hexc("#FF6A5A"), "TAALA": hexc("#FF6A5A"), "BAARISH": hexc("#9AD8FF"),
    "MAA": GOLD_HI, "BETA": hexc("#9BE07A"), "NAUKRI": hexc("#9BE07A"),
}


# ============================================================ characters & props

def maa(ctx, x, y, s, t, pose="stand", mood="calm", flip=False, a=1.0):
    """Warm, expressive Indian Budhi Maa: silver-parted hair, sari pallu, pleats, bangles, jhumkas."""
    def draw():
        place(ctx, x, y, s, t, flip)
        sari_c = hexc("#C85A32")
        sari_dark = hexc("#963B1E")
        blouse_c = hexc("#E07A48")
        hair_c = hexc("#D1D5DB")

        # Feet
        for fx in (-42, 42):
            ell(ctx, fx, -12, 34, 15)
            ink(ctx, SKIN_M)

        # Flowing Sari Skirt with vertical pleats & golden border
        smooth(ctx, [(-110, -340), (110, -340), (138, -40), (0, -52), (-138, -40)])
        ink(ctx, sari_c)
        for px in (-65, -25, 15, 55):
            line(ctx, [(px * 0.7, -330), (px, -50)], sari_dark, 4, a=0.55)
        line(ctx, [(-134, -46), (0, -58), (134, -46)], GOLD, 7)

        # Blouse & diagonal draped pallu
        smooth(ctx, [(-108, -495), (108, -495), (102, -340), (-102, -340)])
        ink(ctx, blouse_c)
        smooth(ctx, [(-110, -498), (-36, -502), (108, -344), (48, -338)], k=0.15)
        ink(ctx, sari_c, 4)
        line(ctx, [(-38, -500), (104, -344)], GOLD, 4, a=0.8)

        # Draped pallu behind head/shoulders
        smooth(ctx, [(-92, -660), (92, -660), (112, -520), (-112, -520)])
        ink(ctx, sari_dark, 4)

        # Neck & Head
        rrect(ctx, -26, -565, 52, 54, 12)
        ink(ctx, SKIN_M)
        # Silver hair bun behind head
        circle(ctx, 0, -708, 42, hair_c)
        ink(ctx, hair_c, 3)

        # Ears + gold ear studs
        for side in (-1, 1):
            ell(ctx, side * 84, -632, 16, 22)
            ink(ctx, SKIN_M)
            circle(ctx, side * 88, -616, 7, GOLD)

        ell(ctx, 0, -636, 82, 88)
        ink(ctx, SKIN_M)

        # Graceful silver hair parted on forehead + sari pallu resting over top
        smooth(ctx, [(-82, -650), (-68, -714), (0, -722), (68, -714), (82, -650), (36, -686), (0, -678), (-36, -686)])
        ink(ctx, hair_c, 3)
        smooth(ctx, [(-86, -668), (-66, -730), (0, -740), (66, -730), (86, -668), (44, -702), (-44, -702)])
        ink(ctx, sari_c, 4)
        line(ctx, [(-82, -672), (-44, -702), (44, -702), (82, -672)], GOLD, 4)

        # Sindoor & Red Bindi
        line(ctx, [(0, -700), (0, -676)], hexc("#E11D48"), 5)
        circle(ctx, 0, -660, 6.5, hexc("#D91E2A"))

        # Expressive eyebrows & eyes
        closed = pose == "pray"
        for side in (-1, 1):
            eye(ctx, side * 30, -636, 18, 20, t, look=(0.0, 0.0), iris=hexc("#2B1810"), closed=closed, seed=5)
            line(ctx, [(side * 12, -662), (side * 30, -668), (side * 48, -660)], hexc("#9CA3AF"), 4.5)

        # Gentle nose & expressive mouth (animated when speaking)
        line(ctx, [(0, -632), (-5, -610), (4, -608)], hexc("#7C4A2D"), 3)
        if mood == "speak":
            ctx.save()
            ctx.translate(0, -582)
            ctx.scale(1.0, 0.45 + 0.35 * abs(math.sin(t * 14)))
            circle(ctx, 0, 0, 12, hexc("#5A2418"))
            ctx.restore()
        elif mood == "smile":
            ctx.move_to(-18, -586)
            ctx.curve_to(-6, -574, 6, -574, 18, -586)
            ctx.set_line_width(4)
            rgba(ctx, hexc("#5A2418"))
            ctx.stroke()
        else:
            ctx.move_to(-16, -582)
            ctx.curve_to(-5, -586, 5, -586, 16, -582)
            ctx.set_line_width(4)
            rgba(ctx, hexc("#5A2418"))
            ctx.stroke()

        # Arms + golden bangles
        if pose == "pray":
            limb(ctx, [(-102, -480), (-60, -425), (-20, -425)], SKIN_M, 28)
            limb(ctx, [(102, -480), (60, -425), (20, -425)], SKIN_M, 28)
            circle(ctx, -32, -425, 9, GOLD)
            circle(ctx, 32, -425, 9, GOLD)
            hand(ctx, -18, -425, SKIN_M, 16)
            hand(ctx, 18, -425, SKIN_M, 16)
        elif pose == "give":
            limb(ctx, [(-102, -480), (-142, -410), (-115, -340)], SKIN_M, 28)
            limb(ctx, [(102, -480), (175, -445), (225, -430)], SKIN_M, 28)
            circle(ctx, 205, -434, 9, GOLD)
            hand(ctx, 228, -430, SKIN_M, 16)
        else:
            limb(ctx, [(-102, -480), (-138, -400), (-115, -325)], SKIN_M, 28)
            limb(ctx, [(102, -480), (138, -400), (115, -325)], SKIN_M, 28)
            circle(ctx, -120, -342, 8, GOLD)
            circle(ctx, 120, -342, 8, GOLD)
            hand(ctx, -115, -320, SKIN_M, 16)
            hand(ctx, 115, -320, SKIN_M, 16)
        ctx.restore()
    group(ctx, a, draw)


def kanha_child(ctx, x, y, s, t, flip=False, a=1.0):
    """Little dark-skinned boy (Kanha in disguise) with bright eyes & subtle divine glow."""
    def draw():
        place(ctx, x, y, s, t, flip)
        glow(ctx, 0, -480, 180, GOLDEN, 0.35 + 0.1 * math.sin(t * 3))
        # Pitambar yellow dhoti
        smooth(ctx, [(-85, -310), (85, -310), (105, -45), (0, -60), (-105, -45)])
        ink(ctx, hexc("#F59E0B"))
        # Torso
        smooth(ctx, [(-88, -450), (88, -450), (82, -310), (-82, -310)])
        ink(ctx, SKIN_D)
        # Head + curly hair
        rrect(ctx, -24, -510, 48, 46, 10)
        ink(ctx, SKIN_D)
        ell(ctx, 0, -575, 76, 80)
        ink(ctx, SKIN_D)
        ctx.arc(0, -590, 76, math.pi, 0)
        rgba(ctx, hexc("#1B1424"), 0.96)
        ctx.fill()
        for side in (-1, 1):
            eye(ctx, side * 28, -580, 18, 20, t, look=(0.0, 0.0), iris=hexc("#1A1228"), seed=2)
        ctx.move_to(-16, -530)
        ctx.curve_to(-5, -520, 5, -520, 16, -530)
        ctx.set_line_width(4)
        rgba(ctx, hexc("#1A1228"))
        ctx.stroke()
        # Outstretched hand asking for roti
        limb(ctx, [(-82, -435), (-140, -400), (-180, -395)], SKIN_D, 26)
        hand(ctx, -184, -395, SKIN_D, 14)
        limb(ctx, [(82, -435), (110, -370), (92, -310)], SKIN_D, 26)
        hand(ctx, 92, -306, SKIN_D, 14)
        ctx.restore()
    group(ctx, a, draw)


def seth(ctx, x, y, s, t, flip=True, a=1.0):
    """Village moneylender in white dhoti-kurta, waistcoat & red turban."""
    def draw():
        place(ctx, x, y, s, t, flip)
        smooth(ctx, [(-118, -330), (118, -330), (135, -44), (0, -58), (-135, -44)])
        ink(ctx, hexc("#F1F5F9"))
        smooth(ctx, [(-125, -495), (125, -495), (118, -330), (-118, -330)])
        ink(ctx, hexc("#475569"))
        rrect(ctx, -28, -565, 56, 52, 12)
        ink(ctx, hexc("#D6A074"))
        ell(ctx, 0, -636, 84, 88)
        ink(ctx, hexc("#D6A074"))
        # Red turban
        rrect(ctx, -84, -726, 168, 56, 22)
        ink(ctx, hexc("#B91C1C"))
        for side in (-1, 1):
            eye(ctx, side * 30, -640, 18, 20, t, look=(-0.2, 0.0), iris=hexc("#2B1810"), seed=6)
        line(ctx, [(-22, -596), (22, -596)], hexc("#1F1612"), 6)
        limb(ctx, [(-115, -480), (-165, -420), (-135, -350)], hexc("#475569"), 32)
        hand(ctx, -135, -345, hexc("#D6A074"), 16)
        limb(ctx, [(115, -480), (165, -420), (140, -350)], hexc("#475569"), 32)
        hand(ctx, 140, -345, hexc("#D6A074"), 16)
        ctx.restore()
    group(ctx, a, draw)


def grain_box(ctx, x, y, s, t, full=True):
    """Wooden grain container: empty vs overflowing with golden wheat + morpankh."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if full:
        glow(ctx, 0, -140, 260, GOLDEN, 0.45 + 0.1 * math.sin(t * 3))
    rrect(ctx, -120, -180, 240, 180, 12)
    ink(ctx, hexc("#78350F"), 5)
    line(ctx, [(-120, -120), (120, -120)], hexc("#451A03"), 4)
    line(ctx, [(-120, -60), (120, -60)], hexc("#451A03"), 4)
    if full:
        # Overflowing golden wheat mound
        smooth(ctx, [(-112, -180), (-70, -245), (0, -270), (70, -245), (112, -180)])
        ink(ctx, GOLD_HI, 4)
        # Peacock feather resting on top
        dv.peacock_feather(ctx, 18, -265, 0.45, 110, t)
    ctx.restore()


# ============================================================ scenes & effects

def actor(ctx, S, c):
    T = S.T
    u = S.u
    who = c["who"]
    x0, x1 = c.get("x0", c["x"]), c["x"]
    # Smooth walk from x0 to x1 over scene progress
    walk_u = clamp(u / 0.65) if x0 != x1 else 1.0
    x = lerp(x0, x1, ease_out_cubic(walk_u))
    walking = x0 != x1 and walk_u < 0.98
    bob = -abs(math.sin(T * 10.0)) * 14.0 if walking else math.sin(T * 2.8) * 3.0
    y = c.get("y", GROUND) + bob
    s = c.get("s", 0.60)
    pose = c.get("pose") or "stand"
    flip = c.get("flip", False)
    kw = c.get("kw", {})
    mood = kw.get("mood", "calm")
    a = kw.get("a", 1.0)
    if who == "maa":
        maa(ctx, x, y, s, T, pose=pose, mood=mood, flip=flip, a=a)
    elif who == "boy":
        boy(ctx, x, y, s, T, pose=pose, mood=mood, flip=flip, a=a)
    elif who == "kanha_child":
        kanha_child(ctx, x, y, s, T, flip=flip, a=a)
    elif who == "seth":
        seth(ctx, x, y, s, T, flip=flip, a=a)
    elif who == "krishna":
        dv.krishna(ctx, x, y, s, T, pose=pose, flip=flip, a=a)


def stage(ctx, S, bg="home", bgkw=None, cast=(), fx=()):
    draw_bg(ctx, S, bg, **(bgkw or {}))
    for c in cast:
        actor(ctx, S, c)
    for item in fx:
        effect(ctx, S, item[0], *item[1:])


def bg_home(ctx, T, night=False, diya=True):
    sky(ctx, [(0, "#0E1022" if night else "#3A2218"), (1, "#1C1B36" if night else "#6B3F28")])
    ctx.rectangle(-200, GROUND, W + 400, H - GROUND + 200)
    rgba(ctx, hexc("#2A1810"), 1.0)
    ctx.fill()
    home_altar(ctx, 1580, GROUND - 200, 0.72, lit=diya)


def draw_bg(ctx, S, kind, **kw):
    T = S.T
    if kind == "home":
        bg_home(ctx, T, **kw)
    elif kind == "street":
        bg_street(ctx, T, kw.get("mood", "night"))
    elif kind == "temple":
        bg_temple(ctx, T, **kw)


def effect(ctx, S, kind, *p):
    T, u = S.T, S.u
    if kind == "box_full":
        grain_box(ctx, p[0], GROUND, 0.85, T, full=True)
    elif kind == "box_empty":
        grain_box(ctx, p[0], GROUND, 0.85, T, full=False)
    elif kind == "kanha_light":
        x, s, a = p
        glow(ctx, x, GROUND - 380, 380 * s, GOLDEN, 0.55 * a)
        dv.krishna(ctx, x, GROUND, s, T, pose="bless", flip=True, a=0.72 * a)
    elif kind == "rain":
        rain(ctx, T, 0.85)
    elif kind == "petals":
        petals(ctx, T, n=36, a=0.85)
    elif kind == "roti":
        x, y = p
        glow(ctx, x, y, 50, GOLDEN, 0.5)
        circle(ctx, x, y, 24, hexc("#D99B52"))
    elif kind == "lock":
        x, y = p
        rrect(ctx, x - 34, y - 24, 68, 56, 10)
        ink(ctx, hexc("#64748B"), 4)
        ctx.arc(x, y - 26, 20, math.pi, 0)
        rgba(ctx, hexc("#94A3B8"))
        ctx.set_line_width(7)
        ctx.stroke()


def C(who, x, pose=None, **kw):
    out = dict(who=who, x=x, pose=pose)
    for k in ("s", "y", "flip", "x0"):
        if k in kw:
            out[k] = kw.pop(k)
    if kw:
        out["kw"] = kw
    return out


def sc(bg="home", bgkw=None, cast=(), fx=()):
    return stage, dict(bg=bg, bgkw=bgkw or {}, cast=list(cast), fx=list(fx))


def L_(hi, ro, shot):
    fn, params = shot
    return (hi, ro, fn, params)


CHAPTERS = [
    {"key": "hook", "title": "BAND GHAR KA CHAMATKAR", "lines": [
        L_("सुबह जब बूढ़ी माँ ने अपना खाली अनाज का डिब्बा खोला तो पूरा गांव सन्न रह गया।",
           "SUBAH JAB BUDHI MAA NE APNA KHALI ANAAJ KA DIBBA KHOLA TO POORA GAON SANN RAH GAYA",
           sc("home", bgkw=dict(night=False), cast=[C("maa", 460, "stand", x0=240, mood="smile")],
              fx=[("box_full", 960), ("kanha_light", 1480, 0.54, 0.55)])),
        L_("रात तक जिस घर में एक दाना नहीं था वहां डिब्बा ऊपर तक गेहूं से भरा था।",
           "RAAT TAK JIS GHAR MEIN EK DAANA NAHI THA WAHAN DIBBA UPAR TAK GEHUN SE BHARA THA",
           sc("home", cast=[C("maa", 520, "pray", x0=460, mood="smile")], fx=[("box_full", 960)])),
        L_("और उस अनाज के ऊपर एक सुनहरा मोरपंख रखा हुआ चमक रहा था।",
           "AUR US ANAAJ KE UPAR EK SUNEHRA MORPANKH RAKHA HUA CHAMAK RAHA THA",
           sc("home", cast=[C("maa", 520, "pray", mood="smile")], fx=[("box_full", 960), ("petals",)])),
        L_("सबसे बड़ा सवाल ये था कि बंद दरवाजे के अंदर वो छोटा बच्चा आया कैसे।",
           "SABSE BADA SAWAL YE THA KI BAND DARWAZE KE ANDAR WO CHHOTA BACCHA AAYA KAISE",
           sc("home", bgkw=dict(night=True), cast=[C("maa", 420), C("kanha_child", 980, x0=1320, s=0.52)])),
        L_("आखिर आधी रात को उस एक रोटी के बदले क्या चमत्कार हुआ था।",
           "AAKHIR AADHI RAAT KO US EK ROTI KE BADLE KYA CHAMATKAR HUA THA",
           sc("home", bgkw=dict(night=True), cast=[C("maa", 480, "give", x0=420)],
              fx=[("roti", 680, 620), ("kanha_light", 1180, 0.56, 0.75)])),
    ]},
    {"key": "akaal", "title": "EK AAKHRI ROTI", "lines": [
        L_("गांव में सूखा पड़ा था और माँ के पास सिर्फ एक आखिरी रोटी बची थी।",
           "GAON MEIN SOOKHA PADA THA AUR MAA KE PAAS SIRF EK AAKHRI ROTI BACHI THI",
           sc("home", cast=[C("maa", 520, "stand", x0=300)], fx=[("box_empty", 960), ("roti", 720, 650)])),
        L_("बेटा शहर में काम ढूंढ रहा था और घर में अकाल की मार थी।",
           "BETA SHAHAR MEIN KAAM DHOONDH RAHA THA AUR GHAR MEIN AKAAL KI MAAR THI",
           sc("street", cast=[C("boy", 660, "stand", x0=220, mood="sad")], fx=[("kanha_light", 1420, 0.50, 0.35)])),
        L_("फिर भी माँ ने कान्हा की मूरत के आगे घी का छोटा दिया जलाया।",
           "PHIR BHI MAA NE KANHA KI MOORAT KE AAGE GHEE KA CHHOTA DIYA JALAYA",
           sc("home", cast=[C("maa", 620, "pray", x0=420, mood="calm")], fx=[("kanha_light", 1320, 0.54, 0.6)])),
        L_("वो हाथ जोड़कर बोली कि प्रभु मेरे बेटे की लाज रख लेना।",
           "WO HAATH JODKAR BOLI KI PRABHU MERE BETE KI LAAJ RAKH LENA",
           sc("home", cast=[C("maa", 620, "pray", mood="speak")], fx=[("kanha_light", 1320, 0.56, 0.75)])),
    ]},
    {"key": "raat", "title": "AADHI RAAT KI DASTAK", "lines": [
        L_("उसी रात तेज बारिश और बिजली के बीच किसी ने दरवाजा खटखटाया।",
           "USI RAAT TEZ BAARISH AUR BIJLI KE BEECH KISI NE DARWAZA KHATKHATAYA",
           sc("street", bgkw=dict(mood="rain"), cast=[C("kanha_child", 920, x0=1350, s=0.52)], fx=[("rain",)])),
        L_("माँ ने दरवाजा खोला तो बाहर एक छोटा सांवला बच्चा भीगता खड़ा था।",
           "MAA NE DARWAZA KHOLA TO BAHAR EK CHHOTA SAANWLA BACCHA BHEEGTA KHADA THA",
           sc("home", bgkw=dict(night=True), cast=[C("maa", 440, x0=260), C("kanha_child", 960, x0=1200, s=0.54)], fx=[("rain",)])),
        L_("बच्चे ने कांपती आवाज में कहा कि माँ मुझे बहुत भूख लगी है।",
           "BACCHE NE KAAMPTI AAWAZ MEIN KAHA KI MAA MUJHE BAHUT BHOOKH LAGI HAI",
           sc("home", bgkw=dict(night=True), cast=[C("maa", 440), C("kanha_child", 880, x0=960, s=0.54)], fx=[("rain",)])),
        L_("माँ ने बिना सोचे अपनी आखिरी रोटी उस बच्चे के हाथ में दे दी।",
           "MAA NE BINA SOCHE APNI AAKHRI ROTI US BACCHE KE HAATH MEIN DE DI",
           sc("home", bgkw=dict(night=True), cast=[C("maa", 500, "give", x0=440, mood="smile"), C("kanha_child", 880, s=0.54)],
              fx=[("roti", 700, 620)])),
        L_("रोटी खाते ही वो बच्चा मुस्कुराया और बारिश के अंधेरे में गायब हो गया।",
           "ROTI KHAATE HI WO BACCHA MUSKURAYA AUR BAARISH KE ANDHERE MEIN GAYAB HO GAYA",
           sc("street", bgkw=dict(mood="rain"), cast=[C("kanha_child", 1360, x0=920, s=0.50, a=0.55)],
              fx=[("rain",), ("kanha_light", 960, 0.58, 0.85)])),
    ]},
    {"key": "seth", "title": "SETH KA KARZ", "lines": [
        L_("अगले दिन सुबह गांव का सेठ कर्ज मांगने घर पर आ धमका।",
           "AGLE DIN SUBAH GAON KA SETH KARZ MAANGNE GHAR PAR AA DHAMKA",
           sc("home", cast=[C("maa", 420), C("seth", 1080, x0=1540, flip=True)])),
        L_("उसी पल शहर से बेटे का फोन आया कि उसकी नौकरी नहीं लग पाई।",
           "USI PAL SHAHAR SE BETE KA PHONE AAYA KI USKI NAUKRI NAHI LAG PAI",
           sc("street", cast=[C("boy", 660, "stand", x0=480, mood="sad")], fx=[("kanha_light", 1360, 0.50, 0.45)])),
        L_("सेठ ने गुस्से में घर के बाहर ताला लगाने की तैयारी कर ली।",
           "SETH NE GUSSE MEIN GHAR KE BAHAR TAALA LAGANE KI TAIYARI KAR LI",
           sc("home", cast=[C("maa", 420, "pray"), C("seth", 1020, x0=1120, flip=True)], fx=[("lock", 820, 640)])),
        L_("माँ की आंखों में आंसू थे पर उसने कान्हा से एक बार भी शिकायत नहीं की।",
           "MAA KI AANKHON MEIN AANSU THE PAR USNE KANHA SE EK BAAR BHI SHIKAYAT NAHI KI",
           sc("home", cast=[C("maa", 560, "pray", x0=420)], fx=[("kanha_light", 1320, 0.56, 0.8)])),
    ]},
    {"key": "chamatkar", "title": "BHANDAR KA CHAMATKAR", "lines": [
        L_("सामान समेटने के लिए माँ ने जैसे ही खाली अनाज का डिब्बा खोला।",
           "SAAMAAN SAMETNE KE LIYE MAA NE JAISE HI KHALI ANAAJ KA DIBBA KHOLA",
           sc("home", cast=[C("maa", 480, x0=320), C("seth", 1320, x0=1120, flip=True)], fx=[("box_full", 880)])),
        L_("पूरे डिब्बे में सुनहरा गेहूं और चांदी के सिक्के चमक रहे थे।",
           "POORE DIBBE MEIN SUNEHRA GEHUN AUR CHANDI KE SIKKE CHAMAK RAHE THE",
           sc("home", cast=[C("maa", 480, "pray", mood="smile")], fx=[("box_full", 920), ("petals",)])),
        L_("सबसे ऊपर वही सुनहरा मोरपंख था जो कान्हा के मुकुट में होता है।",
           "SABSE UPAR WAHI SUNEHRA MORPANKH THA JO KANHA KE MUKUT MEIN HOTA HAI",
           sc("home", cast=[C("maa", 480, "pray", mood="smile")],
              fx=[("box_full", 920), ("kanha_light", 1420, 0.58, 0.85)])),
        L_("ये देखकर सेठ के हाथ से ताला नीचे गिर गया और वो पीछे हट गया।",
           "YE DEKHKAR SETH KE HAATH SE TAALA NEECHE GIR GAYA AUR WO PEECHE HAT GAYA",
           sc("home", cast=[C("maa", 460, "pray", mood="smile"), C("seth", 1560, x0=1280, flip=True)], fx=[("box_full", 900)])),
    ]},
    {"key": "darshan", "title": "KANHA KA DARSHAN", "lines": [
        L_("तभी दरवाजे पर बेटे की आवाज आई कि माँ मेरी ईमानदारी की नौकरी लग गई।",
           "TABHI DARWAZE PAR BETE KI AAWAZ AAI KI MAA MERI IMAANDARI KI NAUKRI LAG GAYI",
           sc("home", cast=[C("maa", 520, x0=420, mood="smile"), C("boy", 980, x0=1460, flip=True, mood="smile")],
              fx=[("kanha_light", 1480, 0.52, 0.65)])),
        L_("माँ दौड़कर मंदिर गई और कान्हा के चरणों में सिर झुका दिया।",
           "MAA DAUDKAR MANDIR GAYI AUR KANHA KE CHARNON MEIN SIR JHUKA DIYA",
           sc("temple", bgkw=dict(light=0.95, murti=False), cast=[C("maa", 500, "pray", x0=240, mood="smile")],
              fx=[("kanha_light", 1180, 0.62, 0.95)])),
        L_("मंदिर की रोशनी में खुद कान्हा ने मुस्कुराकर उसे अपना दिव्य दर्शन दिया।",
           "MANDIR KI ROSHNI MEIN KHUD KANHA NE MUSKURAKAR USE APNA DIVYA DARSHAN DIYA",
           sc("temple", bgkw=dict(light=1.0, murti=False), cast=[C("maa", 500, "pray", mood="smile")],
              fx=[("kanha_light", 1180, 0.65, 1.0), ("petals",)])),
        L_("तब माँ को समझ आया कि आधी रात को रोटी मांगने खुद कान्हा आए थे।",
           "TAB MAA KO SAMJH AAYA KI AADHI RAAT KO ROTI MAANGNE KHUD KANHA AAYE THE",
           sc("temple", bgkw=dict(light=1.0, murti=False),
              cast=[C("maa", 440, "pray", mood="smile"), C("boy", 1460, "namaste", x0=1660, flip=True, mood="smile")],
              fx=[("kanha_light", 960, 0.62, 1.0), ("petals",)])),
    ]},
    {"key": "ask", "title": "JAI SHRI KRISHNA", "lines": [
        L_("अगर आपको भी कान्हा जी पर पूरा भरोसा है तो कमेंट में जय श्री कृष्ण लिखो।",
           "AGAR AAPKO BHI KANHA JI PAR POORA BHAROSA HAI TO COMMENT MEIN JAI SHRI KRISHNA LIKHO",
           sc("temple", bgkw=dict(light=1.0, murti=False), fx=[("kanha_light", 960, 0.64, 1.0), ("petals",)])),
        L_("और ऐसी ही कहानियों के लिए दिव्य रहस्य से जुड़े रहो।",
           "AUR AISI HI KAHANIYON KE LIYE DIVYA RAHASYA SE JUDE RAHO",
           sc("temple", bgkw=dict(light=1.0, murti=False),
              cast=[C("maa", 420, "pray", mood="smile"), C("boy", 1500, "namaste", flip=True, mood="smile")],
              fx=[("kanha_light", 960, 0.64, 1.0), ("petals",)])),
    ]},
]

SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no scripture or real-event claim; labelled in the description.",
    "Shri Krishna iconography (morpankh, pitambar, flute, abhaya mudra) follows common Vaishnava tradition.",
]

UPLOAD = {
    "title": "बूढ़ी माँ की आखिरी रोटी... पर आधी रात को आया वो बच्चा कौन था?",
    "description": """
Kanha ji ke ek aise bhakt ki kahani jiski madad karne khud Kanha ji aaye. Gaon mein akaal tha, budhi Maa ke paas sirf ek aakhri roti bachi thi... aur aadhi raat baarish mein ek chhota saanwla baccha darwaze par aaya.

Subah jab band kamre mein khali anaaj ka dibba khula, to poora gaon sann rah gaya!

Kalpanik prerak katha. Agar aapko bhi Kanha ji par poora bharosa hai to comment mein JAI SHRI KRISHNA zaroor likhein.
""",
    "hashtags": "#Krishna #JaiShriKrishna #KanhaJi #PrerakKatha #DivyaRahasya",
    "tags": [
        "kanha ji ki kahani", "jai shri krishna", "krishna story hindi", "maa ki aakhri roti",
        "motivational story hindi", "emotional story hindi", "bhagwan ki kahani", "prerak katha",
        "divya rahasya", "kanha ji ka chamatkar", "kalpanik prerak katha",
    ],
    "pinned": "Aapne chhote bacche ko kab pehchana — roti dete waqt ya morpankh dekh kar? 🙏 Comment mein JAI SHRI KRISHNA likhein, hum sab milke Kanha ji se aapke liye prarthana karenge!",
}


def thumbnail(ctx):
    T = 1.0
    bg_home(ctx, T, night=True, diya=True)
    glow(ctx, 1340, 500, 480, GOLDEN, 0.6)
    dv.krishna(ctx, 1340, GROUND - 20, 0.72, T, pose="bless", flip=True, a=0.68)
    grain_box(ctx, 920, GROUND, 0.92, T, full=True)
    maa(ctx, 430, GROUND, 0.66, T, pose="pray", mood="smile")
