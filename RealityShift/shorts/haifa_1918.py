"""Reality Shift Short - "Haifa 1918: Machine Gun Ke Saamne Ghode" (Jodhpur and Mysore Lancers). PAPER CUT-OUT, 9 scenes.

  1. hook   - A machine gun fires from the rocks; facing it, only horsemen
  2. naqsha - Map of the coast: Haifa, 23 SEP 1918
  3. jagah  - Hill on one side, river on the other, sinking sand
  4. daud   - Jodhpur Lancers gallop at the guns
  5. dalpat - Major Dalpat Singh is hit; his horse stands alone; the charge does not stop
  6. jeet   - Mysore Lancers on the slope; the town is taken
  7. balidan- 8 lamps, 60 paper horses
  8. murti  - Teen Murti memorial, Delhi
  9. end    - A classroom: did you read this in school?

Facts: see SOURCES. Prisoner counts differ between sources and are not used.
"""

from core import delivery
from shorts.jan27_kit import *  # noqa: F401,F403
from shorts.walong_1962 import calendar, peaks

TOPIC = "HAIFA 1918 JODHPUR LANCERS MYSORE LANCERS CAVALRY CHARGE TEEN MURTI"
OUTPUTS = {"edge": "haifa_1918_short.mp4", "files": "haifa_1918_short.mp4"}
LEGO = {"header": "paper_stamp", "caption": "paper_off", "transition": "paper_rip", "palette": "khaki", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.40
TAIL_PAD = 0.24
END_HOLD = 1.8
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 112
MUSIC_STYLE = "march"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 38.0

SOURCES = [
    "Wikipedia, 'Battle of Haifa (1918)': 23 September 1918, 15th Imperial Service Cavalry Brigade; Jodhpur Lancers charged between the "
    "river Kishon and Mount Carmel, quicksand on the river bank; Mysore Lancers took the guns on the slope; 8 killed, 60 horses killed.",
    "Wikipedia, 'Dalpat Singh Shekhawat': the Major led the Jodhpur Lancers' charge and died of his wounds; Military Cross.",
    "Wikipedia, 'Teen Murti Bhavan': the three statues stand for the Hyderabad, Jodhpur and Mysore Lancers of the brigade.",
]

SPEC = [
    spec("hook", "A machine gun fires from the rocks; facing it, only horsemen",
         [("सामने मशीन गन।", "SAAMNE MACHINE GUN."), ("और हमारे पास, घोड़े।", "AUR HAMARE PAAS, GHODE.")], "hook", RED),
    spec("naqsha", "Map of the coast: Haifa, 23 September 1918",
         [("तेईस सितंबर, उन्नीस सौ अठारह।", "TEIS SEPTEMBER, UNNEES SAU ATHAARAH."),
          ("हाइफ़ा, आज का इज़राइल।", "HAIFA, AAJ KA ISRAEL.")], "tell", GOLD),
    spec("jagah", "Hill on one side, river on the other, sinking sand",
         [("एक तरफ पहाड़।", "EK TARAF PAHAAD."), ("दूसरी तरफ नदी,", "DOOSRI TARAF NADI,"),
          ("और धंसती रेत।", "AUR DHANSTI RET.")], "build", SKY),
    spec("daud", "Jodhpur Lancers gallop at the guns",
         [("जोधपुर लांसर्स के घुड़सवार,", "JODHPUR LANCERS KE GHUDSAWAR,"),
          ("सीधे गोलियों की तरफ दौड़ पड़े।", "SEEDHE GOLIYON KI TARAF DAUD PADE.")], "punch", SAFFRON),
    spec("dalpat", "Major Dalpat Singh is hit; his horse stands alone; the charge does not stop",
         [("मेजर दलपत सिंह शेखावत को गोली लगी।", "MAJOR DALPAT SINGH SHEKHAWAT KO GOLI LAGI."),
          ("वे शहीद हो गए।", "WE SHAHEED HO GAYE."),
          ("पर घोड़े, नहीं रुके।", "PAR GHODE, NAHI RUKE.")], "low", RED),
    spec("jeet", "Mysore Lancers on the slope; the town is taken",
         [("मैसूर लांसर्स भी साथ लड़े।", "MYSORE LANCERS BHI SAATH LADE."),
          ("और हाइफ़ा, जीत लिया गया।", "AUR HAIFA, JEET LIYA GAYA.")], "tell", GREEN),
    spec("balidan", "8 lamps, 60 paper horses",
         [("आठ सैनिक शहीद हुए।", "AATH SAINIK SHAHEED HUE."), ("साठ घोड़े भी।", "SAATH GHODE BHI.")], "low", GOLD),
    spec("murti", "Teen Murti memorial, Delhi",
         [("दिल्ली का तीन मूर्ति स्मारक,", "DILLI KA TEEN MURTI SMARAK,"),
          ("इन्हीं घुड़सवारों की याद में है।", "INHI GHUDSAWARON KI YAAD MEIN HAI.")], "tell", SAFFRON),
    spec("end", "A classroom: did you read this in school?",
         [("क्या आपने यह कहानी, स्कूल में पढ़ी थी?", "KYA AAPNE YE KAHAANI, SCHOOL MEIN PADHI THI?")], "ask", GOLD),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {"GHODE": GOLD, "HAIFA": SAFFRON, "JODHPUR": SAFFRON}

# ============================================================ cast
DUSTY = (hexc("#E0C890"), hexc("#B0935C"), hexc("#5C4826"))
SAFA = (hexc("#F2A04A"), hexc("#C8641E"), hexc("#6A2A0A"))
MAROON = (hexc("#B0443A"), hexc("#7A2420"), hexc("#34100C"))
BLUE = (hexc("#5A7AB0"), hexc("#2E4A7C"), hexc("#12203E"))
TURK = (hexc("#A8A07A"), hexc("#767050"), hexc("#363420"))
fg.WHO.setdefault("hf_dalpat", {"skin": fg.TAN, "cloth": DUSTY, "hat": "turban", "hatc": SAFA, "tache": "#17131C", "hair": "#17131C", "age": 0.25,
                                "rank": True, "iris": "#3A2414", "medals": 1})
fg.WHO.setdefault("hf_jodh", {"skin": fg.DEEP, "cloth": DUSTY, "hat": "turban", "hatc": DUSTY, "tache": "#17131C", "hair": "#17131C", "age": 0.1, "iris": "#3A2414"})
fg.WHO.setdefault("hf_jodh2", {"skin": fg.TAN, "cloth": DUSTY, "hat": "turban", "hatc": MAROON, "tache": "#2A2420", "beard": "#2A2420", "hair": "#2A2420",
                               "age": 0.4, "iris": "#4A3018"})
fg.WHO.setdefault("hf_mysore", {"skin": fg.DEEP, "cloth": DUSTY, "hat": "turban", "hatc": BLUE, "tache": "#17131C", "hair": "#17131C", "age": 0.2, "iris": "#3A2414"})
fg.WHO.setdefault("hf_turk", {"skin": fg.FAIR, "cloth": TURK, "hat": "helmet", "hatc": TURK, "tache": "#3A2A20", "hair": "#3A2A20", "age": 0.3, "iris": "#4A3A22"})
SHIRT = (hexc("#FFFFFF"), hexc("#E4ECF4"), hexc("#94A4B8"))
fg.WHO.setdefault("hf_teacher", {"skin": fg.TAN, "cloth": (hexc("#5AB0A8"), hexc("#2A7A74"), hexc("#0E3A36")), "hat": "bun", "hair": "#1A1418", "age": 0.1,
                                 "iris": "#3A2212", "woman": True, "glasses": True, "medals": 0})
fg.WHO.setdefault("hf_boy", {"skin": fg.DEEP, "cloth": SHIRT, "hat": "hair", "hair": "#17131C", "age": 0.0, "iris": "#3A2414", "medals": 0})

BAY = (hexc("#B87848"), hexc("#7E4624"), hexc("#351A0C"))
GREY = (hexc("#EDE8E0"), hexc("#B4ADA4"), hexc("#5E5850"))
BLACK = (hexc("#6A5A54"), hexc("#3A2E2C"), hexc("#120C0C"))
CHEST = (hexc("#D89858"), hexc("#A05E2C"), hexc("#4A260E"))
COATS = (BAY, GREY, BLACK, CHEST)


# ============================================================ props
def horse(ctx, coat, tq, run=1.0, ph=0.0, nod=0.0, saddle=True):
    """Cavalry horse in profile, nose to +x, hooves on y=0 (rig units: withers 470 high). Caller sets the transform."""
    L, B, D = coat
    p = tq * 11 + ph

    def leg(hx, hy, off, back, far):
        a = 0.62 * run * math.sin(p + off)
        f = run * max(0.0, math.sin(p + off + 1.5)) * 1.0
        k = (hx + 145 * math.sin(a), hy + 145 * math.cos(a))
        b = a - f if back else a + (-f)
        h = (k[0] + 130 * math.sin(b), k[1] + 130 * math.cos(b))
        c = tuple(mix(q, D, 0.45) for q in coat) if far else coat
        fg.tube(ctx, [(hx, hy), k, h], [46 if back else 38, 19, 13], c, layers=8)
        circle(ctx, k[0], k[1], 17, c[1])
        form(ctx, [(h[0] - 16, h[1] - 10), (h[0] + 14, h[1] - 10), (h[0] + 28, h[1] + 24), (h[0] - 18, h[1] + 24)], hexc("#4A3A30"), hexc("#120C08"), h, (h[0], h[1] + 24),
             k=0.05, w=1)

    leg(-165, -330, 0.6, True, True)
    leg(150, -330, 3.5, False, True)
    ctx.save()
    ctx.translate(0, 14 * run * math.sin(p + 0.8))
    ctx.rotate(0.035 * run * math.sin(p))
    tw = 40 * math.sin(tq * 7 + ph) * (0.3 + run)
    form(ctx, [(-226, -430), (-300, -430 + 30 * (1 - run)), (-390, -380 + tw + 130 * (1 - run)), (-420, -300 + tw + 170 * (1 - run)), (-350, -330 + tw + 140 * (1 - run)), (-240, -370)],
         mix(D, (0, 0, 0), 0.1), mix(D, (0, 0, 0), 0.6), (-226, -430), (-400, -300), k=0.18, w=1.4)
    form(ctx, [(-235, -420), (-130, -462), (0, -446), (110, -474), (212, -420), (214, -320), (90, -254), (-80, -272), (-190, -262), (-256, -340)],
         L, D, (0, -480), (0, -240), k=0.17, w=1.8, blobs=[(-150, -420, 90, 34, (1, 1, 1), 0.35), (150, -420, 60, 40, (1, 1, 1), 0.25), (0, -270, 200, 40, D, 0.5)])
    ctx.save()
    ctx.translate(150, -430)
    ctx.rotate(0.12 * run + nod + 0.05 * math.sin(p + 2) * run)
    form(ctx, [(-60, -40), (0, -130), (86, -232), (140, -226), (142, -150), (90, -40), (56, 60), (-10, 60)], L, D, (0, -230), (90, 40), k=0.16, w=1.6,
         blobs=[(60, -150, 30, 70, (1, 1, 1), 0.25)])
    form(ctx, [(84, -236), (130, -252), (186, -200), (256, -122), (258, -90), (226, -78), (166, -108), (110, -150)], L, D, (120, -250), (200, -80), k=0.15, w=1.6,
         blobs=[(190, -170, 40, 24, (1, 1, 1), 0.3)])
    for ex in (92, 118):
        form(ctx, [(ex, -236), (ex + 2, -290), (ex + 26, -244)], L, D, (ex, -290), (ex, -236), k=0.08, w=1.4)
    circle(ctx, 158, -190, 9, hexc("#0E0806"))
    circle(ctx, 161, -193, 3, (1, 1, 1))
    circle(ctx, 243, -106, 5, hexc("#0E0806"))
    r = random.Random(4)
    for k in range(9):                                                         # mane
        q = k / 8
        mx, my = lerp(96, -46, q), lerp(-246, -44, q)
        line(ctx, [(mx, my), (mx - 34 - r.uniform(0, 20), my + 6 + 14 * math.sin(p + k) * run)], mix(D, (0, 0, 0), 0.5), 17)
    for a, b in (((120, -244), (150, -120)), ((206, -178), (180, -100)), ((150, -120), (206, -178)), ((186, -106), (-30, -30))):
        line(ctx, [a, b], hexc("#3A1C0C"), 7)
    ctx.restore()
    if saddle:
        form(ctx, [(-84, -462), (60, -462), (74, -330), (-70, -322)], hexc("#C8A868"), hexc("#6A5024"), (0, -462), (0, -322), k=0.05, w=1.8)
        line(ctx, [(-66, -340), (68, -346)], hexc("#C8301E"), 8)
        form(ctx, [(-70, -468), (-60, -500), (-30, -472), (30, -476), (56, -502), (66, -460)], hexc("#7A4420"), hexc("#2E1608"), (0, -500), (0, -460), k=0.12, w=1.4)
    ctx.restore()
    leg(-140, -335, 0.0, True, False)
    leg(165, -335, 2.9, False, False)


def lance(ctx, x, y, ang, tq, ln=640):
    """Bamboo lance through (x, y): steel head, red-and-white pennon."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    line(ctx, [(-ln * 0.36, 0), (ln * 0.60, 0)], hexc("#7A5426"), 13)
    line(ctx, [(-ln * 0.36, -3), (ln * 0.60, -3)], hexc("#D8A85A"), 4)
    form(ctx, [(ln * 0.60, -9), (ln * 0.72, 0), (ln * 0.60, 9)], hexc("#FFFFFF"), hexc("#6A7480"), (0, -9), (0, 9), k=0.02, w=1.4)
    w = 10 * math.sin(tq * 12)
    for k, c in enumerate(("#E0301E", "#FFFFFF")):
        ctx.move_to(ln * 0.56, 4 + 26 * k)
        ctx.curve_to(ln * 0.48, 4 + 26 * k + w, ln * 0.42, 4 + 26 * k - w, ln * 0.33, 14 + 26 * k + w)
        ctx.line_to(ln * 0.33, 40 + 26 * k + w)
        ctx.curve_to(ln * 0.42, 30 + 26 * k - w, ln * 0.48, 30 + 26 * k + w, ln * 0.56, 30 + 26 * k)
        ctx.close_path()
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.restore()


def rider(ctx, who, x, y, s, tq, coat=0, run=1.0, seed=0, flip=False, mood="firm", aim=True, cheer=False, enter=None, side=-1, dark=None, a=1.0, nod=0.0):
    """A lancer on a galloping horse; hooves on y. who=None: a riderless horse. aim: lance levelled; else upright."""
    ph = seed * 1.9

    def fn():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        horse(ctx, COATS[coat % 4], tq, run=run, ph=ph, nod=nod)
        if who:
            p = fg.WHO[who]
            bob = 14 * run * math.sin(tq * 11 + ph + 0.8)

            def arms():
                fg.sleeve(ctx, p, (88, -676), (150, -580), (236, -560), "fist", 1)                     # reins
                line(ctx, [(236, -556), (330, -540)], hexc("#3A1C0C"), 8)
                if cheer:
                    lance(ctx, -150, -860, -1.25 + 0.06 * math.sin(tq * 8), tq, 760)
                    fg.sleeve(ctx, p, (-88, -676), (-160, -740), (-150, -860), "fist", 1)
                elif aim:
                    lance(ctx, 40, -560, -0.10 + 0.03 * math.sin(tq * 11), tq, 1000)
                    fg.sleeve(ctx, p, (-88, -676), (-120, -560), (0, -548), "fist", -1)
                else:
                    lance(ctx, -150, -600, -1.5, tq, 940)
                    fg.sleeve(ctx, p, (-88, -676), (-150, -570), (-150, -620), "fist", 1)
            person(ctx, -8, -140 + bob, 0.74, tq + seed, who, pose="none", mood=mood, full=False, arms=arms)
            fg.tube(ctx, [(0, -468 + bob), (84, -390 + bob), (62, -300 + bob)], [42, 34, 24], p["cloth"], layers=8)
            fg.tube(ctx, [(64, -312 + bob), (44, -210 + bob)], [25, 20], (hexc("#8A5A34"), hexc("#5A3418"), hexc("#241206")), layers=8)
            form(ctx, [(22, -222 + bob), (62, -222 + bob), (104, -196 + bob), (100, -180 + bob), (24, -182 + bob)], hexc("#7A4E2C"), hexc("#241206"), (0, -222), (0, -180), k=0.1, w=1.4)
        ctx.restore()
    draw = fn
    if dark:
        def draw():
            fg.silhouette(ctx, fn, hexc(dark), hexc("#FFB46A"))
    piece(ctx, draw, x, y, tq, s=s, w=760, h=1100, seed=seed, enter=enter, side=side, a=a)


def maxim(ctx, x, y, s, tq, fire=0.0):
    """Water-cooled machine gun on a sledge mount, muzzle to -x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    line(ctx, [(-60, -120), (-150, 0)], hexc("#2A2E22"), 18)
    line(ctx, [(40, -120), (150, 0)], hexc("#2A2E22"), 18)
    line(ctx, [(-10, -120), (10, 0)], hexc("#3A4030"), 16)
    form(ctx, [(-300, -206), (-60, -210), (-60, -140), (-300, -144)], hexc("#8A9470"), hexc("#2C3222"), (0, -210), (0, -140), k=0.04, w=2)
    for k in range(5):
        line(ctx, [(-270 + 46 * k, -204), (-270 + 46 * k, -146)], hexc("#3A402C"), 5)
    form(ctx, [(-352, -188), (-300, -194), (-300, -156), (-352, -162)], hexc("#5A6048"), hexc("#14160E"), (0, -194), (0, -156), k=0.04, w=1.6)
    form(ctx, [(-60, -222), (140, -222), (140, -130), (-60, -130)], hexc("#7A8460"), hexc("#262C1C"), (0, -222), (0, -130), k=0.03, w=2)
    for hy in (-206, -150):
        line(ctx, [(140, hy), (186, hy)], hexc("#7A4420"), 16)
    form(ctx, [(-70, -330), (-44, -334), (-44, -90), (-70, -96)], hexc("#A0A880"), hexc("#3A4030"), (-70, 0), (-44, 0), k=0.02, w=2)
    for k in range(7):                                                         # belt
        yy = -130 + 20 * k
        line(ctx, [(30, yy), (74, yy + 6 * math.sin(tq * 20 + k))], hexc("#D8A840"), 10)
    ctx.restore()
    if fire > 0:
        mx, my = x - 370 * s, y - 175 * s
        glow(ctx, mx, my, 280 * s * fire, hexc("#FFB23A"), 0.9)
        for k in range(7):
            an = math.pi + (k - 3) * 0.24
            ln = (230 if k % 2 else 130) * s * fire
            ctx.move_to(mx, my - 15 * s)
            ctx.line_to(mx + ln * math.cos(an), my + ln * math.sin(an))
            ctx.line_to(mx, my + 15 * s)
            ctx.close_path()
            rgba(ctx, hexc("#FFE48A" if k % 2 else "#FF9A2A"))
            ctx.fill()


def turk(ctx, x, y, s, tq, seed=0, mood="firm"):
    man(ctx, "hf_turk", x, y, s, tq, pose="stand", mood=mood, flip=True, seed=seed)


def rocks(ctx, x, y, w, seed=0, col="#B08A5A"):
    r = random.Random(seed)
    for k in range(int(w / 90)):
        cx, rad = x + 90 * k + r.uniform(-20, 20), r.uniform(70, 120)
        pts = [(cx + rad * r.uniform(0.85, 1.12) * math.cos(math.pi + a * math.pi / 8), y + rad * r.uniform(0.8, 1.1) * math.sin(math.pi + a * math.pi / 8)) for a in range(9)]
        paper_poly(ctx, pts, mix(hexc(col), (0.2, 0.12, 0.05), r.uniform(0, 0.35)), shadow=0.25, down=False)


def dust(ctx, tq, y, a=0.6, n=12, seed=3, speed=900):
    r = random.Random(seed)
    for k in range(n):
        x = (r.uniform(0, 1600) - tq * speed * r.uniform(0.6, 1)) % 1600 - 260
        fg.soft(ctx, x, y + r.uniform(-60, 50), r.uniform(120, 230), r.uniform(50, 100), hexc("#F0D8A8"), a)


# ============================================================ paper worlds
def plain(ctx, tq, scroll=0.0, sunset=0.0):
    """The plain below Mount Carmel: sea strip, hill, dunes; scroll slides the ground for a gallop."""
    cols = tuple(mix(hexc(a), hexc(b), sunset) for a, b in zip(("#4C9CC8", "#8CC4DC", "#CDE4E2", "#F8E8C0"), ("#5A1E2E", "#A83A2E", "#E8702E", "#FFB84A")))
    pc.paper_sky(ctx, cols, seed=411, top=120, span=880)
    if sunset > 0.4:
        pc.disc(ctx, 560, 900, 210, "#FFE08A")
    else:
        pc.disc(ctx, 230, 620, 74, "#FFF4C4")
    hill = [(-300, 1010), (100, 960), (380, 860), (640, 740), (860, 690), (1080, 720), (1500, 800)]
    paper_poly(ctx, hill, mix(hexc("#8A9A62"), hexc("#5A2A30"), sunset), shadow=0.28)
    r = random.Random(413)
    for k in range(16):
        x = r.uniform(420, 1080)
        paper_poly(ctx, [(x - 26, 960 + 6 * k % 40), (x, 890 + 6 * k % 40), (x + 26, 960 + 6 * k % 40)], mix(hexc("#5E7A44"), hexc("#3E1A24"), sunset), shadow=0.12, edge=False, down=False)
    pc.torn_layer(ctx, 1020, mix(hexc("#D8BC80"), hexc("#8A4030"), sunset), seed=414, amp=16, jag=4, shadow=0.25)
    for k in range(7):                                                         # scrub sliding by
        x = (k * 260 - scroll * 0.5) % 1820 - 300
        paper_poly(ctx, [(x - 50, 1160), (x - 20, 1100), (x + 6, 1130), (x + 30, 1092), (x + 60, 1160)], mix(hexc("#8A9A4E"), hexc("#4A2028"), sunset), shadow=0.15, down=False)
    pc.torn_layer(ctx, 1210, mix(hexc("#E6CC90"), hexc("#A0502E"), sunset), seed=415, amp=12, jag=4, shadow=0.28)
    for k in range(9):
        x = (k * 230 - scroll) % 2070 - 400
        paper_poly(ctx, [(x, 1690), (x + 90, 1650), (x + 200, 1684), (x + 120, 1712)], mix(hexc("#C8A25E"), hexc("#6A2E20"), sunset), shadow=0.15, edge=False, down=False)
    pc.torn_layer(ctx, 1740, mix(hexc("#CFAA66"), hexc("#7A3622"), sunset), seed=416, amp=12, jag=5, shadow=0.32)


def coast_map(ctx, tq):
    """Map of the coast: sea on the left, Carmel ridge, the Kishon river, HAIFA on the bay."""
    sheet(ctx, "#EAD6A4", seed=421)
    shore = [(560, -900), (560, 500), (590, 740), (650, 900), (640, 990), (540, 1010), (470, 1080), (450, 1200), (400, 1400), (350, 1650), (300, 1950), (260, 3000)]
    paper_poly(ctx, shore + [(-900, 3000), (-900, -900)], "#6AA8C8", shadow=0.3, down=False)
    for k in range(9):
        y = 700 + 130 * k
        x = 60 + 60 * (k % 3) + 14 * math.sin(tq * 2 + k)
        ctx.move_to(x, y)
        ctx.curve_to(x + 30, y - 24, x + 60, y + 24, x + 90, y)
        stroke(ctx, hexc("#D8EEF6"), 6, 0.8)
    for k in range(6):                                                         # Carmel ridge
        x, y = 520 + 66 * k, 1170 + 84 * k
        paper_poly(ctx, [(x - 60, y + 40), (x - 8, y - 74), (x + 20, y - 40), (x + 66, y + 40)], "#8CA05E", shadow=0.25, down=False)
    polyline(ctx, [(1100, 1250), (960, 1180), (860, 1110), (740, 1060), (650, 990)], 1, "#4A8CB4", 18)


def gorge(ctx, tq):
    """The narrow way in: a steep hill on the left, a river on the right, wet sand between."""
    pc.paper_sky(ctx, ("#D88A4A", "#EDB26A", "#F8D89A", "#FFF0CC"), seed=431, top=120, span=880)
    pc.disc(ctx, 700, 700, 80, "#FFF6CC")
    pc.torn_layer(ctx, 1060, "#C8A468", seed=432, amp=14, jag=4, shadow=0.25)
    paper_poly(ctx, [(640, 1080), (800, 1080), (980, 1250), (1300, 1600), (1700, 2300), (700, 2300), (760, 1700), (740, 1350)], "#4E94B8", shadow=0.25, down=False)
    for k in range(8):
        y = 1140 + 95 * k
        x = 740 + 40 * k + 20 * math.sin(tq * 3 + k)
        line(ctx, [(x, y), (x + 60 + 12 * k, y)], hexc("#D8F0FA"), 5 + k * 0.6, 0.85)
    paper_poly(ctx, [(-400, 420), (-60, 470), (110, 560), (230, 700), (330, 860), (420, 1080), (380, 1300), (240, 1600), (60, 2300), (-400, 2300)], "#9A7A4E", shadow=0.4, down=False)
    r = random.Random(433)
    for k in range(18):
        x, y = r.uniform(-20, 300), r.uniform(720, 1500)
        line(ctx, [(x, y), (x + r.uniform(40, 90), y + r.uniform(10, 50))], hexc("#6A5030"), r.uniform(5, 9), 0.7)


def town(ctx, tq):
    """Haifa: flat stone houses, domes, an arched gate, the bay behind."""
    pc.paper_sky(ctx, ("#3E8EC0", "#7CBCDA", "#C0E2EA", "#FFF0CC"), seed=441, top=120, span=880)
    pc.disc(ctx, 860, 600, 80, "#FFF2B8")
    pc.torn_layer(ctx, 960, "#4A9CC0", seed=442, amp=5, jag=3, shadow=0.2)
    r = random.Random(443)
    for row, (y, c) in enumerate(((1130, "#E8D2A6"), (1260, "#DCC08A"))):
        x = -80 - 60 * row
        k = 0
        while x < 1180:
            w, h = r.uniform(130, 210), r.uniform(150, 290)
            paper_poly(ctx, [(x, y), (x, y - h), (x + w, y - h), (x + w, y)], mix(hexc(c), (1, 1, 1), r.uniform(0, 0.3)), shadow=0.25, down=False)
            if k % 3 == 1:
                pts = [(x + w / 2 + 0.42 * w * math.cos(math.pi + a * math.pi / 10), y - h + 0.5 * w * math.sin(math.pi + a * math.pi / 10)) for a in range(11)]
                paper_poly(ctx, pts, "#6AA8A0", shadow=0.2, down=False)
            for j in range(2):
                rrect(ctx, x + w * (0.22 + 0.4 * j), y - h * 0.72, w * 0.18, h * 0.26, w * 0.08)
                rgba(ctx, hexc("#5A4028"))
                ctx.fill()
            x += w - 12
            k += 1
    pc.torn_layer(ctx, 1280, "#D8B878", seed=444, amp=8, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1720, "#C09A58", seed=445, amp=10, jag=5, shadow=0.3)


def night(ctx, tq):
    pc.paper_sky(ctx, ("#0A0E22", "#141C3A", "#222E54", "#38466E"), seed=451, top=140, span=1000)
    r = random.Random(452)
    for _ in range(50):
        x, y = r.uniform(0, W), r.uniform(150, 900)
        circle(ctx, x, y, r.uniform(1.5, 4), (1, 0.97, 0.88), 0.4 + 0.5 * abs(math.sin(tq * 2 + x)))
    pc.torn_layer(ctx, 1500, "#2E2A40", seed=453, amp=16, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1720, "#221C2C", seed=454, amp=10, jag=5, shadow=0.35)


def delhi(ctx, tq):
    """A Delhi roundabout: sky, neem trees, a white bungalow, lawn."""
    pc.paper_sky(ctx, ("#5AA8D8", "#94CCE6", "#CFE8EE", "#FFF4DA"), seed=461, top=120, span=900)
    pc.disc(ctx, 180, 640, 76, "#FFF2B8")
    paper_poly(ctx, [(120, 1190), (120, 1000), (960, 1000), (960, 1190)], "#F2E8D4", shadow=0.25, down=False)
    for k in range(9):
        rrect(ctx, 160 + 88 * k, 1040, 46, 130, 22)
        rgba(ctx, hexc("#B0A284"))
        ctx.fill()
    for k, x in enumerate((-10, 1070)):
        line(ctx, [(x, 1240), (x, 1000)], hexc("#5A3A20"), 34)
        r = random.Random(462 + k)
        for j in range(9):
            pc.disc(ctx, x + r.uniform(-130, 130), 900 + r.uniform(-130, 110), r.uniform(70, 110), ("#4E8A3E", "#6AA04A", "#3E7434")[j % 3], lift=5)
    pc.torn_layer(ctx, 1190, "#7CB04E", seed=463, amp=5, jag=3, shadow=0.25)
    pc.torn_layer(ctx, 1640, "#8A8E94", seed=464, amp=5, jag=3, shadow=0.3)
    for k in range(6):
        paper_poly(ctx, [(40 + 200 * k, 1790), (150 + 200 * k, 1790), (146 + 200 * k, 1812), (36 + 200 * k, 1812)], "#F6F0E0", shadow=0.1, edge=False, down=False)


def classroom(ctx, tq):
    ctx.set_source_rgb(*hexc("#F0DCB0"))
    ctx.paint()
    paper_poly(ctx, [(70, 1330), (70, 940), (1010, 940), (1010, 1330)], "#6A4424", shadow=0.3, down=False)
    paper_poly(ctx, [(96, 1304), (96, 966), (984, 966), (984, 1304)], "#25503E", shadow=0.0, edge=False, down=False)
    pc.torn_layer(ctx, 1500, "#C89A5E", seed=471, amp=4, jag=3, shadow=0.3)


# ============================================================ scenes
class Hook(Shot):
    """Frame 0: the machine gun firing at us; GHODE: a line of lancers, horses rearing to go."""
    CUES = {"g": ("GHODE", 0.45)}
    EV = (("0", 0.0, "boom"), ("0", 0.45, "boom"), ("g", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["g"]
        ctx.save()
        if u < 0:
            sx, sy = pc.shake(tq, 0.0, amp=16, decay=2)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.08, clamp(tq / b["g"])), k=0.2)
            plain(ctx, 0.0)
            turk(ctx, 830, 1830, 1.0, tq, seed=2)
            turk(ctx, 1010, 1790, 0.9, tq, seed=3, mood="strain")
            pc.cutout(ctx, lambda: maxim(ctx, 610, 1640, 1.45, tq), edge=6)
            maxim(ctx, 610, 1640, 1.45, tq, fire=0.65 + 0.35 * flick(tq + 0.05, 10)) if flick(tq + 0.05, 10) > 0.2 else None
            streaks(ctx, tq, 60, 1385, -500, 1390, n=5, spread=80, seed=2)
            rocks(ctx, 330, 1800, 900, seed=5)
        else:
            pc.cam(ctx, 540, 1250, lerp(1.16, 1.0, ease(u / 1.0)), k=0.2)
            plain(ctx, 0.0)
            for k, (w, x, y, s, c) in enumerate((("hf_jodh2", 860, 1440, 0.62, 1), ("hf_jodh", 230, 1500, 0.70, 2), ("hf_dalpat", 510, 1780, 1.08, 0))):
                rider(ctx, w, x, y, s, tq, coat=c, run=0.10, seed=k, aim=False, nod=0.05 * math.sin(tq * 5 + k))
            pc.tear_in(ctx, u, col="#D8BC80")
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["SAAMNE", "MACHINE", "GUN"], t + 0.3, red=("MACHINE", "GUN"), size=94, seed=1)
        else:
            pc.label(ctx, 540, 330, ["HAMARE", "PAAS", "GHODE!"], u, red=("GHODE!",), size=100, seed=2)


class Naqsha(Shot):
    """Calendar 23 SEP 1918 over the coast map; HAIFA: the pin and the name."""
    CUES = {"h": ("HAIFA", 0.55)}
    EV = (("0", 0.1, "thud"), ("h", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["h"]
        z = ease(u / 0.7)
        ctx.save()
        pc.cam(ctx, lerp(540, 580, z), 1100, lerp(1.0, 1.12, z), k=0.4 * z)
        coast_map(ctx, tq)
        if u > -0.05:
            pin(ctx, 560, 1010, tq, u=u + 0.05)
            pc.paper_label(ctx, 750, 930, ["HAIFA"], size=100, bg=hexc("#FFF6DC"), red=("HAIFA",), seed=5)
        if u > 0.6:
            pc.paper_label(ctx, 820, 1050, ["ISRAEL", "(AAJ)"], size=44, bg=hexc("#FFF6DC"), seed=6)
        rider(ctx, "hf_mysore", 640, 1870, 0.62, tq, coat=3, run=0.08, aim=False, seed=4)
        ctx.restore()
        k = ease(tq / 0.35)
        pc.cutout(ctx, lambda: calendar(ctx, 250, lerp(100, 560, k), 1.2, "23", "SEP", year="1918", red=True), edge=5)


class Jagah(Shot):
    """PAHAAD, NADI: labels drop on the two walls; RET: close on hooves sinking in wet sand."""
    CUES = {"n": ("NADI", 0.33), "r": ("RET", 0.66)}
    EV = (("0", 0.0, "thud"), ("n", 0.0, "thud"), ("r", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        u, v = tq - b["n"], tq - b["r"]
        ctx.save()
        if v < 0:
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.08, clamp(tq / b["r"])), k=0.2)
            gorge(ctx, tq)
            for k, (x, y) in enumerate(((190, 760), (330, 960))):               # gun pits on the hill
                paper_poly(ctx, [(x - 70, y + 40), (x - 50, y - 20), (x + 40, y - 24), (x + 70, y + 40)], "#4A3A28", shadow=0.25, down=False)
                q = flick(tq, 7, k)
                glow(ctx, x + 66, y - 4, 120 * q, hexc("#FFC45A"), 0.9)
            for k, (w, x, y, s, c) in enumerate((("hf_jodh2", 560, 1330, 0.34, 1), ("hf_jodh", 520, 1470, 0.44, 2), ("hf_dalpat", 540, 1680, 0.60, 0))):
                rider(ctx, w, x, y, s, tq, coat=c, run=0.25, seed=k, aim=False)
        else:
            pc.cam(ctx, 540, 1300, lerp(1.0, 1.08, clamp(v / 1.4)), k=0.2)
            gorge(ctx, tq)
            pc.torn_layer(ctx, 1360, "#D8B878", seed=434, amp=12, jag=4, shadow=0.3)
            sink = 110 * clamp(v / 1.3)
            rider(ctx, "hf_jodh", 500, 1770 + sink, 1.18, tq, coat=3, run=0.45, seed=1, aim=False, mood="strain", nod=-0.14)
            pc.torn_layer(ctx, 1660, "#C09A5E", seed=435, amp=16, jag=6, shadow=0.35)
            for k in range(4):                                                 # ripples of wet sand
                ctx.save()
                ctx.translate(500, 1690)
                ctx.scale(1, 0.16)
                ctx.new_path()
                ctx.arc(0, 0, 150 + 100 * ((tq * 0.8 + k / 4) % 1) * 3, 0, math.tau)
                ctx.restore()
                stroke(ctx, hexc("#8A6A34"), 7, 1 - (tq * 0.8 + k / 4) % 1)
            pc.bits(ctx, tq, n=24, seed=8, cols=("#C09A5E", "#8A6A34"), fall=200, drift=60, size=(8, 18), y0=1300, y1=1750)
            pc.tear_in(ctx, v, col="#C8A468")
        ctx.restore()
        if v < 0:
            pc.label(ctx, 280, 350, ["PAHAAD"], t - 0.05, red=("PAHAAD",), size=104, seed=4)
            pc.label(ctx, 800, 480, ["NADI"], t - b["n"], size=104, bg="#BFE4F4", seed=5)
        else:
            pc.label(ctx, 540, 330, ["DHANSTI", "RET"], v, red=("RET",), size=112, seed=6)


class Daud(Shot):
    """The charge: three lancers at full gallop, dust, tracers coming at them."""
    CUES = {"s": ("SEEDHE", 0.45)}
    EV = (("0", 0.0, "whoosh"), ("s", 0.0, "boom"), ("s", 0.5, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["s"]
        sx, sy = pc.shake(tq, b["s"], amp=20, decay=3)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 540, 1250, lerp(1.0, 1.10, clamp(tq / d)), k=0.2)
        plain(ctx, tq, scroll=tq * 1000)
        go = 90 * clamp(tq / d)
        for k, (w, x, y, s, c) in enumerate((("hf_mysore", 760, 1330, 0.50, 2), ("hf_jodh2", 280, 1400, 0.62, 1))):
            rider(ctx, w, x + go * 0.6, y, s, tq, coat=c, seed=k, aim=u > 0)
        dust(ctx, tq, 1420, a=0.45, seed=5)
        rider(ctx, "hf_jodh", 700 + go * 0.5, 1610, 0.84, tq, coat=3, seed=3, aim=u > 0, mood="strain")
        rider(ctx, "hf_dalpat", 330 + go, 1810, 1.10, tq, coat=0, seed=2, aim=u > 0)
        dust(ctx, tq, 1840, a=0.7, seed=6, speed=1400)
        if u > 0:
            streaks(ctx, tq, 1200, 1000, -150, 1250, n=12, spread=420, seed=7)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["JODHPUR", "LANCERS"], t - 0.1, red=("JODHPUR",), size=106, seed=7)
        else:
            pc.label(ctx, 540, 330, ["GOLIYON", "KI", "TARAF!"], u, red=("GOLIYON",), size=104, seed=8)


class Dalpat(Shot):
    """The Major in front, a flash; SHAHEED: his horse alone at sunset; PAR GHODE: the line gallops on, dark against the sun."""
    CUES = {"s": ("SHAHEED", 0.45), "g": ("GHODE", 0.7)}
    EV = (("0", 0.0, "whoosh"), ("s", -0.75, "boom"), ("g", 0.0, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u, v = tq - b["s"], tq - b["g"]
        hit = tq - (b["s"] - 0.75)
        ctx.save()
        if u < 0:
            sx, sy = pc.shake(tq, b["s"] - 0.75, amp=24, decay=5)
            ctx.translate(sx, sy)
            pc.cam(ctx, 560, 1150, lerp(1.0, 1.10, clamp(tq / b["s"])), k=0.2)
            plain(ctx, tq, scroll=tq * 1000, sunset=0.35)
            rider(ctx, "hf_dalpat", 470, 2030, 1.62, tq, coat=0, seed=2, aim=hit < 0, mood="firm" if hit < 0 else "strain")
            dust(ctx, tq, 1900, a=0.6, seed=6, speed=1400)
            streaks(ctx, tq, 1200, 900, -150, 1150, n=7, spread=300, seed=7)
        elif v < 0:
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.07, clamp(u / 1.6)), k=0.2)
            plain(ctx, 0.0, sunset=1.0)
            rider(ctx, None, 520, 1740, 1.18, tq, coat=0, run=0.0, seed=2, nod=0.62)
            lx = 880
            pc.cutout(ctx, lambda: lance(ctx, lx, 1500, -math.pi / 2, tq * 0.4, 800), edge=4)
        else:
            pc.cam(ctx, 540, 1200, lerp(1.10, 1.0, ease(v / 0.8)), k=0.2)
            plain(ctx, tq, scroll=tq * 1000, sunset=1.0)
            for k, (x, y, s) in enumerate(((800, 1330, 0.52), (380, 1400, 0.62), (740, 1590, 0.82), (300, 1770, 1.0))):
                rider(ctx, ("hf_jodh", "hf_jodh2", "hf_mysore", "hf_jodh")[k], x + 60 * v, y, s, tq, coat=2, seed=k, dark="#2A0E14")
            dust(ctx, tq, 1800, a=0.35, seed=6, speed=1400)
        ctx.restore()
        if 0 < hit < 0.5 and u < 0:
            pc.pulse(ctx, hit / 0.5, a=0.6)
        if u < 0:
            pc.label(ctx, 540, 330, ["MAJOR", "DALPAT", "SINGH"], t - 0.1, red=("DALPAT", "SINGH"), size=94, seed=9)
        elif v >= 0:
            pc.label(ctx, 540, 330, ["GHODE", "NAHI", "RUKE!"], v, red=("NAHI",), size=106, seed=10)


class Jeet(Shot):
    """Mysore Lancers reach the gun on the slope, the crew raises its hands; HAIFA: riders in the town."""
    CUES = {"h": ("HAIFA", 0.55)}
    EV = (("0", 0.0, "whoosh"), ("h", 0.0, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["h"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.06, clamp(tq / b["h"])), k=0.2)
            plain(ctx, 0.0)
            paper_poly(ctx, [(-400, 1600), (200, 1540), (620, 1400), (900, 1290), (1500, 1220)], "#A8905A", shadow=0.35)
            pc.cutout(ctx, lambda: maxim(ctx, 890, 1330, 0.8, tq), edge=5)
            man(ctx, "hf_turk", 990, 1420, 0.66, tq, pose="cheer", mood="fear", flip=True, seed=5, shiver=1.0)
            go = 130 * ease(tq / b["h"])
            rider(ctx, "hf_mysore", 180 + go, 1560, 0.72, tq, coat=1, seed=3)
            rider(ctx, "hf_mysore", 330 + go, 1800, 1.0, tq, coat=2, seed=5)
            dust(ctx, tq, 1830, a=0.6, seed=6, speed=800)
        else:
            pc.cam(ctx, 540, 1200, lerp(1.10, 1.0, ease(u / 0.9)), k=0.2)
            town(ctx, tq)
            for k, (w, x, y, s, c) in enumerate((("hf_jodh2", 860, 1480, 0.56, 1), ("hf_mysore", 250, 1520, 0.62, 2), ("hf_jodh", 560, 1790, 1.04, 3))):
                rider(ctx, w, x, y, s, tq, coat=c, run=0.2, seed=k, cheer=True, mood="smile")
            pc.tear_in(ctx, u, col="#D8B878")
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["MYSORE", "LANCERS"], t - 0.1, red=("MYSORE",), size=106, seed=11)
        else:
            pc.bits(ctx, tq, n=30, seed=12, cols=("#FFD23A", "#FF8A3A", "#FFFFFF"), fall=140, drift=40)
            pc.label(ctx, 540, 330, ["HAIFA", "JEET", "LIYA!"], u, red=("HAIFA",), size=106, seed=12)


class Balidan(Shot):
    """Eight lamps light one by one; SAATH: sixty small paper horses fill the sky above them."""
    CUES = {"g": ("SAATH", 0.5)}
    EV = (("0", 0.0, "tick"), ("0", 0.4, "tick"), ("0", 0.8, "tick"), ("g", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["g"]
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, clamp(tq / d)), k=0.1)
        night(ctx, tq)
        for k in range(8):
            q = clamp((tq - 0.1 * k) / 0.2)
            x, y = 120 + 120 * k, 1610 + 26 * (k % 2)
            if q > 0:
                glow(ctx, x, y - 50, 170, hexc("#FFB44A"), 0.75 * q)

            def lamp(x=x, y=y, q=q):
                form(ctx, [(x - 46, y - 14), (x + 46, y - 14), (x + 26, y + 24), (x - 26, y + 24)], hexc("#D8824A"), hexc("#5A2A10"), (x, y - 14), (x, y + 24), k=0.12, w=1.4)
                if q > 0:
                    h = 54 + 8 * math.sin(tq * 12 + k)
                    form(ctx, [(x - 14, y - 16), (x, y - 16 - h), (x + 14, y - 16)], hexc("#FFF2A0"), hexc("#FF8A1E"), (x, y - 70), (x, y - 16), k=0.12, w=0)
            pc.cutout(ctx, lamp, edge=4)
        if u > 0:
            for k in range(60):
                if u < 0.012 * k:
                    break
                ctx.save()
                ctx.translate(120 + 93 * (k % 10), 700 + 128 * (k // 10))
                ctx.scale(0.12, 0.12)
                fg.silhouette(ctx, lambda: horse(ctx, GREY, 0.3, run=0.9, ph=k * 1.3, saddle=False), hexc("#F4E6C4" if k % 3 else "#E8C88A"))
                ctx.restore()
        ctx.restore()
        pc.label(ctx, 540, 330, ["8", "SAINIK"], t - 0.1, red=("8",), size=112, seed=13)
        if u > 0:
            pc.label(ctx, 540, 480, ["60", "GHODE"], u, red=("60",), size=104, bg="#FFF2D0", seed=14)


class Murti(Shot):
    """Teen Murti: three bronze lancers around a stone pillar; a father points it out to his child."""
    CUES = {"i": ("INHI", 0.5)}
    EV = (("0", 0.0, "whoosh"), ("i", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.12, clamp(tq / d)), k=0.2)
        delhi(ctx, tq)
        for k, (w, h) in enumerate(((760, 90), (620, 80))):
            paper_poly(ctx, [(540 - w / 2, 1640 - 85 * k), (540 - w / 2, 1640 - 85 * k - h), (540 + w / 2, 1640 - 85 * k - h), (540 + w / 2, 1640 - 85 * k)],
                       ("#D8CDB8", "#E8DEC8")[k], shadow=0.3, down=False)
        paper_poly(ctx, [(480, 1480), (490, 760), (540, 690), (590, 760), (600, 1480)], "#EFE6D2", shadow=0.3, down=False)

        def statue(x, y, s, seed):
            p = fg.WHO["hf_jodh"]

            def arms():
                lance(ctx, 150, -560, -math.pi / 2, 0.0, 980)
                fg.sleeve(ctx, p, (88, -676), (160, -600), (150, -640), "fist", -1)
                fg.sleeve(ctx, p, (-88, -676), (-118, -560), (-106, -446), "fist", 1)

            def fn():
                person(ctx, x, y, s, 0.4, "hf_jodh", pose="none", mood="calm", arms=arms)
                ctx.push_group()
                person(ctx, x, y, s, 0.4, "hf_jodh", pose="none", mood="calm", arms=arms)
                pat = ctx.pop_group()
                ctx.set_source_rgba(*hexc("#4E3A22")[:3], 0.80)
                ctx.mask(pat)
            piece(ctx, fn, x, y, 0.0, s=s, w=420, h=1300, seed=seed)
        statue(330, 1482, 0.66, 1)
        statue(740, 1482, 0.66, 2)
        statue(530, 1560, 0.76, 3)
        man(ctx, "hf_boy", 190, 1850, 0.52, tq, pose="salute", mood="smile", seed=8)
        man(ctx, "hf_teacher", 900, 1860, 0.72, tq, pose="point", mood="smile", flip=True, seed=9)
        ctx.restore()
        pc.label(ctx, 540, 330, ["TEEN", "MURTI,", "DILLI"], t - 0.1, red=("TEEN", "MURTI,"), size=96, seed=15)
        petals(ctx, tq, n=14)


class End(Shot):
    """The classroom: the teacher, the boy, HAIFA 1918 in chalk; the poll card."""
    EV = (("0", 0.1, "whoosh"), ("0", 0.9, "tick"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1350, lerp(1.0, 1.06, clamp(tq / d)), k=0.0)
        classroom(ctx, tq)
        text(ctx, "HAIFA 1918", 540, 1030, 84, (0.96, 0.96, 0.9), font=CAPTION_FONT, bold=False)
        paper_card(ctx, 540, 1185, 330, 220, "#F6E8C4")
        rider(ctx, "hf_dalpat", 530, 1284, 0.215, 0.3, coat=1, seed=2)
        man(ctx, "hf_teacher", 860, 2010, 0.92, tq, pose="point", mood="smile", flip=True, seed=9)
        man(ctx, "hf_boy", 215, 2000, 0.76, tq, pose="stand", mood="awe", seed=8)
        ctx.restore()
        ending(__name__, ctx, t, ("SCHOOL MEIN", "PADHI THI?"), at=0.15, options=("HAAN", "NAHI"))


SCENES = [Hook(), Naqsha(), Jagah(), Daud(), Dalpat(), Jeet(), Balidan(), Murti(), End()]
SCENE_CLASSES = {s["key"]: type(o) for s, o in zip(SPEC, SCENES)}

UPLOAD = {
    "titles": [
        "Machine Gun Ke Saamne Ghode! Haifa 1918 Ki Kahani #shorts",
        "Haifa 1918: Jodhpur Lancers Ne Machine Gun Par Kyun Daude? #shorts",
        "Dilli Ke Teen Murti Ka Asli Matlab | Haifa 1918 #shorts",
    ],
    "thumb_text": "GHODE VS MACHINE GUN",
    "queries": ["battle of haifa 1918", "jodhpur lancers haifa", "teen murti history"],
    "description": (
        "Haifa 1918: saamne machine gun, aur hamare paas ghode. Jodhpur Lancers phir bhi seedhe daud pade.\n"
        "23 September 1918 ko Haifa (aaj ka Israel) mein ek taraf Mount Carmel tha, doosri taraf Kishon nadi aur dhansti ret. Major "
        "Dalpat Singh Shekhawat ne Jodhpur Lancers ki agwai ki aur shaheed hue. Mysore Lancers bhi saath lade, aur Haifa jeet liya "
        "gaya. 8 sainik aur 60 ghode is ladai mein shaheed hue. Dilli ka Teen Murti smarak isi cavalry brigade ki yaad mein hai.\n\n"
        "Sources: Battle of Haifa (1918), Dalpat Singh Shekhawat aur Teen Murti Bhavan (Wikipedia).\n\n"
        "Kya aapne ye kahaani school mein padhi thi? Comment mein haan ya nahi likhiye."
    ),
    "tags": ["haifa 1918", "battle of haifa", "jodhpur lancers", "mysore lancers", "major dalpat singh shekhawat", "teen murti",
             "indian cavalry", "world war 1 india", "indian army history", "हाइफा युद्ध", "reality shift"],
    "hashtags": ["#Shorts", "#Haifa1918", "#IndianArmy"],
    "pinned_comment": "8 sainik aur 60 ghode. Teen Murti ke saamne se guzarna to inhe yaad karna. Ye kahaani school mein padhi thi: haan ya nahi?",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1200, 1.0, k=0.0)
    plain(ctx, 0.5, scroll=300, sunset=0.5)
    rider(ctx, "hf_dalpat", 440, 1830, 1.34, 0.42, coat=1, seed=2)
    streaks(ctx, 0.5, 1200, 900, -150, 1150, n=9, spread=300, seed=7)
    dust(ctx, 0.5, 1860, a=0.6, seed=6)
    ctx.restore()
    headline(ctx, (("MACHINE GUN", 200, 170, "#FFFFFF"), ("VS GHODE!", 390, 200, "#FFD23A")))
    pc.grain(ctx)


def main() -> None:
    run("haifa_1918")


if __name__ == "__main__":
    main()
