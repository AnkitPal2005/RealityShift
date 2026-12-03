"""Reality Shift long-form (16:9, ~4:35 min): Pokhran 1998 - Bharat Ne CIA Ke Spy Satellites Ko Kaise Dhokha Diya?

Built to Ask Studio retention data (Longewala 4:41 = 46.7% APV / 2:11 AVD / 2.67% CTR):
- Tight 6 chapters, ~4.5 min total runtime (under 5 min).
- Hook under 25 seconds: opens straight on the 11 May 1998 explosion & CIA shock, then dives into the mission.
- Zero static history/spec lists >30s; every technical fact is woven into the cat-and-mouse timeline.
- Fair non-political debate at the end: A = Scientists & Army night-ops execution, B = Satellite blind-spot strategy.

    python make_long.py pokhran_1998 --kiki-export | --preview | (render)
"""

import math

import cairo

from core.engine import (circle, clamp, ease_in_out, ease_out_back, ease_out_cubic, glow, hexc, lerp, line, rgba,
                         rnd, rrect, text)
from core.longform import H, W
from longform.arjun_tank import tag, big, vignette, dust, flash
from shorts.akashteer import soldier
from shorts.reality_shift import flag
from shorts.thiruparankundram import draw_face

TITLE = "Pokhran 1998: Bharat Ne CIA Ke Spy Satellites Ko Kaise Dhokha Diya?"
MUSIC_STYLE = "pulse"
MUSIC_BPM = 88
MUSIC_SEED = 1998
KIKI_TEMPO = 1.0

GOLD = hexc("#FFC845")
RED = hexc("#FF4040")
CYAN = hexc("#5CE1E6")
SAFFRON = hexc("#FF9933")
GREEN = hexc("#2FBF5B")
STEEL = hexc("#9AA8B8")
OLIVE = hexc("#566442")
SAND = hexc("#D8A866")
SKIN = hexc("#B8845E")
WHITE = (0.95, 0.96, 0.98)
IMPACT = "Impact"
GROUND = 800

HOT = {
    "1998": SAFFRON, "POKHRAN": GOLD, "CIA": RED, "AMERICA": CYAN, "SATELLITE": CYAN,
    "KALAM": SAFFRON, "PRITHVIRAJ": GOLD, "VARDI": OLIVE, "RAAT": GOLD, "DHARTI": RED,
    "SHAKTI": SAFFRON, "BHARAT": SAFFRON, "JAI": SAFFRON, "HIND": GREEN, "A": SAFFRON, "B": CYAN,
}


# ============================================================ scenery & props

def desert_sky(ctx, T, night=0.0, shake=0.0):
    ctx.save()
    if shake:
        ctx.translate(shake * math.sin(T * 58), shake * math.cos(T * 47))
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for p, cn, cd in ((0, "#040814", "#2B5B8C"), (0.6, "#0D1A36", "#8CBDE6"), (1, "#1E2B48", "#F2C98A")):
        a, b = hexc(cn), hexc(cd)
        g.add_color_stop_rgb(p, *(q + (r - q) * (1 - night) for q, r in zip(a, b)))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND + 20)
    ctx.fill()

    if night > 0.25:
        for i in range(95):
            circle(ctx, rnd(i, 7) * W, rnd(i, 9) * 580, 1.4 + 1.4 * rnd(i, 11), WHITE,
                   night * (0.35 + 0.35 * math.sin(T * 2 + i)))
        circle(ctx, 1580, 160, 44, hexc("#E8ECF4"), 0.85 * night)
    else:
        glow(ctx, 1480, 220, 260, hexc("#FFE0A0"), 0.4)
        circle(ctx, 1480, 220, 62, hexc("#FFF2C2"), 0.95)

    # Thar dunes
    for k, (base, amp, cn, cd) in enumerate(((710, 36, "#1E263A", "#B88552"), (765, 24, "#252E44", "#CE9B64"),
                                            (805, 16, "#2D3650", "#DFB178"))):
        ctx.move_to(0, H)
        for x in range(0, W + 40, 40):
            ctx.line_to(x, base + amp * math.sin(x * 0.004 + k * 1.6))
        ctx.line_to(W, H)
        ctx.close_path()
        a, b = hexc(cn), hexc(cd)
        rgba(ctx, tuple(q + (r - q) * (1 - night) for q, r in zip(a, b)))
        ctx.fill()
    ctx.restore()


def spy_satellite(ctx, x, y, s, T, scan=True, alert=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if scan:
        c = RED if alert else GREEN
        ctx.move_to(0, 24)
        ctx.line_to(-260, 560)
        ctx.line_to(260, 560)
        ctx.close_path()
        rgba(ctx, c, 0.16 + 0.06 * math.sin(T * 6))
        ctx.fill()
    # Solar panels
    rgba(ctx, hexc("#1E4E8C"), 0.96)
    rrect(ctx, -180, -24, 120, 48, 6)
    ctx.fill()
    rrect(ctx, 60, -24, 120, 48, 6)
    ctx.fill()
    # Core bus + lens
    rgba(ctx, GOLD, 0.95)
    rrect(ctx, -45, -34, 90, 68, 10)
    ctx.fill()
    circle(ctx, 0, 28, 18, CYAN if not alert else RED, 0.95)
    ctx.restore()


def kalam_figure(ctx, x, y, s, T, uniform=True, pose="stand"):
    """Full-body Dr. Kalam in Army uniform (Major General Prithviraj) with legs, boots, hands & smiling face."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    col = OLIVE if uniform else hexc("#2B3448")
    pant = hexc("#354028") if uniform else hexc("#1E293B")
    boot = hexc("#1A1A1A")
    skin = SKIN

    # Legs & boots (feet sit at y=0)
    for sx in (-24, 24):
        rgba(ctx, pant, 1.0)
        rrect(ctx, sx - 16, -135, 32, 112, 8)
        ctx.fill()
        rgba(ctx, boot, 1.0)
        rrect(ctx, sx - 18, -28, 38, 28, 8)
        ctx.fill()

    # Arms + hands
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        ax0, ay0 = side * 54, -278
        if pose == "salute" and side == 1:
            ax1, ay1 = side * 82, -320
            ax2, ay2 = side * 52, -365
        else:
            ax1, ay1 = side * 74, -210
            ax2, ay2 = side * 68, -148
        rgba(ctx, col, 1.0)
        ctx.set_line_width(24)
        ctx.move_to(ax0, ay0)
        ctx.line_to(ax1, ay1)
        ctx.line_to(ax2, ay2)
        ctx.stroke()
        # Hand
        circle(ctx, ax2, ay2, 13, skin, 1.0)

    # Torso / Army jacket
    rgba(ctx, col, 1.0)
    rrect(ctx, -56, -295, 112, 168, 16)
    ctx.fill()
    # Belt & buckle
    rgba(ctx, hexc("#1E2418"), 1.0)
    ctx.rectangle(-56, -165, 112, 16)
    ctx.fill()
    rgba(ctx, GOLD, 0.95)
    rrect(ctx, -14, -167, 28, 20, 4)
    ctx.fill()
    # Collar, pockets & shoulder epaulets
    rgba(ctx, hexc("#39442B") if uniform else hexc("#1E293B"), 1.0)
    ctx.move_to(-24, -295)
    ctx.line_to(0, -245)
    ctx.line_to(24, -295)
    ctx.close_path()
    ctx.fill()
    for sx in (-34, 34):
        rrect(ctx, sx - 16, -245, 32, 26, 4)
        rgba(ctx, hexc("#465335"), 1.0)
        ctx.fill()
        # Shoulder star
        circle(ctx, sx + (8 if sx > 0 else -8), -292, 6, GOLD, 0.95)

    # Expressive face with warm confident smile
    draw_face(ctx, 0, -346, 44, skin, T, mood="calm", stubble=False, moustache=False)
    # Silver hair on TOP of head (pi -> 0)
    rgba(ctx, hexc("#CBD5E1"), 1.0)
    ctx.arc(0, -356, 45, math.pi, 0)
    ctx.close_path()
    ctx.fill()
    if uniform:
        # Army peaked cap + golden emblem
        rgba(ctx, OLIVE, 1.0)
        rrect(ctx, -48, -412, 96, 32, 8)
        ctx.fill()
        rgba(ctx, hexc("#1E293B"), 1.0)
        rrect(ctx, -42, -382, 84, 12, 4)
        ctx.fill()
        circle(ctx, 0, -396, 8, GOLD, 0.95)
    ctx.restore()


def cia_analyst(ctx, x, y, s, T, alert=False):
    """Seated CIA analyst at a glowing console with full head, torso, arms & hands."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Chair back
    rgba(ctx, hexc("#1E293B"), 1.0)
    rrect(ctx, -38, -155, 76, 110, 12)
    ctx.fill()
    # Shirt & tie
    rgba(ctx, hexc("#CBD5E1"), 1.0)
    rrect(ctx, -36, -130, 72, 95, 10)
    ctx.fill()
    rgba(ctx, RED if alert else hexc("#2563EB"), 1.0)
    ctx.move_to(-6, -130)
    ctx.line_to(6, -130)
    ctx.line_to(0, -70)
    ctx.close_path()
    ctx.fill()
    # Arms reaching to desk
    rgba(ctx, hexc("#CBD5E1"), 1.0)
    ctx.set_line_width(18)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        ctx.move_to(side * 34, -118)
        ctx.line_to(side * 44, -65)
        ctx.stroke()
        circle(ctx, side * 44, -62, 10, hexc("#D8AC8A"), 1.0)
    draw_face(ctx, 0, -172, 32, hexc("#D8AC8A"), T, mood="stern" if alert else "calm", glasses=True)
    rgba(ctx, hexc("#3E2723"), 1.0)
    ctx.arc(0, -182, 32, math.pi, 0)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


# ============================================================ shots

def shot_blast(ctx, S, night=0.0, blast=1.0, stamp=""):
    shake = 12 * blast * max(0.0, math.sin(S.t * 18))
    desert_sky(ctx, S.T, night=night, shake=shake)
    if blast > 0.2:
        glow(ctx, W / 2, GROUND - 20, 420 * blast, SAND, 0.45)
        circle(ctx, W / 2, GROUND + 10, 130 * blast, hexc("#E8C48E"), 0.75)
    for i in range(4):
        soldier(ctx, 260 + i * 110, GROUND + 40, 0.42, S.T + i, pose="stand")
    if stamp:
        tag(ctx, stamp, W / 2, 180, RED, 54)
    vignette(ctx, 0.45)


def shot_cia(ctx, S, alert=False, label="CIA LANGLEY HQ"):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#060B16"))
    g.add_color_stop_rgb(1, *hexc("#111B2E"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    # Monitor wall + radar grid
    for i in range(3):
        mx = 180 + i * 540
        rrect(ctx, mx, 175, 460, 290, 16)
        rgba(ctx, hexc("#121D32"), 1.0)
        ctx.fill()
        rgba(ctx, RED if alert else CYAN, 0.85)
        ctx.set_line_width(4)
        ctx.stroke()
        # Grid lines inside screen
        rgba(ctx, RED if alert else CYAN, 0.14)
        ctx.set_line_width(1.5)
        for gx in range(mx + 40, mx + 440, 60):
            line(ctx, [(gx, 185), (gx, 455)], RED if alert else CYAN, 1.2, 0.14)
        text(ctx, "ALERT: POKHRAN!" if alert else "SCAN: ALL CLEAR", mx + 230, 315, 34,
             RED if alert else GREEN, font=IMPACT)
        cia_analyst(ctx, mx + 230, 740, 1.05, S.T, alert=alert)
    # Control desk
    rgba(ctx, hexc("#1E293B"), 1.0)
    rrect(ctx, 120, 690, 1680, 160, 18)
    ctx.fill()
    tag(ctx, label, W / 2, 105, RED if alert else CYAN, 44)
    vignette(ctx, 0.4)


def shot_sat(ctx, S, night=0.0, blind=False):
    desert_sky(ctx, S.T, night=night)
    sx = 320 + (S.t / 5.0) * 1100
    spy_satellite(ctx, sx % (W + 200) - 100, 190, 1.15, S.T, scan=not blind, alert=False)
    if blind:
        tag(ctx, "BLIND SPOT WINDOW", W / 2, 140, GOLD, 48)
    else:
        tag(ctx, "US SPY SATELLITE OVERHEAD", W / 2, 140, GREEN, 44)
    vignette(ctx, 0.4)


def shot_night_ops(ctx, S, camo=False):
    desert_sky(ctx, S.T, night=1.0)
    # Shaft & crane outline
    rrect(ctx, W / 2 - 90, GROUND - 160, 180, 170, 10)
    rgba(ctx, hexc("#334155") if not camo else hexc("#4A4234"), 0.95)
    ctx.fill()
    for i in range(5):
        soldier(ctx, 380 + i * 240, GROUND + 40, 0.44, S.T + i, pose="point" if i % 2 else "stand")
    tag(ctx, "CAMOUFLAGE RESTORED" if camo else "NIGHT SHIFT: 58TH ENGINEERS", W / 2, 150,
        SAFFRON if not camo else GOLD, 46)
    vignette(ctx, 0.45)


def shot_kalam(ctx, S, label="MAJOR GENERAL PRITHVIRAJ"):
    desert_sky(ctx, S.T, night=0.2)
    kalam_figure(ctx, W / 2, GROUND + 85, 1.15, S.T, uniform=True, pose="salute")
    tag(ctx, label, W / 2, 160, SAFFRON, 48)
    vignette(ctx, 0.4)


def shot_podium(ctx, S):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#0E172A"))
    g.add_color_stop_rgb(1, *hexc("#1E293B"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    flag(ctx, W / 2 - 140, 220, 280, 180, "in", S.T)
    big(ctx, "OPERATION SHAKTI", W / 2, 540, 120, SAFFRON)
    text(ctx, "11 MAY 1998 — INDIA ANNOUNCES TO THE WORLD", W / 2, 660, 42, GOLD, font=IMPACT)
    vignette(ctx, 0.45)


def shot_title(ctx, S):
    desert_sky(ctx, S.T, night=0.6)
    spy_satellite(ctx, 1450, 220, 1.1, S.T, scan=True, alert=True)
    big(ctx, "POKHRAN 1998", W / 2, 420, 148, GOLD)
    text(ctx, "HOW INDIA FOOLED THE CIA", W / 2, 545, 52, WHITE, font=IMPACT)
    vignette(ctx, 0.5)


def shot_split(ctx, S, lit=""):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#080E1A"))
    g.add_color_stop_rgb(1, *hexc("#141E30"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    line(ctx, [(W / 2, 160), (W / 2, 900)], WHITE, 4, 0.4)
    # Left A
    kalam_figure(ctx, W * 0.25, 810, 0.95, S.T, uniform=True, pose="salute")
    tag(ctx, "A: SCIENTISTS & ARMY OPS", W * 0.25, 210, SAFFRON if lit != "b" else STEEL, 38)
    # Right B
    spy_satellite(ctx, W * 0.75, 430, 1.15, S.T, scan=True, alert=True)
    tag(ctx, "B: SATELLITE BLIND-SPOT PLAN", W * 0.75, 210, CYAN if lit != "a" else STEEL, 38)
    vignette(ctx, 0.4)


def shot_finale(ctx, S):
    desert_sky(ctx, S.T, night=0.15)
    flag(ctx, W / 2 - 110, GROUND - 260, 220, 140, "in", S.T)
    big(ctx, "JAI HIND", W / 2, 260, 150, SAFFRON)
    text(ctx, "REALITY SHIFT", W / 2, 390, 40, WHITE, font="Consolas")
    vignette(ctx, 0.45)


# ============================================================ script (~4:35 min, 6 chapters)

CHAPTERS = [
    {"key": "hook", "title": "CIA KO KAISE DHOKHA MILA", "lines": [
        ("ग्यारह मई उन्नीस सौ अठानवे की दोपहर तीन बजकर पैंतालीस मिनट पर पोखरण की धरती हिल उठी।",
         "11 MAY 1998 DOPAHAR 3:45 PAR POKHRAN KI DHARTI HIL UTHI", shot_blast, dict(blast=1.0, stamp="11 MAY 1998")),
        ("भारत ने एक साथ तीन परमाणु धमाके कर दिए।",
         "BHARAT NE EK SAATH TEEN PARMANU DHAMAKE KAR DIYE", shot_blast, dict(blast=0.7)),
        ("और अमेरिका की सबसे ताकतवर खुफिया एजेंसी सीआईए को भनक तक नहीं लगी।",
         "AUR AMERICA KI CIA KO BHANAK TAK NAHI LAGI", shot_cia, dict(alert=True, label="CIA BLINDSIDED")),
        ("उनके करोड़ों डॉलर के जासूसी सैटेलाइट चौबीस घंटे पोखरण पर नजर रखे थे।",
         "UNKE SPY SATELLITE 24 GHANTE POKHRAN PAR NAZAR RAKHE THE", shot_sat, dict(night=0.0, blind=False)),
        ("तो फिर भारत ने दुनिया की सबसे बड़ी आंख को कैसे अंधा किया।",
         "TO BHARAT NE DUNIYA KI SABSE BADI AANKH KO KAISE ANDHA KIYA", shot_title, {}),
    ]},
    {"key": "satellites", "title": "AASMAAN MEIN JAASOOS AANKH", "lines": [
        ("उन्नीस सौ पचानवे में अमेरिका ने भारत की पिछली तैयारी पकड़ ली थी।",
         "1995 MEIN AMERICA NE BHARAT KI PICHHLI TAIYARI PAKAD LI THI", shot_cia, dict(alert=False, label="1995: CAUGHT")),
        ("उस समय अमेरिकी जासूसी सैटेलाइटों ने रेगिस्तान में नई हलचल की तस्वीरें खींच ली थीं।",
         "US SPY SATELLITES NE REGISTAAN MEIN NAYI HALCHAL DEKH LI THI", shot_sat, dict(night=0.0, blind=False)),
        ("सैटेलाइट इतने साफ थे कि वे रेगिस्तान में गाड़ियों के टायर के निशान तक पढ़ लेते थे।",
         "SATELLITE REGISTAAN MEIN TYRE KE NISHAN TAK PADH LETE THE", shot_sat, dict(night=0.0, blind=False)),
        ("इसलिए इस बार भारत ने तय किया कि सीधी गलती दोबारा नहीं दोहराई जाएगी।",
         "IS BAAR BHARAT NE TAY KIYA KI GALTI DOBARA NAHI HOGI", shot_cia, dict(alert=False, label="NEW STRATEGY")),
        ("सबसे पहले इन अमेरिकी सैटेलाइट के गुजरने का पूरा टाइम टेबल निकाला गया।",
         "SABSE PEHLE SATELLITE KE GUZARNE KA TIME TABLE NIKALA GAYA", shot_sat, dict(night=0.5, blind=True)),
        ("पता चला कि रात में कुछ घंटे ऐसे आते हैं जब कोई बड़ा सैटेलाइट ऊपर नहीं होता।",
         "RAAT MEIN KUCHH GHANTE KOI BADA SATELLITE OOPAR NAHI HOTA THA", shot_sat, dict(night=1.0, blind=True)),
        ("यहीं से ऑपरेशन शक्ति का असली खेल शुरू हुआ।",
         "YAHIN SE OPERATION SHAKTI KA ASLI KHEL SHURU HUA", shot_night_ops, dict(camo=False)),
    ]},
    {"key": "nightops", "title": "RAAT KA CHAKRAVYUH", "lines": [
        ("तय हुआ कि पोखरण में कोई भी बड़ा काम दिन के उजाले में नहीं होगा।",
         "TAY HUA KI POKHRAN MEIN KOI BADA KAAM DIN MEIN NAHI HOGA", shot_night_ops, dict(camo=False)),
        ("जैसे ही सूरज ढलता भारतीय सेना की अट्ठावनवीं इंजीनियर रेजिमेंट मैदान में उतरती।",
         "SURAJ DHALTE HI ARMY KI 58TH ENGINEER REGIMENT MAIDAN MEIN UTARTI", shot_night_ops, dict(camo=False)),
        ("पूरी रात भारी मशीनों से गहरे गड्ढे खोदे जाते और मोटे तार बिछाए जाते।",
         "POORI RAAT BHAARI MACHINON SE GAHRE GADDHE KHODE JAATE", shot_night_ops, dict(camo=False)),
        ("हर गड्ढे को एक साधारण नाम दिया गया ताकि रेडियो पर किसी को शक न हो।",
         "HAR GADDHE KO EK SAADHARAN NAAM DIYA GAYA", shot_night_ops, dict(camo=False)),
        ("और सुबह सैटेलाइट आने से ठीक पहले हर मशीन वापस छिपा दी जाती।",
         "SUBAH SATELLITE AANE SE PEHLE HAR MACHINE CHHIPA DI JAATI", shot_night_ops, dict(camo=True)),
        ("यहां तक कि खोदी गई रेत को भी ऊपर से बराबर करके जालियों से ढक दिया जाता।",
         "KHODI GAYI RET KO BHI JALIYON SE DHAK DIYA JAATA", shot_night_ops, dict(camo=True)),
        ("ताकि ऊपर से देखने पर लगे कि नीचे सिर्फ एक खाली अभ्यास मैदान है।",
         "TAAKI OOPAR SE SIRF KHALI MAIDAN DIKHE", shot_sat, dict(night=0.0, blind=False)),
    ]},
    {"key": "prithviraj", "title": "MAJOR GENERAL PRITHVIRAJ", "lines": [
        ("धोखा सिर्फ मशीनों का नहीं था बल्कि इंसानों का भी था।",
         "DHOKHA SIRF MACHINON KA NAHI BALKI INSAANON KA BHI THA", shot_kalam, dict(label="COVER IDENTITY")),
        ("डॉक्टर एपीजे अब्दुल कलाम और बाकी वैज्ञानिक अपने सफेद कोट उतारकर सेना की वर्दी पहनते थे।",
         "DR KALAM AUR VAIGYANIK SENA KI VARDI PEHANTE THE", shot_kalam, dict(label="SENA KI VARDI")),
        ("कलाम साहब का कोड नाम रखा गया मेजर जनरल पृथ्वीराज।",
         "KALAM SAHAB KA CODE NAAM THA MAJOR GENERAL PRITHVIRAJ", shot_kalam, dict(label="MAJ GEN PRITHVIRAJ")),
        ("रेगिस्तान में हर वैज्ञानिक सैनिकों की तरह बात करता और उन्हीं के बीच रहता।",
         "REGISTAAN MEIN HAR VAIGYANIK SAINIKON KI TARAH REHTA THA", shot_night_ops, dict(camo=False)),
        ("ताकि अगर किसी की नजर पड़े भी तो लगे कि यहां सिर्फ सेना की रूटीन गश्त चल रही है।",
         "TAAKI LAGE SIRF SENA KI ROUTINE GASHT CHAL RAHI HAI", shot_night_ops, dict(camo=False)),
        ("सीआईए के एनालिस्ट हफ्तों तक तस्वीरें देखते रहे पर उन्हें कुछ भी अजीब नहीं दिखा।",
         "CIA KE ANALYST HAFTE BHAR DEKHTE RAHE PAR KUCHH NAHI DIKHA", shot_cia, dict(alert=False, label="CIA: NOTHING FOUND")),
    ]},
    {"key": "detonation", "title": "11 MAY KA DHAMAKA", "lines": [
        ("ग्यारह मई की सुबह तक आखिरी तैयारी पूरी हो चुकी थी।",
         "11 MAY KI SUBAH TAK AAKHRI TAIYARI POORI HO CHUKI THI", shot_night_ops, dict(camo=True)),
        ("दोपहर तीन बजकर पैंतालीस मिनट पर एक साथ तीन परीक्षण किए गए।",
         "DOPAHAR 3:45 PAR EK SAATH TEEN PARIKSHAN KIYE GAYE", shot_blast, dict(blast=1.0, stamp="OPERATION SHAKTI")),
        ("धमाके की ताकत इतनी थी कि रेगिस्तान की जमीन किसी समंदर की लहर की तरह ऊपर उठी।",
         "DHAMAKE SE REGISTAAN KI ZAMEEN LAHAR KI TARAH OOPAR UTHI", shot_blast, dict(blast=0.9, stamp="SEISMIC WAVE")),
        ("दिलचस्प बात ये है कि धमाके के बाद भी अमेरिका को खबर भारत की अपनी घोषणा से लगी।",
         "AMERICA KO KHABAR BHARAT KI APNI GHOSHNA SE LAGI", shot_podium, {}),
        ("दो दिन बाद तेरह मई को भारत ने दो और छोटे परीक्षण करके दुनिया को चौंका दिया।",
         "13 MAY KO DO AUR PARIKSHAN KARKE DUNIYA KO CHAUKAA DIYA", shot_blast, dict(blast=0.8, stamp="13 MAY: +2 TESTS")),
        ("अमेरिकी खुफिया तंत्र ने बाद में खुद माना कि यह उनकी सबसे बड़ी नाकामी थी।",
         "US INTELLIGENCE NE KHUD MAANA YE UNKI BADI NAKAAMI THI", shot_cia, dict(alert=True, label="INTELLIGENCE FAILURE")),
    ]},
    {"key": "debate", "title": "ASLI CREDIT KISKO", "lines": [
        ("ऑपरेशन शक्ति ने साबित किया कि दिमाग और अनुशासन किसी भी तकनीक को मात दे सकता है।",
         "DIMAAG AUR ANUSHASAN KISI BHI TECHNIQUE KO MAAT DE SAKTA HAI", shot_split, {}),
        ("अब आपसे एक सीधा सवाल है।",
         "AB AAPSE EK SEEDHA SAWAAL HAI", shot_split, {}),
        ("इस मिशन की सफलता का सबसे बड़ा श्रेय किसे जाता है।",
         "IS MISSION KI SAFALTA KA SABSE BADA SHREY KISE JAATA HAI", shot_split, {}),
        ("ए यानी रात भर मेहनत और वेश बदलने वाले वैज्ञानिक और भारतीय सेना।",
         "A: RAAT BHAR MEHNAT KARNE WALE VAIGYANIK AUR SENA", shot_split, dict(lit="a")),
        ("या बी यानी सीआईए के सैटेलाइट का ब्लाइंड स्पॉट पकड़ने वाली रणनीति।",
         "B: SATELLITE BLIND SPOT PAKADNE WALI RANNITI", shot_split, dict(lit="b")),
        ("कमेंट में ए या बी लिखो और अपनी वजह भी बताओ।",
         "COMMENT MEIN A YA B LIKHO AUR APNI VAJAH BATAO", shot_finale, {}),
    ]},
]

SOURCES = [
    "Wikipedia - Pokhran-II (Operation Shakti, 11 & 13 May 1998, 58th Engineer Regiment, camouflage against US spy satellites).",
    "Wikipedia - A. P. J. Abdul Kalam (code name 'Major General Prithviraj' during Pokhran-II).",
    "US Intelligence Community / CIA post-test review reports acknowledging failure to detect 1998 Indian nuclear tests prior to announcement.",
]

UPLOAD = {
    "title": TITLE,
    "description": """
11 May 1998 ko 3:45 PM par Pokhran ki dharti hil uthi — aur America ki CIA ko apne spy satellites ke bawajood bhanak tak nahi lagi.

Is 4.5-minute video mein jaaniye:
- 1995 mein pakde jaane ke baad Bharat ne apni strategy kaise badli
- US spy satellites ka blind-spot time table kaise nikala gaya
- 58th Engineer Regiment aur scientists ka night-ops camouflage
- Dr. APJ Abdul Kalam ka "Major General Prithviraj" cover
- 11 & 13 May 1998 ka Operation Shakti aur CIA ki haar

Aapka verdict kya hai? Comment mein A ya B likho!
- A = Scientists aur Indian Army ki night-ops mehnat
- B = Satellite blind-spot pakadne wali intelligence strategy

Sources:
- Pokhran-II / Operation Shakti historical archives
- Dr. A. P. J. Abdul Kalam biography & defence records
""",
    "hashtags": "#Pokhran1998 #OperationShakti #APJAbdulKalam #IndianArmy #RealityShift",
    "tags": [
        "pokhran 1998", "operation shakti", "india fooled cia", "apj abdul kalam major general prithviraj",
        "pokhran nuclear test story", "cia spy satellite india", "indian army pokhran", "reality shift",
    ],
    "pinned": (
        "Seedha sawaal: Pokhran 1998 mein CIA ko dhokha dene ka sabse bada credit kisko? "
        "A = Scientists & Army ka night-ops camouflage, ya B = Satellite blind-spot pakadne wali strategy? "
        "Comments mein A ya B likho!"
    ),
}


def thumbnail(ctx):
    desert_sky(ctx, 1.0, night=0.35)
    # Desert dust dome / blast glow behind
    glow(ctx, 980, GROUND, 340, SAND, 0.5)
    circle(ctx, 980, GROUND + 10, 115, hexc("#E8C48E"), 0.8)
    spy_satellite(ctx, 1460, 260, 1.25, 1.0, scan=True, alert=True)
    kalam_figure(ctx, 420, GROUND + 140, 1.25, 1.0, uniform=True, pose="salute")
    vignette(ctx, 0.5)
    g = cairo.LinearGradient(0, 0, 0, H * 0.45)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g)
    ctx.paint()
    big(ctx, "CIA KO DHOKHA!", W / 2, 160, 168, GOLD)
    rrect(ctx, W / 2 - 430, 290, 860, 115, 16)
    rgba(ctx, RED)
    ctx.fill()
    text(ctx, "POKHRAN 1998 KA RAAZ", W / 2, 348, 78, WHITE, font=IMPACT, stroke=(0.3, 0, 0), stroke_w=4)
