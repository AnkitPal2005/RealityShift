"""28 Din, 28 Geeta Niyam - Day 23: Akelepan Se Kaise Baahar Niklein (~57 s, 8 scenes). PAPER CUT-OUT, sigma story.

Slot: Thu 24 Dec 2026 (Divya Rahasya Geeta Niyam). Day 22 ended with "kal ka geeta niyam, akelepan se baahar kaise
niklein" - this episode answers it with the katha of Meerabai of Chittor (Gita 6.30: "tasyaham na pranashyami").

Rebuilt 23 Dec 2026 to the Geeta 22 standard: one concrete katha with real people, places and props instead of the
template version (a made-up girl in front of coloured stripes). Six backdrops drawn as paper set pieces, eight
distinct characters with their own heads, camera + motion inside every shot, no subtitles, FULL_BLEED.

  1. hook   - Chittor gate: Meera stands as the great spiked doors slam shut behind her; a dasi slides a gold cup in;
              push in on the cup, green fumes: VISH
  2. mahal  - Chittor at dusk (Vijay Stambh, ramparts) -> palace temple: Meera dances before the Giridhar murti;
              Rana storms in pointing, push in on his angry face
  3. taane  - Zenana hall of arches and jaalis: Udabai taunts, a courtier turns his back and walks off; pull back to
              Meera alone in the huge empty hall
  4. pyala  - Moonlit chamber: Meera sits with her ektara; the dasi brings the cup on a thaal ("charanamrit");
              close on the frightened dasi, then on Meera's calm eyes, insert of the cup: VISH
  5. shlok  - Gold: GEETA 6.30, Shri Krishna rises behind her; push into the cup - Giridhar's face in it
  6. vish   - She drinks, smiling (dasi gasps) -> morning temple: Meera sings with the ektara, Rana and Udabai stand
              stunned in the door; gold burst: VISH BANA AMRIT
  7. raah   - The road out of Chittor: Meera walks with the ektara, a sadhu with kartal and a villager with a dholak
              join, then a whole crowd; pull back wide
  8. ant    - Vrindavan ghat at dusk: Meera in namaste, Krishna with the flute; takeaway, the question, the
              next-episode tease; loops to 1
"""

import math
from pathlib import Path
import random
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core import hastinapur as hp
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.devta import gem
from core.engine import circle, ease_in_out, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, smooth, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A

# ============================================================ settings
TOPIC = "28 DIN 28 GEETA NIYAM DAY 23 AKELEPAN SE KAISE BAAHAR NIKLEIN"
OUTPUTS = {"edge": "geeta_niyam_23_akelapan_short.mp4", "files": "geeta_niyam_23_akelapan_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 72
MUSIC_SEED = 2324
MUSIC_VOLUME = 0.13          # the user adds their own music on the phone: keep the bed modest
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles (user, 22 Dec 2026): torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavad Gita 6.30: 'yo mam pashyati sarvatra sarvam cha mayi pashyati, tasyaham na pranashyami sa cha me na "
    "pranashyati' - one who sees Me everywhere and sees everything in Me, I am never lost to him, nor is he lost to Me.",
    "Nabhadas, Bhaktamal (c. 1600), chhappay on Meera: she left the shame of the world and the chains of her clan to "
    "worship Giridhar; the wicked tried to end her life, yet not a hair was harmed - she drank the poison like nectar "
    "('garal amrit jyon piyo'). Priyadas's Bhaktirasabodhini commentary (1712) tells the cup sent as charanamrit.",
    "Meerabai's own padas: 'Mere to Giridhar Gopal, doosro na koi' and 'vish ka pyala Rana bhejya, peevat Meera "
    "haansi re'. Udabai (Rana's sister) taunting her is from the folk padas and Rajasthani tradition; Meera was married "
    "into the Sisodia house of Mewar (Chittor) and, after her husband Bhojraj died, was persecuted by Rana "
    "Vikramaditya. Devotional tradition, retold.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Chittor gate slams shut behind Meera; a dasi slides in a gold cup; push in on green fumes",
     "vo": [("punch", [("पूरे महल ने एक रानी से रिश्ता तोड़ दिया।", "POORE MAHAL NE EK RAANI SE RISHTA TOD DIYA."),
                       ("फिर राणा ने उसे एक प्याला भेजा—", "PHIR RAANA NE USE EK PYAALA BHEJA—"),
                       ("उसमें विष था।", "USMEIN VISH THA.")], 0.10)]},
    {"key": "mahal", "text": "", "visual": "Chittor at dusk -> palace temple: Meera dances before Giridhar; Rana storms in",
     "vo": [("tell", [("ये थीं चित्तौड़ की रानी मीरा।", "YE THEEN CHITTOD KI RAANI MEERA."),
                      ("पति के जाने के बाद,", "PATI KE JAANE KE BAAD,"),
                      ("वो मंदिर में गिरधर के आगे नाचती थीं।", "WO MANDIR MEIN GIRDHAR KE AAGE NAACHTI THEEN."),
                      ("राणा को ये अपमान लगा।", "RAANA KO YE APMAAN LAGA.")], 0.08)]},
    {"key": "taane", "text": "", "visual": "Zenana hall: Udabai taunts, a courtier turns away; pull back to Meera alone",
     "vo": [("build", [("ननद ऊदा ने ताने मारे,", "NANAD OODA NE TAANE MAARE,"),
                       ("रिश्तेदारों ने मुंह मोड़ लिया।", "RISHTEDAARON NE MUNH MOD LIYA."),
                       ("भरे महल में,", "BHARE MAHAL MEIN,"),
                       ("मीरा बिल्कुल अकेली थीं।", "MEERA BILKUL AKELI THEEN.")], 0.08)]},
    {"key": "pyala", "text": "", "visual": "Moonlit chamber: dasi brings the cup on a thaal; close on her fear, Meera's calm, the cup",
     "vo": [("low", [("एक शाम दासी सोने का प्याला लाई।", "EK SHAAM DAASI SONE KA PYAALA LAAYI."),
                     ("बोली— राणा जी ने चरणामृत भेजा है।", "BOLI— RAANA JI NE CHARANAAMRIT BHEJA HAI."),
                     ("मीरा जानती थीं,", "MEERA JAANTI THEEN,"),
                     ("इसमें विष है।", "ISMEIN VISH HAI.")], 0.08)]},
    {"key": "shlok", "text": "", "visual": "Gold: GEETA 6.30, Krishna rises behind her; push into the cup, Giridhar's face in it",
     "vo": [("awe", [("गीता कहती है—", "GEETA KEHTI HAI—"),
                     ("जो मुझे हर जगह देखता है,", "JO MUJHE HAR JAGAH DEKHTA HAI,"),
                     ("मैं उससे कभी ओझल नहीं होता।", "MAIN USSE KABHI OJHAL NAHI HOTA."),
                     ("मीरा ने प्याले में भी गिरधर को देखा।", "MEERA NE PYAALE MEIN BHI GIRDHAR KO DEKHA.")], 0.08)]},
    {"key": "vish", "text": "", "visual": "She drinks smiling -> morning temple: she sings, Rana and Udabai stunned; VISH BANA AMRIT",
     "vo": [("punch", [("और मुस्कुराकर पी गईं।", "AUR MUSKURAAKAR PEE GAYIN."),
                       ("सुबह पूरा महल हैरान था—", "SUBAH POORA MAHAL HAIRAAN THA—"),
                       ("मीरा मंदिर में गा रही थीं।", "MEERA MANDIR MEIN GA RAHI THEEN."),
                       ("विष, अमृत बन चुका था।", "VISH, AMRIT BAN CHUKA THA.")], 0.10)]},
    {"key": "raah", "text": "", "visual": "Road out of Chittor: a sadhu and a villager join her, then a crowd; pull back wide",
     "vo": [("tell", [("फिर मीरा ने महल छोड़ दिया।", "PHIR MEERA NE MAHAL CHHOD DIYA."),
                      ("इकतारा लेकर निकलीं, तो गांव-गांव लोग जुड़ते गए।", "IKTAARA LEKAR NIKLEEN, TO GAANV-GAANV LOG JUDTE GAYE."),
                      ("जिसे महल ने अकेला छोड़ा,", "JISE MAHAL NE AKELA CHHODA,"),
                      ("उसके भजन आज भी करोड़ों लोग गाते हैं।", "USKE BHAJAN AAJ BHI KARODON LOG GAATE HAIN.")], 0.08)]},
    {"key": "ant", "text": "", "visual": "Vrindavan ghat at dusk: Meera in namaste, Krishna with flute; question; next-episode tease; loop",
     "vo": [("warm", [("अकेलापन लोगों के जाने से नहीं आता,", "AKELAPAN LOGON KE JAANE SE NAHI AATA,"),
                      ("भगवान को भूलने से आता है।", "BHAGWAN KO BHOOLNE SE AATA HAI.")], 0.08),
            ("ask", [("आप अकेले होते हैं, तो किसे याद करते हैं?", "AAP AKELE HOTE HAIN, TO KISE YAAD KARTE HAIN?"),
                     ("नीचे बताइए।", "NEECHE BATAAIYE."),
                     ("कल का गीता नियम— जब हिम्मत टूटने लगे।", "KAL KA GEETA NIYAM— JAB HIMMAT TOOTNE LAGE.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"VISH": hexc("#7CFF7A"), "MEERA": hexc("#FFB04A"), "GIRDHAR": hexc("#82C4FF"), "GEETA": GOLD_A,
                 "AKELI": hexc("#FF8A80"), "AMRIT": GOLD_A, "BHAJAN": GOLD_A, "AKELAPAN": hexc("#FF8A80")})

# ============================================================ framing (same standard as the Geeta 22 / Angad Shorts)
FG = 1660          # feet of foreground figures; face + chest sit above y ~1220 at s >= 0.9
POISON = hexc("#5CE65A")


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


def _c(c):
    return hexc(c) if isinstance(c, str) else c


def slab(ctx, path, col, lift=(8, 10), shadow=0.42, edge=2.6):
    """A set piece cut from paper: lifted shadow, white cut edge, flat colour."""
    ctx.save()
    ctx.translate(*lift)
    path()
    ctx.set_source_rgba(0.05, 0.02, 0.02, shadow)
    ctx.fill()
    ctx.restore()
    if edge:
        path()
        ctx.set_line_width(edge * 2)
        ctx.set_source_rgba(*pc.PAPER, 0.9)
        ctx.stroke()
    path()
    ctx.set_source_rgb(*_c(col))
    ctx.fill()


def poly(pts):
    def path():
        ctx = _CTX[0]
        ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path()
    return path


_CTX = [None]


def box(ctx, x, y, w, h, col, **kw):
    _CTX[0] = ctx
    slab(ctx, poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)]), col, **kw)


def shape(ctx, pts, col, **kw):
    _CTX[0] = ctx
    slab(ctx, poly(pts), col, **kw)


def arch_path(ctx, x, y, w, h, cusps=5):
    """Rajput cusped arch: straight jambs from y up to the springing line, scalloped head, closed at the bottom."""
    top = y - h
    spring = top + w * 0.55
    ctx.move_to(x - w / 2, y)
    ctx.line_to(x - w / 2, spring)
    for k in range(cusps):
        a0 = math.pi + k * math.pi / cusps
        a1 = a0 + math.pi / cusps
        mx = x + (w / 2) * math.cos((a0 + a1) / 2) * 0.86
        my = spring + (w / 2) * math.sin((a0 + a1) / 2) * 1.0
        ex = x + (w / 2) * math.cos(a1)
        ey = spring + (w / 2) * math.sin(a1)
        ctx.curve_to(mx, my - 6, mx, my - 6, ex, ey)
    ctx.line_to(x + w / 2, y)
    ctx.close_path()


def arch(ctx, x, y, w, h, col, cusps=5, **kw):
    slab(ctx, lambda: arch_path(ctx, x, y, w, h, cusps), col, **kw)


# ============================================================ cast: own heads + colours
MEERA_SKIN = (hexc("#F6CFA8"), hexc("#D39668"), hexc("#7A4528"))
MEERA_SARI = (hexc("#FFC266"), hexc("#EE8A22"), hexc("#7A3408"))
MEERA_BLOUSE = (hexc("#D24860"), hexc("#901C36"), hexc("#3E0614"))
UDA_SKIN = (hexc("#F2C49C"), hexc("#CA8A5E"), hexc("#704024"))
UDA_SARI = (hexc("#F070A8"), hexc("#B8246A"), hexc("#4E0628"))
UDA_BLOUSE = (hexc("#46B07A"), hexc("#14704A"), hexc("#04301C"))
DASI_SKIN = (hexc("#D9A070"), hexc("#A86A3E"), hexc("#542C12"))
DASI_SARI = (hexc("#D8C08A"), hexc("#9A7A44"), hexc("#4A3414"))
DASI_BLOUSE = (hexc("#6E8AB0"), hexc("#3A5478"), hexc("#14223A"))
RANA_SKIN = (hexc("#EAB88C"), hexc("#BE8052"), hexc("#64381A"))
SAAMANT_SKIN = (hexc("#E0AA7C"), hexc("#B07246"), hexc("#5A3418"))
SAAMANT_ROBE = (hexc("#B8D8F0"), hexc("#5A8AB8"), hexc("#1E3A5A"))
SADHU_SKIN = (hexc("#D8986A"), hexc("#A4643A"), hexc("#4E2A12"))
SADHU_ROBE = (hexc("#FFB060"), hexc("#E06A18"), hexc("#7A2A04"))
GRAMIN_SKIN = (hexc("#C88A5C"), hexc("#965A32"), hexc("#46260E"))
GRAMIN_ROBE = (hexc("#F4ECD8"), hexc("#C8B890"), hexc("#6A5A38"))


def _hair_parted(ctx, hi="#3A2826", lo="#120A08"):
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hexc(hi), hexc(lo), (-40, -60), (44, 0), k=0.15, w=0.9)


def _odhni(ctx, sari, border=GOLD):
    edge = [(-56, 80), (-54, 44), (-52, 0), (-48, -36), (-26, -64), (0, -70), (26, -64), (48, -36), (52, 0), (54, 44), (56, 80)]
    outer = [(78, 84), (72, 34), (68, -24), (48, -72), (0, -90), (-48, -72), (-68, -24), (-72, 34), (-78, 84)]
    form(ctx, edge + outer, sari[0], sari[2], (-60, -80), (70, 70), k=0.15, w=1.4, blobs=[(-40, -62, 26, 20, sari[0], 0.6), (62, 40, 16, 60, sari[2], 0.8)])
    for w, c in ((8, GOLD_D), (6, border), (1.8, GOLD_L)):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)


def _jhumka(ctx, big=1.0):
    for d in (-1, 1):
        form(ctx, [(d * 47, 14), (d * 55, 22), (d * 47, 42 * big), (d * 39, 22)], GOLD_L, GOLD_D, (40, 14), (56, 42), k=0.2, w=1)
        gem(ctx, d * 47, 26, 3, hexc("#D8323E"))


def head_meera(ctx, t):
    """Meera: saffron odhni, round Rajput borla on the parting, Vaishnava U-tilak, small tulsi-bead nose stud."""
    _hair_parted(ctx)
    _jhumka(ctx)
    for d in (-1, 1):                                        # gopi-chandan tilak: two lines and a red centre
        line(ctx, [(d * 7, -18), (d * 10, -46)], hexc("#FFF2D8"), 3.0)
    line(ctx, [(-7, -18), (7, -18)], hexc("#FFF2D8"), 2.6)
    line(ctx, [(0, -22), (0, -42)], hexc("#E0283A"), 2.6)
    _odhni(ctx, MEERA_SARI, GOLD)
    line(ctx, [(0, -66), (0, -58)], GOLD_D, 2.4)             # borla on its chain
    circle(ctx, 0, -52, 8.5, GOLD_D)
    circle(ctx, 0, -52, 7, GOLD_L)
    circle(ctx, -2, -54, 2.2, (1, 1, 1), 0.8)


def head_uda(ctx, t):
    """Udabai: magenta odhni, heavy gold maang-tikka and a big nath with a chain to the ear."""
    _hair_parted(ctx, "#2E1E20", "#0E0606")
    _jhumka(ctx, 1.2)
    circle(ctx, 0, -24, 4.2, hexc("#E02834"))
    _odhni(ctx, UDA_SARI, hexc("#F6C65A"))
    line(ctx, [(0, -68), (0, -52)], GOLD_D, 2.6)
    form(ctx, [(-10, -52), (10, -52), (6, -36), (0, -32), (-6, -36)], GOLD_L, GOLD_D, (-10, -52), (10, -32), w=1.0)
    gem(ctx, 0, -44, 3.2, hexc("#2E9E5A"))
    ctx.new_sub_path()                                       # nath
    ctx.arc(13, 22, 11, -1.2, 3.6)
    stroke(ctx, GOLD_L, 2.8)
    ctx.move_to(22, 18)
    ctx.curve_to(36, 6, 44, 2, 47, 12)
    stroke(ctx, GOLD_L, 1.6, 0.9)


def head_dasi(ctx, t):
    """Dasi: plain ochre odhni pulled low, no gold, a simple bindi."""
    _hair_parted(ctx, "#2A201C", "#0C0806")
    circle(ctx, 0, -24, 3.6, hexc("#B01E2A"))
    edge = [(-58, 80), (-56, 40), (-54, -6), (-46, -42), (-24, -60), (0, -64), (24, -60), (46, -42), (54, -6), (56, 40), (58, 80)]
    outer = [(80, 84), (74, 30), (70, -26), (50, -76), (0, -94), (-50, -76), (-70, -26), (-74, 30), (-80, 84)]
    form(ctx, edge + outer, DASI_SARI[0], DASI_SARI[2], (-60, -80), (70, 70), k=0.15, w=1.4)
    smooth(ctx, edge, closed=False, k=0.16)
    stroke(ctx, hexc("#7A5A2A"), 4)


def _safa(ctx, base, dark, stripe, tail=True):
    """Rajput safa: a full turban wound high, stripes of leheriya, a tail behind."""
    form(ctx, [(-58, -16), (-62, -58), (-46, -92), (-10, -110), (30, -106), (58, -84), (62, -50), (58, -16), (30, -34), (0, -40), (-30, -34)],
         base, dark, (-56, -100), (56, -20), k=0.15, w=1.4)
    for k in range(5):
        ctx.move_to(-58, -30 - 15 * k)
        ctx.curve_to(-20, -52 - 13 * k, 24, -60 - 10 * k, 60, -36 - 14 * k)
        stroke(ctx, stripe, 3.2, 0.8)
    if tail:
        form(ctx, [(46, -40), (74, -30), (82, 20), (70, 36), (60, 0)], base, dark, (46, -40), (80, 36), k=0.2, w=1.0)


def _moustache(ctx, col, curl=1.0, w=1.0):
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14, 21), (d * 30, 24), (d * (38 + 6 * curl), 14 - 6 * curl), (d * (40 + 4 * curl), 24), (d * 30, 32), (d * 12, 31), (0, 29)],
             mix(col, (1, 1, 1), 0.15), col, (0, 18), (0, 34), k=0.14, w=0.7 * w)


def head_rana(ctx, t):
    """Rana Vikramaditya: deep red leheriya safa with a gold sarpech and plume, curled moustache, parted beard."""
    for d in (-1, 1):                                        # Rajput parted beard (gal-patti)
        form(ctx, [(d * 44, -6), (d * 50, 20), (d * 40, 52), (d * 20, 62), (d * 14, 50), (d * 30, 36), (d * 38, 10)],
             hexc("#2A1A16"), hexc("#0A0604"), (-50, -6), (50, 62), k=0.14, w=0.8)
    _moustache(ctx, hexc("#160C0A"), curl=1.6, w=1.2)
    _safa(ctx, hexc("#D8283A"), hexc("#6A0A16"), hexc("#FFC94E"))
    form(ctx, [(-8, -64), (8, -64), (12, -88), (0, -100), (-12, -88)], GOLD_L, GOLD_D, (-12, -100), (12, -64), w=1.0)
    gem(ctx, 0, -80, 5, hexc("#2E9E5A"))
    ctx.move_to(4, -98)                                      # kalangi plume
    ctx.curve_to(20, -140, 42, -150, 58, -136)
    stroke(ctx, hexc("#FFF6E0"), 6)
    for k in range(5):
        circle(ctx, -24 + 12 * k, -64, 3.4, (1, 1, 1), 0.9)  # pearl string


def head_saamant(ctx, t):
    """Courtier: white safa with a blue band, grey moustache."""
    _moustache(ctx, hexc("#8A8A90"), curl=0.6)
    _safa(ctx, hexc("#F4F2EA"), hexc("#A8A49A"), hexc("#4A7AB0"), tail=False)


def head_sadhu(ctx, t):
    """Vaishnava sadhu: tall jata knot, white beard, white U-tilak with a red line."""
    m.white_beard(ctx)
    form(ctx, [(-46, -12), (-48, -46), (0, -70), (48, -46), (46, -12), (24, -36), (0, -32), (-24, -36)],
         hexc("#8A7A70"), hexc("#3A2E28"), (-48, -70), (48, -12), w=0.8)
    form(ctx, [(-24, -60), (-30, -100), (-14, -130), (14, -130), (30, -100), (24, -60)], hexc("#7A6A60"), hexc("#2E241E"),
         (-30, -130), (30, -60), k=0.2, w=1.0)
    for k in range(3):
        line(ctx, [(-26, -76 - 18 * k), (26, -80 - 18 * k)], hexc("#3A2E28"), 2.2, 0.6)
    for d in (-1, 1):
        line(ctx, [(d * 8, -18), (d * 11, -48)], hexc("#FFF6E8"), 3.2)
    line(ctx, [(-8, -18), (8, -18)], hexc("#FFF6E8"), 2.8)
    line(ctx, [(0, -22), (0, -44)], hexc("#D81E24"), 3.0)


def head_gramin(ctx, t):
    """Villager: loose yellow-red bandhej pagdi, thick black moustache, stubble."""
    for k in range(-5, 6):
        circle(ctx, -40 + abs(k) * 0.3, 10 + k * 4, 1.3, hexc("#3A2A24"), 0.5)
        circle(ctx, 40 - abs(k) * 0.3, 10 + k * 4, 1.3, hexc("#3A2A24"), 0.5)
    _moustache(ctx, hexc("#120A08"), curl=0.3, w=1.1)
    form(ctx, [(-56, -20), (-58, -60), (-36, -92), (0, -100), (36, -92), (58, -60), (56, -20), (30, -34), (0, -38), (-30, -34)],
         hexc("#F6C232"), hexc("#A86A0A"), (-50, -90), (50, -20), k=0.15, w=1.4)
    r = random.Random(3)
    for _ in range(26):
        circle(ctx, r.uniform(-48, 48), r.uniform(-88, -40), 3.0, hexc("#D8283A"), 0.85)


p.CAST.update({
    "meera": (MEERA_SKIN, MEERA_SARI, MEERA_BLOUSE),
    "uda": (UDA_SKIN, UDA_SARI, UDA_BLOUSE),
    "dasi": (DASI_SKIN, DASI_SARI, DASI_BLOUSE),
    "rana": (RANA_SKIN, p.SARI, p.BLOUSE),
    "saamant": (SAAMANT_SKIN, p.SARI, p.BLOUSE),
    "sadhu": (SADHU_SKIN, p.SARI, p.BLOUSE),
    "gramin": (GRAMIN_SKIN, p.SARI, p.BLOUSE),
})
p.WOMEN.update({"meera", "uda", "dasi"})
p.HEADS.update({"meera": head_meera, "uda": head_uda, "dasi": head_dasi, "rana": head_rana, "saamant": head_saamant,
                "sadhu": head_sadhu, "gramin": head_gramin})
hp.KINGS.add("rana")

# ============================================================ poses (elbow, wrist, elbow, wrist), screen-left arm first
DANCE_A = ((-150, -760), (-196, -880), (128, -600), (88, -500))     # left arm up, right low: nritya
DANCE_B = ((-130, -600), (-90, -500), (150, -760), (196, -880))
CUP = ((-112, -590), (-34, -626), (112, -590), (34, -626))          # cup held at the chest in both hands
DRINK = ((-112, -590), (-40, -620), (126, -660), (78, -742))        # right hand lifts the cup to the lips
EKTARA = ((-124, -650), (-96, -770), (112, -560), (46, -520))       # left hand high on the neck, right plucks
TAUNT = ((-118, -560), (-60, -520), (150, -640), (254, -664))       # pointing finger
TRAY = ((-104, -584), (-24, -560), (104, -584), (96, -560))         # thaal carried in front
GASP = ((-118, -600), (-50, -742), (118, -600), (50, -742))         # both hands to the mouth
POINT = ((-126, -570), (-110, -464), (160, -640), (262, -654))
HALT = ((-126, -570), (-110, -464), (140, -650), (172, -780))
SHOCK = ((-150, -610), (-160, -740), (150, -610), (160, -740))
KARTAL = ((-112, -600), (-40, -640), (112, -600), (40, -640))
DHOLAK = ((-124, -560), (-128, -470), (124, -560), (128, -470))
TURN = ((-120, -566), (-80, -480), (120, -566), (80, -480))          # arms folded down, walking off
FLUTE_J = ((-122, -604), (-40, -718), (132, -612), (66, -712))


def meera(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, sit=False, feet=FG, **kw):
    p.maa(ctx, x, feet + (m.SIT * s if sit else 0), s, t, pose="stand", mood=mood, flip=flip, who="meera", joints=joints,
          kinds=kinds, front=front, sit=sit, **kw)


def uda(ctx, x, s, t, mood="anger", joints=None, kinds=("relaxed", "open"), flip=False, front=None, **kw):
    p.maa(ctx, x, FG, s, t, pose="stand", mood=mood, flip=flip, who="uda", joints=joints, kinds=kinds, front=front, **kw)


def dasi(ctx, x, s, t, mood="sad", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, **kw):
    p.maa(ctx, x, FG, s, t, pose="stand", mood=mood, flip=flip, who="dasi", joints=joints, kinds=kinds, front=front, **kw)


def rana(ctx, x, s, t, mood="anger", joints=None, kinds=("relaxed", "open"), flip=False, **kw):
    purush(ctx, x, FG, s, t, "rana", mood=mood, joints=joints, kinds=kinds, flip=flip, **kw)


def saamant(ctx, x, s, t, mood="firm", joints=None, flip=False, **kw):
    purush(ctx, x, FG, s, t, "saamant", mood=mood, robe=SAAMANT_ROBE, border=GOLD_L, joints=joints, flip=flip, **kw)


def sadhu(ctx, x, s, t, mood="joy", joints=None, kinds=(None, None), flip=False, front=None, **kw):
    purush(ctx, x, FG, s, t, "sadhu", mood=mood, robe=SADHU_ROBE, border=hexc("#8A1A0A"), joints=joints, kinds=kinds,
           flip=flip, front=front, **kw)


def gramin(ctx, x, s, t, mood="joy", joints=None, kinds=("open", "open"), flip=False, front=None, **kw):
    purush(ctx, x, FG, s, t, "gramin", mood=mood, robe=GRAMIN_ROBE, border=hexc("#C8381E"), joints=joints, kinds=kinds,
           flip=flip, front=front, **kw)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    """A cut-out figure: clip box sized from the rig (feet at y=0, crown ~-1010), so masks stay cheap."""
    w = 300 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1120 * s, 2 * w, 1120 * s + 30))


# ============================================================ props
def pyala(ctx, x, y, s=1.0, t=0.0, fumes=0.0, gold=0.0, face=0.0, tilt=0.0):
    """Gold goblet, rim centre at (x, y). fumes 0..1 green poison vapour; gold 0..1 nectar glow; face 0..1 Giridhar's
    reflection in the cup."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    ctx.scale(s, s)
    if gold > 0:
        glow(ctx, 0, -10, 220, GOLD_A, 0.55 * gold)
    if fumes > 0:
        glow(ctx, 0, -20, 200, POISON, 0.35 * fumes)
    form(ctx, [(-70, 0), (70, 0), (60, 46), (30, 84), (12, 96), (-12, 96), (-30, 84), (-60, 46)], GOLD_L, GOLD_D, (-60, 0), (60, 96), k=0.18, w=1.6,
         blobs=[(-34, 30, 18, 30, (1, 1, 1), 0.45)])
    for k in range(5):
        circle(ctx, -44 + 22 * k, 40 + 6 * abs(k - 2), 4, hexc("#D8283A"))
    form(ctx, [(-10, 96), (10, 96), (8, 150), (-8, 150)], GOLD, GOLD_D, (0, 96), (0, 150), k=0.05, w=1.2)
    form(ctx, [(-52, 150), (52, 150), (40, 172), (-40, 172)], GOLD_L, GOLD_D, (0, 150), (0, 172), k=0.15, w=1.4)
    sq = 0.24 + 0.5 * face
    ctx.save()
    ctx.scale(1, sq)
    ctx.arc(0, 0, 70, 0, math.tau)
    rgba(ctx, GOLD_D)
    ctx.fill()
    ctx.arc(0, 0, 62, 0, math.tau)
    liquid = mix(mix(hexc("#2E8A2A"), POISON, 0.4 * fumes), hexc("#FFE08A"), gold)
    rgba(ctx, liquid)
    ctx.fill()
    ctx.restore()
    if face > 0:                                             # Giridhar's face shining on the surface
        ctx.save()
        ctx.scale(1, sq)
        ctx.arc(0, 0, 60, 0, math.tau)
        ctx.restore()
        ctx.save()
        ctx.clip()
        ctx.push_group()
        ctx.translate(0, 4)
        ctx.scale(0.5, 0.5 * sq)
        ctx.translate(0, 800)
        m.krishna_head(ctx, t, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(face)
        ctx.restore()
    if fumes > 0:
        for k in range(9):                                   # curling vapour
            q = (t * 0.6 + k / 9) % 1
            xx = 34 * math.sin(q * 7 + k * 1.7)
            soft(ctx, xx, -20 - 170 * q, 24 + 30 * q, 26 + 20 * q, POISON, 0.85 * fumes * (1 - q))
            circle(ctx, xx * 1.3, -30 - 160 * q, 5 + 4 * q, mix(POISON, (1, 1, 1), 0.4), 0.8 * fumes * (1 - q))
    ctx.restore()


def thaal(ctx, x, y, s=1.0):
    """Brass thaal with a red cloth, seen a little from above; centre at (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * 0.32)
    ctx.arc(4, 10, 120, 0, math.tau)
    ctx.set_source_rgba(0.05, 0.02, 0.01, 0.4)
    ctx.fill()
    ctx.arc(0, 0, 120, 0, math.tau)
    rgba(ctx, GOLD_D)
    ctx.fill()
    ctx.arc(0, -4, 108, 0, math.tau)
    rgba(ctx, GOLD_L)
    ctx.fill()
    ctx.arc(0, -4, 80, 0, math.tau)
    rgba(ctx, hexc("#C8283A"))
    ctx.fill()
    ctx.restore()
    for k in range(8):
        a = k * math.tau / 8
        circle(ctx, x + 96 * s * math.cos(a), y - 1 + 30 * s * math.sin(a), 3, hexc("#FFF6D0"), 0.8)


def ektara(ctx, x0, y0, x1, y1, s=1.0, pluck=0.0):
    """Ektara: gourd at (x0, y0), bamboo neck up to the peg at (x1, y1)."""
    ang = math.atan2(y1 - y0, x1 - x0)
    ln = math.hypot(x1 - x0, y1 - y0)
    ctx.save()
    ctx.translate(x0, y0)
    ctx.rotate(ang + math.pi / 2)
    for d in (-1, 1):                                        # the split bamboo fork round the gourd
        line(ctx, [(d * 22 * s, 40 * s), (d * 14 * s, -ln * 0.45), (0, -ln * 0.55)], hexc("#6A4218"), 7 * s)
    line(ctx, [(0, -ln * 0.5), (0, -ln)], hexc("#8A5A24"), 9 * s)
    line(ctx, [(0, -ln * 0.5), (0, -ln)], hexc("#C8924A"), 4 * s)
    form(ctx, [(-58 * s, 0), (-48 * s, 44 * s), (0, 64 * s), (48 * s, 44 * s), (58 * s, 0), (40 * s, -30 * s), (0, -40 * s), (-40 * s, -30 * s)],
         hexc("#E0A050"), hexc("#7A4210"), (-50 * s, -40 * s), (50 * s, 60 * s), k=0.2, w=1.4, blobs=[(-20 * s, -6 * s, 20 * s, 16 * s, hexc("#FFE0A0"), 0.6)])
    vib = 3 * s * pluck * math.sin(pluck * 60)
    line(ctx, [(0, 30 * s), (vib, -ln * 0.5), (0, -ln + 10 * s)], hexc("#FFF6E0"), 1.8)
    form(ctx, [(-12 * s, -ln + 6 * s), (12 * s, -ln + 6 * s), (8 * s, -ln - 18 * s), (-8 * s, -ln - 18 * s)], hexc("#C8381E"), hexc("#5A0A04"),
         (0, -ln - 18 * s), (0, -ln), w=1.0)
    ctx.restore()


def kartal(ctx, x, y, gap=0.0, s=1.0):
    for d in (-1, 1):
        cx = x + d * (10 + 22 * gap) * s
        form(ctx, [(cx - 10 * s, y - 36 * s), (cx + 10 * s, y - 36 * s), (cx + 12 * s, y + 36 * s), (cx - 12 * s, y + 36 * s)],
             hexc("#C88A4A"), hexc("#5A320E"), (cx, y - 36 * s), (cx, y + 36 * s), k=0.08, w=1.0)
        for k in range(2):
            circle(ctx, cx, y - 14 * s + 28 * k * s, 7 * s, GOLD_L)
            circle(ctx, cx, y - 14 * s + 28 * k * s, 3 * s, GOLD_D)


def dholak(ctx, x, y, s=1.0, hit=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-120, -46), (0, -60), (120, -46), (120, 46), (0, 60), (-120, 46)], hexc("#B86A2A"), hexc("#4A2208"), (-120, -60), (120, 60), k=0.2, w=1.6,
         blobs=[(-30, -24, 60, 16, hexc("#E8A060"), 0.6)])
    for k in range(9):
        xx = -100 + 25 * k
        line(ctx, [(xx, -50), (xx + 12, 50)], hexc("#FFF0D0"), 2.0, 0.8)
    for d in (-1, 1):
        ctx.save()
        ctx.translate(d * 120, 0)
        ctx.scale(0.3, 1)
        ctx.arc(0, 0, 48 + 3 * hit * (d > 0), 0, math.tau)
        rgba(ctx, hexc("#F4E4C0"))
        ctx.fill()
        ctx.restore()
    ctx.restore()


def murti(ctx, x, y, s, t, halo=0.8):
    """Giridhar Gopal on the altar: Shri Krishna with the flute, small."""
    m.krishna(ctx, x, y, s, t, pose="flute", halo=halo)


def mala(ctx, x0, x1, y, sag, n=18, cols=("#FF8A2A", "#FFD23A")):
    for k in range(n + 1):
        u = k / n
        xx = lerp(x0, x1, u)
        yy = y + sag * math.sin(math.pi * u)
        circle(ctx, xx, yy, 9, hexc(cols[k % 2]))


def ghanta(ctx, x, top, ln, t, s=1.0):
    sw = 0.06 * math.sin(t * 2.4 + x)
    bx, by = x + ln * math.sin(sw), top + ln * math.cos(sw)
    line(ctx, [(x, top), (bx, by)], hexc("#3A2410"), 3)
    form(ctx, [(bx - 26 * s, by + 50 * s), (bx - 18 * s, by + 10 * s), (bx, by), (bx + 18 * s, by + 10 * s), (bx + 26 * s, by + 50 * s)],
         GOLD_L, GOLD_D, (bx, by), (bx, by + 50 * s), k=0.18, w=1.2)
    circle(ctx, bx, by + 56 * s, 6 * s, GOLD_D)


def lantern(ctx, x, top, ln, t, lit=1.0):
    sw = 0.05 * math.sin(t * 1.8 + x * 0.01)
    lx, ly = x + ln * math.sin(sw), top + ln * math.cos(sw)
    line(ctx, [(x, top), (lx, ly)], hexc("#C8A860"), 3)
    if lit > 0:
        glow(ctx, lx, ly + 60, 200, GOLD_A, 0.35 * lit)
    form(ctx, [(lx - 34, ly + 20), (lx, ly), (lx + 34, ly + 20), (lx + 40, ly + 90), (lx, ly + 116), (lx - 40, ly + 90)],
         mix(hexc("#7A4A1A"), hexc("#FFD27A"), lit), hexc("#4A2A0A"), (lx, ly), (lx, ly + 116), k=0.1, w=1.4)
    for k in range(3):
        line(ctx, [(lx - 30 + 30 * k, ly + 22), (lx - 34 + 34 * k, ly + 96)], hexc("#4A2A0A"), 2.4, 0.8)


# ============================================================ paper worlds
def chittor(ctx, tq, warm=0.0, far=False):
    """Chittor at dusk: Aravalli hills, the ramparts with merlons and bastions, the nine-storey Vijay Stambh, palace
    blocks with jharokhas and chhatris. far=True draws it small on a distant hill (the road scene)."""
    if not far:
        sky = tuple(mix(hexc(a), hexc(b), warm) for a, b in zip(("#2A1A3E", "#5A2A4E", "#A8484A", "#E8844A", "#F6B866"),
                                                               ("#3A4E8A", "#6A88C0", "#E8A87A", "#FFD08A", "#FFE6A8")))
        pc.paper_sky(ctx, sky, seed=31, top=110, span=900)
        glow(ctx, 250, 660, 280, hexc("#FFD27A"), 0.45)
        pc.disc(ctx, 250, 660, 78, "#FFD27A")
        r = random.Random(4)
        for _ in range(5):                                   # birds
            bx, by = r.uniform(380, 1000) + 30 * math.sin(tq + _), r.uniform(300, 520)
            ctx.move_to(bx - 16, by)
            ctx.curve_to(bx - 8, by - 10, bx - 2, by - 8, bx, by)
            ctx.curve_to(bx + 2, by - 8, bx + 8, by - 10, bx + 16, by)
            stroke(ctx, hexc("#2A1420"), 3)
        pc.torn_layer(ctx, 960, "#5A3050", seed=32, amp=70, wave=0.004, jag=4)
        pc.torn_layer(ctx, 1040, "#6E3C46", seed=33, amp=34, wave=0.006, jag=4)
        sx, sy, sc = 0, 0, 1.0
    else:
        sx, sy, sc = 40, 860, 0.34
    ctx.save()
    ctx.translate(sx, sy)
    ctx.scale(sc, sc)
    stone, stone_d = hexc("#E0B882"), hexc("#B88A58")
    # Vijay Stambh
    X, B = 830, 1060
    for k in range(9):
        w = 132 - 5 * k
        y = B - 64 * (k + 1)
        box(ctx, X - w / 2, y, w, 64, mix(stone, stone_d, (k % 2) * 0.35), lift=(6, 8), edge=2)
        box(ctx, X - w / 2 - 12, y + 52, w + 24, 10, stone_d, lift=(3, 4), edge=1.5)
        for j in (-1, 0, 1):
            ctx.rectangle(X + j * w * 0.28 - 6, y + 14, 12, 28)
            rgba(ctx, hexc("#4A2A1A"))
            ctx.fill()
    top = B - 64 * 9
    _CTX[0] = ctx
    slab(ctx, lambda: (ctx.move_to(X - 54, top), ctx.curve_to(X - 54, top - 70, X + 54, top - 70, X + 54, top), ctx.close_path()), stone, lift=(6, 8))
    line(ctx, [(X, top - 52), (X, top - 120)], hexc("#5A3A20"), 4)
    fl = 8 * math.sin(tq * 5)
    shape(ctx, [(X, top - 120), (X + 70, top - 108 + fl), (X, top - 92)], "#F08A1E", lift=(3, 4), edge=1.5)
    # palace block with jharokhas
    box(ctx, 30, 740, 500, 330, stone, lift=(8, 10))
    for row, y in enumerate((800, 930)):
        for i in range(4):
            jx = 90 + 120 * i + (30 if row else 0)
            box(ctx, jx - 40, y + 70, 80, 12, stone_d, lift=(3, 4), edge=1.5)
            arch(ctx, jx, y + 70, 64, 80, "#5A2A1E", cusps=3, lift=(2, 3), edge=1.5)
            _CTX[0] = ctx
            slab(ctx, lambda jx=jx, y=y: (ctx.move_to(jx - 40, y - 10), ctx.curve_to(jx - 40, y - 50, jx + 40, y - 50, jx + 40, y - 10), ctx.close_path()),
                 mix(stone, (1, 1, 1), 0.25), lift=(3, 4), edge=1.5)
    line(ctx, [(480, 740), (480, 600)], hexc("#5A3A20"), 4)
    shape(ctx, [(480, 600), (560, 616 + fl), (480, 640)], "#F08A1E", lift=(3, 4), edge=1.5)
    # rampart with merlons and two round bastions
    box(ctx, -60, 1060, 1200, 120, stone_d, lift=(0, 10))
    for i in range(22):
        mx = -40 + 56 * i
        _CTX[0] = ctx
        slab(ctx, lambda mx=mx: (ctx.move_to(mx, 1062), ctx.line_to(mx, 1036), ctx.curve_to(mx, 1018, mx + 32, 1018, mx + 32, 1036),
                                 ctx.line_to(mx + 32, 1062), ctx.close_path()), stone_d, lift=(3, 4), edge=1.5)
    for bx in (140, 620):
        box(ctx, bx - 70, 1000, 140, 180, stone, lift=(6, 8))
        for j in range(3):
            ctx.rectangle(bx - 40 + 32 * j, 1060, 14, 34)
            rgba(ctx, hexc("#4A2A1A"))
            ctx.fill()
    ctx.restore()
    if not far:
        pc.torn_layer(ctx, 1210, "#B07848", seed=34, amp=12, jag=4, shadow=0.35)
        pc.torn_layer(ctx, 1560, "#8A5A30", seed=35, amp=10, jag=5, shadow=0.35)


def fort_gate(ctx, tq, close=0.0, x=640):
    """Ram Pol style gate: a tall stone arch and two spiked wooden doors. close 0 open (light behind) .. 1 shut."""
    box(ctx, x - 380, 420, 760, 1180, "#D8AE78", lift=(10, 12))
    for k in range(6):                                       # stone courses
        line(ctx, [(x - 380, 520 + 170 * k), (x + 380, 520 + 170 * k)], hexc("#A87A4A"), 3, 0.6)
    W2 = 280

    def opening():
        ctx.move_to(x - W2, 1600)
        ctx.line_to(x - W2, 820)
        ctx.curve_to(x - W2, 600, x - 40, 520, x, 500)
        ctx.curve_to(x + 40, 520, x + W2, 600, x + W2, 820)
        ctx.line_to(x + W2, 1600)
        ctx.close_path()

    slab(ctx, opening, mix(hexc("#FFE6A0"), hexc("#2A140A"), close), lift=(-8, 10))
    if close < 1:
        glow(ctx, x, 1100, 420, hexc("#FFE6A0"), 0.4 * (1 - close))
    ctx.save()
    opening()
    ctx.clip()
    for d in (-1, 1):                                        # the two doors slide in from the jambs
        inner = x + d * lerp(W2 - 60, 0, close)
        outer = x + d * (W2 + 160)
        x0, x1 = min(inner, outer), max(inner, outer)
        box(ctx, x0, 480, x1 - x0, 1130, "#6A3A18", lift=(6, 0), edge=2)
        for k in range(int((x1 - x0) / 46) + 1):
            line(ctx, [(x0 + 46 * k, 480), (x0 + 46 * k, 1610)], hexc("#4A2408"), 3, 0.8)
        for row in range(3):                                 # iron elephant spikes
            yy = 1000 + 160 * row
            for k in range(3):
                sx = inner - d * (50 + 70 * k)
                form(ctx, [(sx - 12, yy), (sx, yy - 44), (sx + 12, yy)], hexc("#C8CCD4"), hexc("#3A3E48"), (sx, yy - 44), (sx, yy), w=1.0)
        line(ctx, [(x0, 860), (x1, 860)], hexc("#2A2A30"), 10)
        line(ctx, [(x0, 1320), (x1, 1320)], hexc("#2A2A30"), 10)
    ctx.restore()


def mandir(ctx, tq, morning=0.0, glow_a=0.0):
    """The palace temple: carved pillars, a cusped arch, toran, hanging bells, an altar with Giridhar and two diyas,
    marble chequer floor."""
    wall = mix(hexc("#7A2A1C"), hexc("#C86A34"), morning)
    ctx.set_source_rgb(*wall)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for row in range(6):                                     # painted lotus motifs
        for i in range(8):
            cx, cy = 70 + 140 * i + (70 if row % 2 else 0), 240 + 150 * row
            for k in range(6):
                a = k * math.tau / 6 + 0.3
                soft(ctx, cx + 14 * math.cos(a), cy + 14 * math.sin(a), 12, 7, mix(wall, hexc("#FFD27A"), 0.35), 0.5, rot=a)
    arch(ctx, 640, 1180, 560, 760, mix(hexc("#3A1008"), hexc("#7A3416"), morning), cusps=7, lift=(10, 12))
    if glow_a > 0:
        pc.rays(ctx, 640, 860, 18, 600, "#E8B04A", "#F3CD72", rot=tq * 0.15, a=0.25 * glow_a)
    for px in (120, 960):                                    # carved pillars
        box(ctx, px - 46, 470, 92, 830, "#E8C88E", lift=(8, 10))
        box(ctx, px - 70, 440, 140, 46, "#F4DCA8", lift=(6, 8))
        box(ctx, px - 64, 1250, 128, 50, "#C89A5E", lift=(6, 8))
        for k in range(5):
            line(ctx, [(px - 46, 560 + 150 * k), (px + 46, 560 + 150 * k)], hexc("#A07040"), 5, 0.8)
            circle(ctx, px, 630 + 150 * k, 12, hexc("#D8283A"), 0.8)
    mala(ctx, 160, 920, 470, 60, n=30)                       # toran
    for k in range(12):
        lx = 200 + 62 * k
        form(ctx, [(lx, 480), (lx - 12, 520), (lx, 560), (lx + 12, 520)], hexc("#4E9A3A"), hexc("#1A4A14"), (lx, 480), (lx, 560), w=0.8)
    for bx in (330, 950):
        ghanta(ctx, bx, 0, 330, tq, 1.0)
    # altar
    box(ctx, 400, 1120, 480, 70, "#F6EEDA", lift=(8, 10))
    box(ctx, 360, 1190, 560, 90, "#E8DCC0", lift=(8, 10))
    shape(ctx, [(420, 1120), (860, 1120), (840, 1250), (440, 1250)], "#C8283A", lift=(4, 6), edge=1.5)
    line(ctx, [(440, 1240), (840, 1240)], GOLD, 8)
    glow(ctx, 640, 900, 300, GOLD_A, 0.25 + 0.2 * morning + 0.3 * glow_a)
    murti(ctx, 640, 1120, 0.38, tq, halo=0.8)
    mala(ctx, 570, 710, 820, 70, n=14, cols=("#FFF6E0", "#FF8A2A"))
    for dx in (470, 810):
        p.diya(ctx, dx, 1110, 0.5, tq, halo=0.5)
    pc.torn_layer(ctx, 1290, "#F2E8D6", seed=41, amp=6, jag=3, shadow=0.4)
    for row in range(8):                                     # chequer floor in perspective
        y0 = 1300 + 80 * row * (1 + row * 0.12)
        hgt = 80 * (1 + row * 0.12)
        n = 9
        for i in range(n + 2):
            xw = (W + 400 * row) / n
            x0 = -200 * row + i * xw - 40
            if (i + row) % 2:
                ctx.rectangle(x0, y0, xw, hgt)
                rgba(ctx, mix(hexc("#3A1A14"), hexc("#7A3A2A"), morning * 0.5))
                ctx.fill()


def zenana(ctx, tq, dim=0.0):
    """Zenana hall: an arcade of cusped arches with jaali screens lit from behind, lanterns, a long red runner."""
    wall = mix(hexc("#3E6A8A"), hexc("#18283A"), dim)
    ctx.set_source_rgb(*wall)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(18):                                      # tile frieze
        x = k * 64
        shape(ctx, [(x, 330), (x + 32, 300), (x + 64, 330), (x + 32, 360)], mix(hexc("#F6E8C8"), wall, 0.3), lift=(2, 3), edge=1.0)
    for i, cx in enumerate((-60, 270, 600, 930, 1260)):
        arch(ctx, cx, 1250, 270, 720, mix(hexc("#F2DEC0"), wall, 0.2 + 0.4 * dim), cusps=5, lift=(8, 10))
        ctx.save()
        arch_path(ctx, cx, 1240, 220, 680, 5)
        ctx.clip()
        ctx.set_source_rgb(*mix(hexc("#FFD9A0"), hexc("#3A2A1E"), dim))
        ctx.paint()
        for gy in range(560, 1260, 34):                      # jaali lattice
            for gx in range(int(cx - 120), int(cx + 120), 34):
                ox = 17 if (gy // 34) % 2 else 0
                ctx.move_to(gx + ox, gy - 13)
                ctx.line_to(gx + ox + 13, gy)
                ctx.line_to(gx + ox, gy + 13)
                ctx.line_to(gx + ox - 13, gy)
                ctx.close_path()
        ctx.set_source_rgb(*mix(hexc("#B88A5A"), hexc("#1A120C"), dim))
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ctx.rectangle(cx - 140, 500, 280, 780)
        ctx.fill()
        ctx.restore()
    for lx in (270, 600, 930):
        lantern(ctx, lx, 0, 300, tq, lit=1 - 0.5 * dim)
    pc.torn_layer(ctx, 1290, mix(hexc("#D8C8B0"), hexc("#3A3228"), dim), seed=51, amp=6, jag=3, shadow=0.4)
    shape(ctx, [(420, 1296), (660, 1296), (980, 1920), (100, 1920)], mix(hexc("#B8202E"), hexc("#3A0A10"), dim), lift=(0, 0), edge=0)
    line(ctx, [(420, 1296), (100, 1920)], GOLD, 10)
    line(ctx, [(660, 1296), (980, 1920)], GOLD, 10)


def kaksh(ctx, tq, moon=1.0):
    """Meera's chamber at night: a big jharokha window with the moon and Chittor's towers, curtains, a lamp niche,
    a gaddi with a round bolster."""
    ctx.set_source_rgb(*hexc("#242A52"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(23)
    for _ in range(30):
        circle(ctx, r.uniform(-100, W + 100), r.uniform(0, 1400), r.uniform(30, 80), hexc("#1A1E40"), 0.35)
    arch(ctx, 360, 1080, 480, 700, "#E8D8B8", cusps=5, lift=(10, 12))
    ctx.save()
    arch_path(ctx, 360, 1060, 420, 660, 5)
    ctx.clip()
    pc.paper_sky(ctx, (hexc("#060A22"), hexc("#0E1638"), hexc("#18224C")), seed=61, top=400, span=600)
    for k in range(14):
        sx, sy = 170 + (k * 97) % 380, 440 + (k * 53) % 380
        circle(ctx, sx, sy, 2.4 + (k % 3), (1, 0.96, 0.85), 0.5 + 0.5 * math.sin(tq * 3 + k))
    glow(ctx, 450, 560, 160, hexc("#DDE8FF"), 0.4 * moon)
    pc.disc(ctx, 450, 560, 52, "#F4F0E0", a=moon)
    for bx, bh in ((170, 160), (240, 240), (330, 140), (420, 200), (520, 120)):   # Chittor towers in silhouette
        ctx.rectangle(bx, 1060 - bh, 56, bh)
        ctx.arc(bx + 28, 1060 - bh, 28, math.pi, 0)
        rgba(ctx, hexc("#0A0C1E"))
        ctx.fill()
    ctx.restore()
    for d in (-1, 1):                                        # curtains
        sway = 10 * math.sin(tq * 1.4 + d)
        cx = 360 + d * 250
        shape(ctx, [(cx - 50, 360), (cx + 50, 360), (cx + 40 + sway, 1100), (cx - 60 + sway, 1100)], "#8A1E2E", lift=(6, 8), edge=1.5)
        for k in range(3):
            line(ctx, [(cx - 30 + 30 * k, 370), (cx - 36 + 30 * k + sway, 1090)], hexc("#5A0A18"), 4, 0.7)
    arch(ctx, 880, 1000, 200, 280, "#14183A", cusps=3, lift=(6, 8))     # lamp niche
    p.diya(ctx, 880, 990, 0.6, tq, halo=0.7)
    pc.torn_layer(ctx, 1280, "#3A2A4A", seed=62, amp=6, jag=3, shadow=0.4)
    box(ctx, 60, 1420, 960, 120, "#C8483A", lift=(8, 10))   # gaddi + bolster
    for k in range(12):
        circle(ctx, 100 + 80 * k, 1480, 14, hexc("#F6C65A"), 0.8)
    _CTX[0] = ctx
    slab(ctx, lambda: (ctx.save(), ctx.translate(140, 1400), ctx.scale(1, 0.55), ctx.arc(0, 0, 80, 0, math.tau), ctx.restore()), "#E8A030", lift=(6, 8))
    pc.torn_layer(ctx, 1640, "#2A1E36", seed=63, amp=8, jag=4, shadow=0.4)


def raah(ctx, tq, scroll=0.0, crowd=0.0):
    """The road out of Chittor at sunrise: the fort small on its hill, fields, kadamb trees and huts in parallax,
    a dusty road with cart ruts; crowd 0..1 fills the road behind with paper heads."""
    pc.paper_sky(ctx, (hexc("#4A6AA8"), hexc("#8AA8D8"), hexc("#F2B88A"), hexc("#FFDCA0")), seed=71, top=110, span=820)
    glow(ctx, 860, 720, 300, hexc("#FFE08A"), 0.5)
    pc.disc(ctx, 860, 720, 70, "#FFE08A")
    pc.torn_layer(ctx, 900, "#8A7AA0", seed=72, amp=50, wave=0.004, jag=4)
    ctx.save()
    ctx.translate(-scroll * 0.2, 0)
    chittor(ctx, tq, far=True)
    ctx.restore()
    pc.torn_layer(ctx, 1010, "#7AA04A", seed=73, amp=20, jag=4)
    ctx.save()
    ctx.translate(-(scroll * 0.6) % 520, 0)
    for i in range(5):                                       # huts and kadamb trees
        hx = 120 + 520 * i - 260
        box(ctx, hx - 70, 980, 140, 90, "#D8A86A", lift=(5, 6), edge=2)
        shape(ctx, [(hx - 90, 990), (hx, 920), (hx + 90, 990)], "#8A5A2A", lift=(5, 6), edge=2)
        tx = hx + 260
        box(ctx, tx - 12, 930, 24, 140, "#5A3418", lift=(4, 5), edge=1.5)
        for j, (ox, oy, rr) in enumerate(((0, 880, 70), (-56, 916, 50), (56, 916, 50), (0, 840, 50))):
            pc.disc(ctx, tx + ox, oy, rr, ("#3E7A2E", "#4E8A34", "#3A6E2A", "#5A9A3A")[j], lift=5)
        for j in range(5):
            circle(ctx, tx - 40 + 20 * j, 870 + 20 * (j % 2), 7, hexc("#F6C232"))
    ctx.restore()
    pc.torn_layer(ctx, 1090, "#A8B858", seed=74, amp=14, jag=4)
    if crowd > 0:
        r = random.Random(9)
        for row, (y, c) in enumerate(((1120, "#5A3A4A"), (1170, "#4A2A3A"))):
            for i in range(14):
                if i / 14 > crowd:
                    continue
                x = 20 + i * 80 + (40 if row else 0)
                hh = r.uniform(0.9, 1.1)
                bob = 4 * math.sin(tq * 6 + i)
                ctx.arc(x, y - 60 * hh + bob, 26, 0, math.tau)
                ctx.rectangle(x - 36, y - 40 * hh + bob, 72, 100)
                ctx.set_source_rgb(*hexc(c))
                ctx.fill()
                circle(ctx, x, y - 86 * hh + bob, 14, hexc(("#F6C232", "#E8302A", "#FFF2D0", "#F08A1E")[i % 4]))
    pc.torn_layer(ctx, 1200, "#D8B07A", seed=75, amp=10, jag=4, shadow=0.35)
    ctx.save()
    ctx.translate(-(scroll * 1.2) % 300, 0)
    for k in range(7):                                       # ruts and stones
        line(ctx, [(k * 300 - 100, 1420), (k * 300 + 120, 1420)], hexc("#B08A58"), 6, 0.7)
        line(ctx, [(k * 300 + 40, 1560), (k * 300 + 240, 1560)], hexc("#B08A58"), 6, 0.7)
        pc.disc(ctx, k * 300 + 200, 1700, 16, "#9A7A52", lift=4)
    ctx.restore()
    pc.torn_layer(ctx, 1760, "#7A9A3A", seed=76, amp=16, jag=6, shadow=0.35)


def vrindavan(ctx, tq, a=1.0):
    """Vrindavan at dusk: red-sandstone shikhars, the Yamuna, ghat steps, a kadamb tree, golden rays."""
    pc.paper_sky(ctx, (hexc("#3A1A3A"), hexc("#7A3448"), hexc("#D8703E"), hexc("#F6B860"), hexc("#FFE08A")), seed=81, top=110, span=900)
    pc.rays(ctx, 600, 700, 22, 1500, "#E8B04A", "#F3CD72", rot=tq * 0.12, a=0.28 * a)
    for tx, th, tw in ((180, 380, 150), (420, 520, 190), (930, 320, 130)):       # temple shikhars
        _CTX[0] = ctx
        slab(ctx, lambda tx=tx, th=th, tw=tw: (ctx.move_to(tx - tw / 2, 1040), ctx.line_to(tx - tw / 2, 1040 - th * 0.3),
                                               ctx.curve_to(tx - tw / 2, 1040 - th * 0.8, tx - 20, 1040 - th, tx, 1040 - th),
                                               ctx.curve_to(tx + 20, 1040 - th, tx + tw / 2, 1040 - th * 0.8, tx + tw / 2, 1040 - th * 0.3),
                                               ctx.line_to(tx + tw / 2, 1040), ctx.close_path()), "#B8503A", lift=(7, 9))
        for k in range(5):
            line(ctx, [(tx - tw / 2 + 8, 1040 - th * 0.12 * (k + 1)), (tx + tw / 2 - 8, 1040 - th * 0.12 * (k + 1))], hexc("#8A3424"), 3, 0.7)
        line(ctx, [(tx, 1040 - th), (tx, 1040 - th - 50)], hexc("#5A2A14"), 3)
        shape(ctx, [(tx, 1040 - th - 50), (tx + 46, 1040 - th - 40 + 6 * math.sin(tq * 5 + tx)), (tx, 1040 - th - 30)], "#F08A1E", lift=(2, 3), edge=1.2)
    pc.torn_layer(ctx, 1040, "#3A5A8A", seed=82, amp=8, jag=3)                    # Yamuna
    for k in range(6):
        y = 1070 + 22 * k
        xx = (tq * 40 + k * 170) % 1300 - 100
        line(ctx, [(xx, y), (xx + 120, y)], hexc("#A8C8F0"), 3, 0.6)
    for k in range(4):                                       # ghat steps
        box(ctx, -40, 1200 + 60 * k, 1160, 60, mix(hexc("#E8C89A"), hexc("#A87A4A"), k / 4), lift=(0, 6), edge=1.5)
    for k in range(5):
        p.diya(ctx, 120 + 210 * k, 1215, 0.34, tq + k, halo=0.4)
    tx = 960
    box(ctx, tx - 16, 700, 32, 520, "#5A3418", lift=(5, 6))
    for j, (ox, oy, rr) in enumerate(((0, 640, 110), (-90, 700, 80), (80, 690, 80), (0, 560, 80))):
        pc.disc(ctx, tx + ox, oy, rr, ("#3E7A2E", "#4E8A34", "#3A6E2A", "#5A9A3A")[j], lift=6)
    pc.torn_layer(ctx, 1440, "#8A5A30", seed=83, amp=10, jag=4, shadow=0.35)


def golden(ctx, tq, a=1.0):
    pc.paper_sky(ctx, (hexc("#3A1A08"), hexc("#8A4A14"), hexc("#E09A3A"), hexc("#FFE08A")), seed=91, top=100, span=1100)
    pc.rays(ctx, 540, 760, 22, 1700, "#E8B04A", "#F3CD72", rot=tq * 0.12, a=0.35 * a)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: Meera in close shot before Chittor's spiked gate, the doors already swinging; they slam (shake, dust).
    On PYAALA a dasi slides in with the gold cup on a thaal; on VISH push into the cup, green fumes, red pulse."""

    def beats(self, d):
        return {"p": self.cue("PYAALA", d * 0.45), "v": self.cue("VISH", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (0.55, "thud"), (b["p"], "whoosh"), (b["v"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        close = _ease((tq + 0.25) / 0.8)
        sx, sy = pc.shake(tq, 0.55, amp=18)
        push = _ease((tq - b["v"]) / 0.7)
        MX, DX = 400, 760
        ctx.save()
        ctx.translate(sx, sy)
        if tq < b["p"]:
            pc.cam(ctx, 470, head_y(1.0) + 120, lerp(1.5, 1.3, clamp(tq / max(b["p"], 0.1))), k=1.0)
        else:
            fx = lerp(590, 640, push)
            fy = lerp(head_y(1.0) + 160, FG - 690, push)
            pc.cam(ctx, fx, fy, lerp(1.3, 1.62, push), k=1.0)
        chittor(ctx, tq)
        fort_gate(ctx, tq, close)
        pc.bits(ctx, tq, n=18, seed=5, cols=("#E8C89A", "#C8A070", "#FFF2D0"), fall=-20, drift=50, size=(4, 9), y0=1200, y1=1700,
                a=clamp((tq - 0.55) * 3) * (1 - clamp((tq - 2.0) / 1.0)))
        piece(ctx, lambda: meera(ctx, MX, 1.0, tq, mood="firm" if tq > 0.6 else "sad", flip=False,
                                 joints=EKTARA, kinds=("fist", "relaxed"),
                                 front=lambda c: ektara(c, 40, -500, -96, -880, 0.9)), MX, tq, s=1.0, seed=1)
        if tq >= b["p"]:
            fumes = _ease((tq - b["v"]) / 0.4)
            piece(ctx, lambda: dasi(ctx, DX, 0.98, tq, mood="sad", joints=TRAY, flip=True,
                                    front=lambda c: (thaal(c, 40, -560, 0.9), pyala(c, 40, -640, 0.55, tq, fumes=fumes))),
                  DX, tq, s=0.98, enter=b["p"], side=1, seed=2)
        ctx.restore()
        pc.pulse(ctx, (tq - b["v"]) / 0.7, col=(0.75, 0.05, 0.08), a=0.5)
        pc.label(ctx, 540, 330, ["RISHTA", "TOOTA"], t - 0.05, red=("TOOTA",), size=100, seed=1)
        if tq < b["v"]:
            pc.label(ctx, 540, 470, ["EK", "PYAALA..."], t - b["p"], size=74, bg="#FFF2D0", seed=2)
        else:
            pc.label(ctx, 540, 470, ["USMEIN", "VISH!"], t - b["v"], red=("VISH!",), size=82, bg="#FFF2D0", seed=3)
        pc.grain(ctx)


class Mahal(Cued):
    """Chittor at dusk (camera slides from the Vijay Stambh to the palace, Meera walks the rampart road); MANDIR cuts
    into the palace temple where she dances before Giridhar (pose flips every half second); APMAAN: Rana strides in
    from the right pointing, push in on his face."""

    def beats(self, d):
        return {"m": self.cue("MANDIR", d * 0.45), "a": self.cue("APMAAN", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["m"], "whoosh"), (b["a"], "thud"), (b["a"] + 0.2, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["m"]:
            u = clamp(tq / max(b["m"], 0.1))
            ctx.save()
            pc.cam(ctx, lerp(640, 480, ease_in_out(u)), lerp(900, 1050, ease_in_out(u)), lerp(1.15, 1.02, u), k=1.0)
            chittor(ctx, tq)
            MX = lerp(330, 470, u)
            ctx.save()
            ctx.translate(0, -abs(math.sin(tq * 6)) * 8)
            piece(ctx, lambda: meera(ctx, MX, 0.9, tq, mood="calm", joints=EKTARA, kinds=("fist", "relaxed"),
                                     front=lambda c: ektara(c, 40, -500, -96, -880, 0.9)), MX, tq, s=0.9, seed=1)
            ctx.restore()
            ctx.restore()
            pc.label(ctx, 540, 330, ["CHITTOD", "KI", "RAANI"], t - 0.1, red=("CHITTOD",), size=90, seed=4)
            pc.label(ctx, 540, 470, ["MEERA"], t - 0.5, size=80, bg="#FFF2D0", seed=5)
        else:
            u = tq - b["m"]
            angry = tq >= b["a"]
            push = _ease((tq - b["a"] - 0.35) / 0.6)
            RX, RS = 830, 0.98
            pose = DANCE_A if int(tq * 2) % 2 == 0 else DANCE_B
            ctx.save()
            pc.cam(ctx, lerp(520, RX - 40, push), lerp(head_y(1.0) + 200, head_y(RS) + 90, push), lerp(1.0, 1.75, push), k=1.0)
            mandir(ctx, tq, glow_a=0.5)
            spin = 30 * math.sin(tq * 3.2)
            piece(ctx, lambda: meera(ctx, 300 + spin, 0.96, tq, mood="bhav", joints=pose, kinds=("open", "open"), flip=int(tq * 2) % 4 >= 2),
                  300 + spin, tq, s=0.96, seed=1)
            pc.bits(ctx, tq, n=16, seed=7, cols=("#FF8A2A", "#FFD23A", "#FFF2D0"), fall=70, drift=30, size=(5, 10), a=0.8)
            if angry:
                piece(ctx, lambda: rana(ctx, RX, RS, tq, mood="anger", joints=POINT, kinds=("fist", "open"), flip=True),
                      RX, tq, s=RS, enter=b["a"], side=1, seed=3, wide=1.2)
            ctx.restore()
            pc.pulse(ctx, (tq - b["a"] - 0.2) / 0.6, a=0.45)
            if not angry:
                pc.label(ctx, 540, 330, ["GIRDHAR", "KE", "AAGE"], u, red=("GIRDHAR",), size=86, seed=6)
            else:
                pc.label(ctx, 540, 330, ["RAANA", "KA", "APMAAN"], t - b["a"], red=("APMAAN",), size=86, seed=7)
            pc.tear_in(ctx, u)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Taane(Cued):
    """Zenana hall: close on Udabai jabbing a finger (talking), Meera's calm profile at the edge; on RISHTEDAARON a
    courtier turns his back and walks off frame; on BHARE pull back wide: Meera small and alone, lanterns dim."""

    def beats(self, d):
        return {"r": self.cue("RISHTEDAARON", d * 0.25), "b": self.cue("BHARE", d * 0.5), "a": self.cue("AKELI", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["r"], "thud"), (b["b"], "whoosh"), (b["a"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        wide = _ease((tq - b["b"]) / 1.0)
        dim = 0.55 * _ease((tq - b["a"]) / 0.8)
        UX, MX, SX = 300, 840, 560
        walk = clamp((tq - b["r"]) / 1.2)
        ctx.save()
        if tq < b["r"]:
            pc.cam(ctx, lerp(UX + 20, UX + 60, clamp(tq / max(b["r"], 0.1))), head_y(1.0) + 60, 1.7, k=1.0)
        else:
            pc.cam(ctx, lerp(560, 560, wide), lerp(head_y(1.0) + 160, 980, wide), lerp(1.15, 0.78, wide), k=1.0)
        zenana(ctx, tq, dim=dim)
        if wide < 0.6:
            piece(ctx, lambda: uda(ctx, UX, 1.0, tq, mood="anger", joints=TAUNT, kinds=("relaxed", "open"), flip=False,
                                   talk=tq < b["r"]), UX, tq, s=1.0, seed=2, a=1 - wide / 0.6)
        if b["r"] <= tq and walk < 1:
            SXX = lerp(SX, 1180, _ease(walk))
            piece(ctx, lambda: saamant(ctx, SXX, 0.96, tq, mood="firm", joints=TURN, flip=False), SXX, tq, s=0.96, seed=4)
        ms = lerp(1.0, 0.92, wide)
        mx = lerp(MX, 540, wide)
        piece(ctx, lambda: meera(ctx, mx, ms, tq, mood="sad" if tq > b["a"] else "calm", flip=True, joints=EKTARA,
                                 kinds=("fist", "relaxed"), front=lambda c: ektara(c, 40, -500, -96, -880, 0.9)), mx, tq, s=ms, seed=1)
        pc.bits(ctx, tq, n=12, seed=8, cols=("#FFF2D0", "#C8B8A0"), fall=20, drift=40, size=(3, 6), a=0.5 * wide)
        ctx.restore()
        if tq < b["b"]:
            pc.label(ctx, 540, 330, ["NANAD", "KE", "TAANE"], t - 0.1, red=("TAANE",), size=92, seed=8)
            pc.label(ctx, 540, 470, ["SABNE", "MUNH", "MODA"], t - b["r"], size=66, bg="#FFF2D0", seed=9)
        else:
            pc.label(ctx, 540, 330, ["BILKUL", "AKELI"], t - b["b"], red=("AKELI",), size=100, seed=10)
        pc.pulse(ctx, (tq - b["a"]) / 0.8, col=(0.2, 0.3, 0.7), a=0.4)
        pc.tear_in(ctx, t, col="#18283A")
        pc.grain(ctx)


class Pyala(Cued):
    """Moonlit chamber: Meera sits on the gaddi tuning the ektara; the dasi enters with the thaal and cup; on
    CHARANAAMRIT close on the dasi (talking, eyes down); on JAANTI close on Meera's calm face; on VISH an insert of the
    cup with green fumes (shake, pulse)."""

    def beats(self, d):
        return {"c": self.cue("CHARANAAMRIT", d * 0.30), "j": self.cue("JAANTI", d * 0.58), "v": self.cue("ISMEIN", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["c"], "shimmer"), (b["j"], "thud"), (b["v"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        MX, MS, DX = 330, 1.0, 800
        sx, sy = pc.shake(tq, b["v"], amp=14)
        fumes = _ease((tq - b["v"]) / 0.4)
        ctx.save()
        ctx.translate(sx, sy)
        if tq < b["c"]:
            u = clamp(tq / max(b["c"], 0.1))
            pc.cam(ctx, 560, lerp(1060, 1000, u), lerp(1.0, 1.1, u), k=1.0)
        elif tq < b["j"]:
            pc.cam(ctx, DX - 40, head_y(0.98) + 60, 1.75, k=1.0)
        elif tq < b["v"]:
            pc.cam(ctx, MX + 30, head_y(MS) + m.SIT * MS + 60, lerp(1.7, 1.9, clamp((tq - b["j"]) / 1.0)), k=1.0)
        else:
            pc.cam(ctx, DX - 120, FG - 620, lerp(1.6, 2.1, _ease((tq - b["v"]) / 0.6)), k=1.0)
        kaksh(ctx, tq)
        pl = 0.0 if tq < b["c"] else (tq * 3) % 1
        piece(ctx, lambda: meera(ctx, MX, MS, tq, mood="calm" if tq < b["j"] else "firm", sit=True, joints=EKTARA, kinds=("fist", "relaxed"),
                                 front=lambda c: ektara(c, 40, -500, -96, -880, 0.9, pluck=pl)), MX, tq, s=MS, seed=1,
              feet=FG + m.SIT * MS)
        piece(ctx, lambda: dasi(ctx, DX, 0.98, tq, mood="sad" if tq < b["v"] else "shock", joints=TRAY, flip=True,
                                talk=b["c"] <= tq < b["j"], look=(0, 0.6),
                                front=lambda c: (thaal(c, 40, -560, 0.9), pyala(c, 40, -640, 0.55, tq, fumes=fumes))),
              DX, tq, s=0.98, enter=0.15, side=1, seed=2)
        pc.bits(ctx, tq, n=10, seed=11, cols=("#DDE8FF", "#FFF2D0"), fall=15, drift=30, size=(2, 5), y0=400, y1=1100, a=0.6)
        ctx.restore()
        pc.pulse(ctx, (tq - b["v"]) / 0.7, col=(0.1, 0.55, 0.1), a=0.45)
        if tq < b["j"]:
            pc.label(ctx, 540, 330, ["CHARANAAMRIT?"], t - b["c"], red=("CHARANAAMRIT?",), size=92, seed=11)
        elif tq < b["v"]:
            pc.label(ctx, 540, 330, ["MEERA", "JAANTI", "THEEN"], t - b["j"], red=("JAANTI",), size=86, seed=12)
        else:
            pc.label(ctx, 540, 330, ["ISMEIN", "VISH", "HAI"], t - b["v"], red=("VISH",), size=96, seed=13)
        pc.tear_in(ctx, t, col="#0E1430")
        pc.grain(ctx)


class Shlok(Cued):
    """Gold: Meera holds the cup at her chest, Shri Krishna rises in rays behind her (GEETA 6.30); on PYAALE push into
    the cup: Giridhar's face shines on its surface, Meera looks down at it with bhav."""

    def beats(self, d):
        return {"j": self.cue("JAGAH", d * 0.25), "o": self.cue("OJHAL", d * 0.5), "p": self.cue("PYAALE", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["j"], "shimmer"), (b["p"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        rise = _ease((tq - 0.2) / 1.2)
        push = _ease((tq - b["p"]) / 0.8)
        MX, MS, KX = 400, 1.02, 700
        ctx.save()
        pc.cam(ctx, lerp(560, MX + 20, push), lerp(980, FG - 730 * MS, push), lerp(1.0, 1.75, push), k=1.0)
        golden(ctx, tq, a=0.6 + 0.4 * rise)
        glow(ctx, KX, head_y(1.08) + 60, 420, GOLD_A, 0.45 * rise)
        if rise > 0:
            piece(ctx, lambda: m.krishna(ctx, KX, FG - 40 * (1 - rise), 1.08, tq, pose="bless", look=-0.15, halo=rise), KX, tq, s=1.08,
                  wide=1.5, seed=3, a=rise * (1 - clamp(push * 1.6)))
        piece(ctx, lambda: meera(ctx, MX, MS, tq, mood="bhav" if tq > b["o"] else "calm", joints=CUP, kinds=("relaxed", "relaxed"),
                                 look=(0.2, 0.9) if push > 0.2 else (0, 0),
                                 front=lambda c: pyala(c, 0, -650, 0.62, tq, fumes=0.6 * (1 - push), gold=push, face=push)),
              MX, tq, s=MS, seed=1)
        pc.bits(ctx, tq, n=24, seed=9, cols=("#FFD86A", "#FFF2D0", "#F3CD72"), fall=-60, drift=30, size=(4, 9), a=0.8)
        ctx.restore()
        pc.label(ctx, 540, 330, ["GEETA", "6.30"], t - 0.15, red=("6.30",), size=100, seed=14)
        if tq < b["p"]:
            pc.label(ctx, 540, 470, ["KABHI", "OJHAL", "NAHI"], t - b["o"], red=("OJHAL",), size=70, bg="#FFF2D0", seed=15)
        else:
            pc.label(ctx, 540, 470, ["PYAALE", "MEIN", "GIRDHAR"], t - b["p"], red=("GIRDHAR",), size=70, bg="#FFF2D0", seed=16)
        pc.tear_in(ctx, t, col="#3A1A08")
        pc.grain(ctx)


class Vish(Cued):
    """Chamber, close two-shot: Meera lifts the cup and drinks, smiling; the dasi gasps behind (shake). On SUBAH cut to
    the bright morning temple: Meera plays the ektara before Giridhar, Rana and Udabai stand frozen in the door; on
    AMRIT a gold burst."""

    def beats(self, d):
        return {"s": self.cue("SUBAH", d * 0.3), "g": self.cue("GA RAHI", d * 0.55), "a": self.cue("AMRIT", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.3, "thud"), (b["s"], "ghanti"), (b["g"], "shimmer"), (b["a"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["s"]:
            lift = _ease(tq / 0.6)
            sx, sy = pc.shake(tq, 0.6, amp=10)
            J = tuple(tuple(lerp(a, c, lift) for a, c in zip(pa, pb)) for pa, pb in zip(CUP, DRINK))
            cx, cy = lerp(0, 74, lift), lerp(-650, -770, lift)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 560, head_y(1.0) + 110, lerp(1.4, 1.52, clamp(tq / max(b["s"], 0.1))), k=1.0)
            kaksh(ctx, tq)
            piece(ctx, lambda: dasi(ctx, 740, 0.94, tq, mood="shock", joints=GASP, kinds=("relaxed", "relaxed"), flip=True), 740, tq, s=0.94, seed=2)
            piece(ctx, lambda: meera(ctx, 420, 1.0, tq, mood="smile", joints=J, kinds=("relaxed", "relaxed"),
                                     front=lambda c: pyala(c, cx, cy, 0.5, tq, fumes=0.5 * (1 - lift), tilt=0.5 * lift)), 420, tq, s=1.0, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["MUSKURAAKAR", "PEE", "GAYIN"], t - 0.1, red=("PEE",), size=78, seed=17)
        else:
            u = tq - b["s"]
            gold = _ease((tq - b["a"]) / 0.5)
            push = _ease((tq - b["a"] - 0.2) / 0.7)
            ctx.save()
            pc.cam(ctx, lerp(540, 810, push), lerp(1000, head_y(0.96) + 110, push), lerp(1.0, 1.65, push), k=1.0)
            mandir(ctx, tq, morning=1.0, glow_a=0.4 + 0.6 * gold)
            pl = (tq * 3) % 1
            piece(ctx, lambda: meera(ctx, 250, 0.98, tq, mood="joy", joints=EKTARA, kinds=("fist", "relaxed"), talk=True,
                                     front=lambda c: ektara(c, 40, -500, -96, -880, 0.9, pluck=pl)), 250, tq, s=0.98, seed=1)
            piece(ctx, lambda: uda(ctx, 690, 0.9, tq, mood="shock", joints=GASP, kinds=("relaxed", "relaxed"), flip=True), 690, tq, s=0.9,
                  seed=5)
            piece(ctx, lambda: rana(ctx, 910, 0.96, tq, mood="shock", joints=SHOCK, kinds=("open", "open"), flip=True), 910, tq, s=0.96,
                  seed=3, wide=1.2)
            pc.bits(ctx, tq, n=26, seed=12, cols=("#FFD86A", "#FFF2D0", "#F3CD72"), fall=-80, drift=30, size=(4, 9), a=gold)
            ctx.restore()
            pc.pulse(ctx, (tq - b["a"]) / 0.7, col=(1.0, 0.8, 0.3), a=0.45)
            pc.label(ctx, 540, 330, ["MAHAL", "HAIRAAN"], u, red=("HAIRAAN",), size=96, seed=18)
            pc.label(ctx, 540, 470, ["VISH", "BANA", "AMRIT"], t - b["a"], red=("AMRIT",), size=74, bg="#FFF2D0", seed=19)
            pc.tear_in(ctx, u)
        pc.tear_in(ctx, t, col="#2A140A")
        pc.grain(ctx)


class Raah(Cued):
    """The road out of Chittor: Meera walks (camera trucks with her, the fort small behind); on IKTAARA a sadhu with
    kartal falls in, then a villager with a dholak; on JISE pull back wide: a crowd fills the road, petals fly."""

    def beats(self, d):
        return {"i": self.cue("IKTAARA", d * 0.25), "j": self.cue("JISE", d * 0.55), "k": self.cue("KARODON", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["i"], "ghanti"), (b["i"] + 0.6, "thud"), (b["j"], "shimmer"), (b["k"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        wide = _ease((tq - b["j"]) / 1.0)
        bob = -abs(math.sin(tq * 6)) * 8
        scroll = tq * 160
        MX = 600
        ctx.save()
        if tq < b["i"]:
            pc.cam(ctx, MX - 20, head_y(1.0) + 120, lerp(1.5, 1.3, clamp(tq / max(b["i"], 0.1))), k=1.0)
        else:
            pc.cam(ctx, lerp(520, 540, wide), lerp(head_y(1.0) + 200, 1000, wide), lerp(1.05, 0.9, wide), k=1.0)
        raah(ctx, tq, scroll=scroll, crowd=_ease((tq - b["j"] + 0.2) / 1.2))
        clap = abs(math.sin(tq * 8))
        if tq >= b["i"]:
            piece(ctx, lambda: sadhu(ctx, 330, 0.92, tq, mood="joy", joints=KARTAL, kinds=("fist", "fist"),
                                     front=lambda c: kartal(c, 0, -650, clap)), 330, tq, s=0.92, enter=b["i"], side=-1, seed=6)
        if tq >= b["i"] + 0.6:
            piece(ctx, lambda: gramin(ctx, 120, 0.9, tq, mood="joy", joints=DHOLAK, kinds=("open", "open"),
                                      front=lambda c: dholak(c, 0, -480, 0.95, hit=clap)), 120, tq, s=0.9, enter=b["i"] + 0.6, side=-1, seed=7)
        ctx.save()
        ctx.translate(0, bob)
        pl = (tq * 3) % 1
        piece(ctx, lambda: meera(ctx, MX, 1.0, tq, mood="joy", joints=EKTARA, kinds=("fist", "relaxed"), talk=tq > b["i"],
                                 front=lambda c: ektara(c, 40, -500, -96, -880, 0.9, pluck=pl)), MX, tq, s=1.0, seed=1)
        ctx.restore()
        pc.bits(ctx, tq, n=26, seed=13, cols=("#FF8A2A", "#FFD23A", "#E8302A", "#FFF2D0"), fall=90, drift=40, size=(6, 12), a=0.3 + 0.7 * wide)
        ctx.restore()
        if tq < b["i"]:
            pc.label(ctx, 540, 330, ["MAHAL", "CHHODA"], t - 0.1, red=("CHHODA",), size=96, seed=20)
        elif tq < b["j"]:
            pc.label(ctx, 540, 330, ["GAANV", "GAANV", "LOG"], t - b["i"], red=("LOG",), size=90, seed=21)
        else:
            pc.label(ctx, 540, 330, ["KARODON", "GAATE", "HAIN"], t - b["j"], red=("KARODON",), size=86, seed=22)
        pc.tear_in(ctx, t, col="#4A6AA8")
        pc.grain(ctx)


class Ant(Cued):
    """Vrindavan ghat at dusk: Meera in namaste, Shri Krishna with the flute beside her, the sadhu and the villager at
    the edges; takeaway label, the question, the tease; the last 0.4 s dissolves into frame 0 of the hook (loop)."""

    def beats(self, d):
        return {"b": self.cue("BHAGWAN", d * 0.2), "q": self.cue("AAP", d * 0.45), "k": self.cue("KAL", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["q"], "ghanti"), (b["k"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease((tq - b["b"]) / 0.6)
        q = _ease((tq - b["q"]) / 0.8)
        ctx.save()
        pc.cam(ctx, lerp(560, 470, q), lerp(1020, head_y(1.0) + 160, q), lerp(1.0, 1.4, q), k=1.0)
        vrindavan(ctx, tq, a=0.5 + 0.5 * u)
        glow(ctx, 680, head_y(1.0), 380, GOLD_A, 0.3 + 0.2 * u)
        piece(ctx, lambda: gramin(ctx, 990, 0.82, tq, mood="smile", joints=NAMASTE, kinds=(None, None), flip=True), 990, tq, s=0.82, seed=7)
        piece(ctx, lambda: sadhu(ctx, 110, 0.84, tq, mood="joy", joints=NAMASTE, kinds=(None, None)), 110, tq, s=0.84, seed=6)
        piece(ctx, lambda: m.krishna(ctx, 700, FG, 1.0, tq, pose="flute", halo=0.6 + 0.4 * u, flip=True), 700, tq, s=1.0, wide=1.5, seed=3)
        piece(ctx, lambda: meera(ctx, 380, 0.98, tq, mood="bhav", joints=NAMASTE, kinds=(None, None),
                                 front=lambda c: m.joined_hands(c, 0, -616, MEERA_SKIN, 1.12)), 380, tq, s=0.98, seed=1)
        pc.bits(ctx, tq, n=28, seed=14, cols=("#FFD86A", "#F3CD72", "#FF9A3A", "#FFF2D0"), fall=120, drift=40, a=0.5 + 0.5 * u)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["AKELAPAN", "="], t - 0.1, red=("AKELAPAN",), size=92, seed=23)
            pc.label(ctx, 540, 470, ["BHAGWAN", "KO", "BHOOLNA"], t - b["b"], red=("BHOOLNA",), size=70, bg="#FFF2D0", seed=24)
        elif tq < b["k"]:
            pc.label(ctx, 540, 330, ["AAP", "KISE", "YAAD", "KARTE?"], t - b["q"], red=("KISE",), size=80, seed=25)
        else:
            pc.label(ctx, 540, 330, ["KAL:", "HIMMAT"], t - b["k"], red=("HIMMAT",), size=96, seed=26)
            pc.label(ctx, 540, 470, ["GEETA", "NIYAM", "24"], t - b["k"] - 0.2, red=("24",), size=66, bg="#FFF2D0", seed=27)
        pc.tear_in(ctx, t, col="#3A1A3A")
        pc.grain(ctx)
        if t > d - 0.15:
            v = clamp((t - (d - 0.15)) / 0.15)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook, Mahal, Taane, Pyala, Shlok, Vish, Raah, Ant]
SCENE_CLASSES = {"hook": Hook, "mahal": Mahal, "taane": Taane, "pyala": Pyala, "shlok": Shlok, "vish": Vish, "raah": Raah,
                 "ant": Ant}

UPLOAD = {
    "titles": [
        "Akelapan Kaise Door Kare? Meera Ka Vish, Geeta 6.30 #shorts",
        "Rana Ne Meera Ko Vish Bheja, Phir Kya Hua? #shorts",
        "Poore Mahal Ne Chhoda, Phir Bhi Meera Akeli Nahi Thi #shorts",
    ],
    "thumb_text": "MUSKURAAKAR PEE GAYI",
    "queries": ["akelapan kaise door kare", "meera vish", "geeta 6.30"],
    "description": (
        "Akelapan kaise door kare? Meera ka vish ka pyala aur Geeta 6.30 — 28 Din, 28 Geeta Niyam, Day 23.\n\n"
        "Chittod ki Rani Meera pati ke jaane ke baad mandir mein Giridhar ke aage naachti thin. Raana ko ye apmaan laga, "
        "nanad Ooda ne taane maare, rishtedaaron ne munh mod liya. Ek shaam daasi sone ka pyala laayi: charanamrit. "
        "Usmein vish tha. Geeta 6.30 kehti hai: jo mujhe har jagah dekhta hai, main usse kabhi ojhal nahi hota. "
        "Meera ne pyaale mein bhi Giridhar ko dekha aur muskuraakar pee gayin. Vish amrit ban gaya.\n\n"
        "Kal ka Geeta Niyam: Jab himmat tootne lage.\n\n"
        "Srot: Shrimad Bhagavad Gita 6.30; Nabhadas ki Bhaktamal (Meera ka chhappay, 'garal amrit jyon piyo') aur "
        "Priyadas ki teeka; Meerabai ke pad ('Mere to Giridhar Gopal', 'vish ka pyala Rana bhejya'). Bhakti-parampara "
        "ki katha.\n\n"
        "Aap akele hote hain, to kise yaad karte hain? Comment mein likhiye."
    ),
    "tags": ["geeta niyam 23", "akelapan kaise door kare", "meera bai", "meera vish ka pyala", "bhagavad gita 6.30",
             "giridhar gopal", "divya rahasya", "geeta updesh"],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#MeeraBai"],
    "pinned_comment": "Poore mahal ne Meera ko akela chhoda, par Giridhar ek pal door nahi hue. Aap akele hote hain, to kise yaad karte hain? 🙏",
}


def thumbnail(ctx):
    MS = 1.1
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 560, head_y(MS) + 230, 1.72, k=1.0, ay=1120)
    golden(ctx, tq)
    glow(ctx, 740, head_y(1.1) + 40, 380, GOLD_A, 0.5)
    piece(ctx, lambda: m.krishna(ctx, 740, FG, 1.1, tq, pose="stand", look=-0.2, halo=0.9), 740, tq, s=1.1, wide=1.5, seed=3)
    piece(ctx, lambda: meera(ctx, 390, MS, tq, mood="smile", joints=CUP, kinds=("relaxed", "relaxed"),
                             front=lambda c: pyala(c, 0, -650, 0.62, tq, fumes=0.8)), 390, tq, s=MS, seed=1)
    ctx.restore()

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.75)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("MUSKURAAKAR", 205, 150, (1.0, 1.0, 1.0), 16)
    big("PEE GAYI!", 360, 150, hexc("#7CFF7A"), 20)
    text(ctx, "GEETA NIYAM - DAY 23", 540, 1760, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
