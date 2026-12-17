"""Reality Shift biography Short (~2:45) - Flying Officer Nirmal Jit Singh Sekhon, PVC: the man who wanted to be "number two".

Facts and where they come from (see SOURCES):
- 14 Dec 1971, Srinagar: six F-86 Sabres from Peshawar (four bombers, two escorts); Gnats of 18 Squadron, Ghumman leading,
  Sekhon No 2; bombs fell on the runway as he rolled (PVC citation, Tufail, The Quint).
- 26 years old; village Issewal near Ludhiana; father a Warrant Officer in the IAF; six feet tall in the smallest fighter;
  called everyone "Brother"; Jawa motorcycle; "had not been married long"; "I want to be your permanent #2"; feared the war
  would end before he fought; fog, no radar in the valley; the CAP control's "call off the scramble" never reached the
  pilots (The Quint, Swarajya).
- One Sabre fired about 1,800 rounds and ran dry without hitting him; last radio words "I think I have been hit. Ghuman, come
  and get them"; ejection attempted too low (Kaiser Tufail, PAF). 37 bullet marks on the wreckage (Swarajya).
- Disputed on purpose in the script: the citation credits two Sabres hit, the Pakistani account says none was lost.
- Not used: whether his remains were found (sources disagree), birth year (1943 / 1945).
"""

import importlib
import json
import math
import sys

import cairo

from core import airwar as aw
from core import delivery
from core import engine
from core import figures as fg
from core import himalaya as hm
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, flag, flash, form, mix, person, soft, sparks, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "NIRMAL JIT SINGH SEKHON PVC BIOGRAPHY 14 DECEMBER 1971"
OUTPUTS = {"edge": "sekhon_pvc_short.mp4", "files": "sekhon_pvc_short.mp4"}
LEGO = {"header": "clean", "caption": "plain", "transition": "fade", "palette": "khaki", "ending": "prompt"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.32
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 76
MUSIC_STYLE = "veer"
MUSIC_VOLUME = 0.17
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 178.0          # YouTube counts up to 3 minutes as a Short

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")

SOURCES = [
    "Nirmal Jit Singh Sekhon (Wikipedia) - https://en.wikipedia.org/wiki/Nirmal_Jit_Singh_Sekhon",
    "Bharat Rakshak: service record and the Gazette citation - https://www.bharat-rakshak.com/indianairforce/database/10877/",
    "Air Cdre M Kaiser Tufail (PAF): A Hard Nut to Crack - http://kaiser-aeronaut.blogspot.com/2008/11/hard-nut-to-crack.html",
    "The Quint: 'Brother' Sekhon, with Air Cdre B S Ghumman's own memories - https://www.thequint.com/news/india/"
    "remember-nirmal-jit-sekhon-iafs-only-param-vir-chakra-winner",
    "The Tribune (AVM Arjun Subramaniam): Courage over Srinagar - https://tribuneindia.com/news/courage-over-srinagar-flying-officer-sekhon-215546",
    "Swarajya: The Lone Warrior Who Went Down Fighting - https://swarajyamag.com/defence/"
    "flying-officer-nirmal-jit-singh-sekhon-the-lone-warrior-who-went-down-fighting",
]

# ============================================================ people

SUIT = (hexc("#93A3B4"), hexc("#5A6B7E"), hexc("#232E3C"))
BLUE = (hexc("#8FB0D8"), hexc("#4E739E"), hexc("#1C3250"))
PAKS = (hexc("#A8A484"), hexc("#6E6C4C"), hexc("#2C2C1C"))
MAROON = (hexc("#D8485A"), hexc("#A01E34"), hexc("#4A0A16"))
_S = {"skin": fg.TAN, "cloth": SUIT, "hat": "turban", "hatc": (hexc("#5A84C0"), hexc("#2A4A82"), hexc("#0E1E3E")), "tache": "#17131C", "beard": "#1E181C",
      "hair": "#17131C", "age": 0.05, "iris": "#3A2414", "medals": 0}
fg.WHO.update({
    "sekhon": _S,
    "sekhon_f": {**_S, "hat": "none"},
    "sekhon_blue": {**_S, "cloth": BLUE, "rank": True, "medals": 1},
    "sekhon_wed": {**_S, "cloth": (hexc("#FFF2D8"), hexc("#E0C08A"), hexc("#8A6430")), "hatc": (hexc("#FF8AA8"), hexc("#D03A66"), hexc("#6A1030"))},
    "ghumman": {**_S, "skin": fg.FAIR, "hatc": (hexc("#A8B0A0"), hexc("#6A7466"), hexc("#2A3028")), "age": 0.45, "beard": "#2A221E", "tache": "#2A221E"},
    "ghumman_f": {**_S, "skin": fg.FAIR, "hat": "none", "age": 0.45},
    "pita": {**_S, "cloth": BLUE, "hatc": BLUE, "age": 0.75, "beard": "#B8B2A8", "tache": "#C8C2B8", "medals": 2},
    "pak_f": {"skin": fg.FAIR, "cloth": PAKS, "hat": "none", "hatc": PAKS, "tache": "#1C1614", "hair": "#1C1614", "age": 0.3, "iris": "#3A2414", "medals": 0},
    "pak_off": {"skin": fg.FAIR, "cloth": BLUE, "hat": "hair", "tache": "#8A8680", "hair": "#8A8680", "age": 0.85, "iris": "#4A3A22", "medals": 3, "rank": True},
    "dulhan": {"skin": fg.TAN, "cloth": MAROON, "hat": "bun", "hair": "#1A1418", "age": 0.0, "iris": "#3A2212", "woman": True, "medals": 0},
})


# ============================================================ the script: (key, accent, visual, tone, [(Hindi, ROMAN)])

LINES = [
    ("chhah", RED, "Gnat head-on on the runway, six Sabres above, a bomb bursts behind it", "hook",
     [("छह दुश्मन जहाज सिर पर थे,", "CHHAH DUSHMAN JAHAAZ SIR PAR THE,"), ("और रनवे पर बम गिर रहे थे।", "AUR RUNWAY PAR BOMB GIR RAHE THE.")]),
    ("daud", SKY, "The tiny Gnat races down the bombed runway", "build",
     [("तभी एक छोटा सा जहाज,", "TABHI EK CHHOTA SA JAHAAZ,"), ("उसी रनवे पर दौड़ पड़ा।", "USI RUNWAY PAR DAUD PADA.")]),
    ("ladka", GOLD, "Cockpit close-up, then the lone Gnat under a sky of Sabres", "tell",
     [("उसमें बैठा लड़का", "USMEIN BAITHA LADKA"), ("सिर्फ छब्बीस साल का था,", "SIRF 26 SAAL KA THA,"), ("और ये लड़ाई उसे", "AUR YE LADAAI USE"), ("अकेले लड़नी थी।", "AKELE LADNI THI.")]),
    ("shabd", GOLD, "A radio set on a wooden desk, the needle jumps; pilot's lips at the mask", "low",
     [("आखिर में उसने रेडियो पर जो कहा,", "AAKHIR MEIN USNE RADIO PAR JO KAHA,"), ("वो शब्द आज भी याद किए जाते हैं।", "WO SHABD AAJ BHI YAAD KIYE JAATE HAIN.")]),
    ("naam", SAFFRON, "Sekhon smiles, turban and flying suit; then the village in mustard fields", "tell",
     [("उसका नाम था", "USKA NAAM THA"), ("निर्मलजीत सिंह सेखों,", "NIRMALJIT SINGH SEKHON,"), ("और घर था लुधियाना के पास", "AUR GHAR THA LUDHIANA KE PAAS"), ("एक गांव में।", "EK GAON MEIN.")]),
    ("pita", SKY, "Father in air force blue and a small boy look up at a jet", "tell",
     [("पिता वायुसेना में वारंट अफसर थे,", "PITA VAYUSENA MEIN WARRANT OFFICER THE,"), ("तो बेटा बचपन से ही", "TO BETA BACHPAN SE HI"), ("जहाजों का दीवाना हो गया।", "JAHAAZON KA DEEWANA HO GAYA.")]),
    ("kad", GOLD, "Six-foot Sekhon stands beside the tiny Gnat, then folds into the cockpit", "sly",
     [("कद पूरे छह फुट का था,", "KAD POORE CHHAH FOOT KA THA,"), ("पर उड़ाने को मिला", "PAR UDAANE KO MILA"), ("सबसे छोटा जहाज नैट।", "SABSE CHHOTA JAHAAZ GNAT.")]),
    ("brother", GOLD, "Crew room: Sekhon greets everyone with open arms", "sly",
     [("वो हर किसी को", "WO HAR KISI KO"), ("ब्रदर कहकर बुलाता था,", "BROTHER KEHKAR BULATA THA,"), ("तो सबने उसका नाम ही", "TO SABNE USKA NAAM HI"), ("ब्रदर रख दिया।", "BROTHER RAKH DIYA.")]),
    ("jawa", SAFFRON, "The Jawa motorcycle; a framed wedding photograph", "tell",
     [("उसके पास एक भारी", "USKE PAAS EK BHAARI"), ("जावा मोटरसाइकिल थी,", "JAWA MOTORCYCLE THI,"), ("और शादी को", "AUR SHAADI KO"), ("ज्यादा समय नहीं हुआ था।", "ZYADA SAMAY NAHI HUA THA.")]),
    ("number", GOLD, "Sekhon and Ghumman at the duty board: 1 GHUMMAN, 2 SEKHON", "tell",
     [("उसने अपने सीनियर घुम्मन से कहा था,", "USNE APNE SENIOR GHUMMAN SE KAHA THA,"), ("कि मैं हमेशा आपका", "KI MAIN HAMESHA AAPKA"), ("नंबर दो रहूंगा।", "NUMBER 2 RAHOONGA.")]),
    ("jung", RED, "1971: Gnats fly over the snow peaks into Srinagar", "build",
     [("फिर इकहत्तर की जंग शुरू हुई,", "PHIR 1971 KI JUNG SHURU HUI,"), ("तो उसे श्रीनगर भेज दिया गया।", "TO USE SRINAGAR BHEJ DIYA GAYA.")]),
    ("dar", SKY, "Sekhon waits beside his Gnat, looking at the empty sky", "low",
     [("वहां उसे बस एक ही डर था,", "WAHAN USE BAS EK HI DAR THA,"), ("कि कहीं उसके लड़ने से पहले", "KI KAHIN USKE LADNE SE PEHLE"), ("जंग खत्म ना हो जाए।", "JUNG KHATAM NA HO JAYE.")]),
    ("kohra", SKY, "Fog over the airfield; a lookout with binoculars on the ridge", "low",
     [("चौदह दिसंबर की सुबह", "14 DECEMBER KI SUBAH"), ("घाटी में कोहरा था,", "GHAATI MEIN KOHRA THA,"), ("और वहां कोई रडार भी नहीं था।", "AUR WAHAN KOI RADAR BHI NAHI THA.")]),
    ("sabre", RED, "Six Sabres come out of the fog between the peaks", "build",
     [("पेशावर से छह सेबर जहाज उड़े,", "PESHAWAR SE CHHAH SABRE JAHAAZ UDE,"), ("और कोहरे में छिपकर", "AUR KOHRE MEIN CHHIPKAR"), ("श्रीनगर तक आ गए।", "SRINAGAR TAK AA GAYE.")]),
    ("chauki", RED, "The lookout shouts into the radio: hold the aircraft", "build",
     [("हमारी चौकी ने उन्हें देखा", "HAMARI CHAUKI NE UNHE DEKHA"), ("तो रेडियो पर कहा,", "TO RADIO PAR KAHA,"), ("कि अपने जहाज अभी मत उड़ाओ।", "KI APNE JAHAAZ ABHI MAT UDAAO.")]),
    ("sandesh", RED, "An unanswered radio handset crackles; the two pilots close their canopies", "punch",
     [("पर वो संदेश,", "PAR WO SANDESH,"), ("दोनों पायलटों तक पहुंचा ही नहीं।", "DONO PILOTON TAK PAHUNCHA HI NAHI.")]),
    ("saath", GREEN, "Ghumman's Gnat rolls; Sekhon shouts from the cockpit behind", "build",
     [("घुम्मन का जहाज आगे दौड़ा,", "GHUMMAN KA JAHAAZ AAGE DAUDA,"), ("तो पीछे से सेखों चिल्लाया", "TO PEECHHE SE SEKHON CHILLAYA"), ("कि मैं आपके साथ हूं ब्रदर।", "KI MAIN AAPKE SAATH HOON BROTHER.")]),
    ("bam", RED, "A bomb drops right behind the rolling Gnat; it bursts out of the smoke", "punch",
     [("तभी एक बम उसके जहाज के", "TABHI EK BOMB USKE JAHAAZ KE"), ("ठीक पीछे फटा,", "THEEK PEECHHE PHATA,"), ("पर वो धुएं को चीरकर उड़ गया।", "PAR WO DHUEN KO CHEERKAR UD GAYA.")]),
    ("akela", SKY, "Ghumman's jet fades into the fog; Sekhon looks around alone", "low",
     [("ऊपर कोहरे में", "UPAR KOHRE MEIN"), ("घुम्मन उससे बिछड़ गया,", "GHUMMAN USSE BICHHAD GAYA,"), ("और सेखों अकेला रह गया।", "AUR SEKHON AKELA REH GAYA.")]),
    ("chhodunga", GOLD, "The Gnat dives behind two Sabres, guns firing", "punch",
     [("फिर भी वो दो सेबर के पीछे लग गया,", "PHIR BHI WO DO SABRE KE PEECHHE LAG GAYA,"), ("और रेडियो पर बोला", "AUR RADIO PAR BOLA"), ("कि मैं इन्हें छोड़ूंगा नहीं।", "KI MAIN INHE CHHODUNGA NAHI.")]),
    ("goliyan", RED, "A Sabre fires at the weaving Gnat until its guns run dry", "build",
     [("एक सेबर ने उस पर", "EK SABRE NE US PAR"), ("अठारह सौ गोलियां चलाईं,", "1800 GOLIYAN CHALAI,"), ("पर सारी गोलियां", "PAR SAARI GOLIYAN"), ("खाली चली गईं।", "KHAALI CHALI GAYIN.")]),
    ("ped", GREEN, "Tree-top chase; two fresh Sabres dive from above", "build",
     [("वो पेड़ों की ऊंचाई पर लड़ता रहा,", "WO PEDON KI OONCHAI PAR LADTA RAHA,"), ("तभी ऊपर से", "TABHI UPAR SE"), ("दो और सेबर उतर आए।", "DO AUR SABRE UTAR AAYE.")]),
    ("dhuan", RED, "Hits on the Gnat; black smoke pours out", "low",
     [("इस बार गोलियां लग गईं,", "IS BAAR GOLIYAN LAG GAYIN,"), ("और नैट से काला धुआं", "AUR GNAT SE KAALA DHUAN"), ("निकलने लगा।", "NIKALNE LAGA.")]),
    ("aakhri", GOLD, "Sekhon, calm in the smoke, speaks his last words into the radio", "low",
     [("तब उसने आखिरी बार कहा,", "TAB USNE AAKHRI BAAR KAHA,"), ("कि शायद मुझे गोली लगी है घुम्मन", "KI SHAYAD MUJHE GOLI LAGI HAI GHUMMAN"), ("आप आकर इन्हें संभालो।", "AAP AAKAR INHE SAMBHALO.")]),
    ("zameen", RED, "The Gnat sinks behind the ridge; the canopy flies off; smoke rises far away", "low",
     [("उसने जहाज से निकलने की कोशिश की,", "USNE JAHAAZ SE NIKALNE KI KOSHISH KI,"), ("पर जमीन बहुत पास", "PAR ZAMEEN BAHUT PAAS"), ("आ चुकी थी।", "AA CHUKI THI.")]),
    ("nishan", GOLD, "A panel of the Gnat in the snow with thirty-seven holes, light through each", "low",
     [("बाद में जहाज का टुकड़ा मिला,", "BAAD MEIN JAHAAZ KA TUKDA MILA,"), ("तो उस पर सैंतीस गोलियों के", "TO US PAR 37 GOLIYON KE"), ("निशान थे।", "NISHAAN THE.")]),
    ("record", SKY, "Two files on one table: India's record, Pakistan's record", "tell",
     [("भारत का रिकॉर्ड कहता है", "BHARAT KA RECORD KEHTA HAI"), ("कि उसने दो सेबर को मारा,", "KI USNE DO SABRE KO MAARA,"), ("पर पाकिस्तान कहता है", "PAR PAKISTAN KEHTA HAI"), ("कि उसके सब जहाज लौट आए।", "KI USKE SAB JAHAAZ LAUT AAYE.")]),
    ("afsar", GREEN, "A retired Pakistani air force officer writes; he looks up with respect", "tell",
     [("पर पाकिस्तान के एक अफसर ने भी लिखा,", "PAR PAKISTAN KE EK AFSAR NE BHI LIKHA,"), ("कि वो लड़का अकेला", "KI WO LADKA AKELA"), ("मैदान में डटा रहा।", "MAIDAAN MEIN DATA RAHA.")]),
    ("chakra", GOLD, "The father receives the Param Vir Chakra; the medal fills the frame", "low",
     [("उसके पिता ने परमवीर चक्र लिया,", "USKE PITA NE PARAM VIR CHAKRA LIYA,"), ("और वायुसेना में ये सम्मान", "AUR VAYUSENA MEIN YE SAMMAAN"), ("आज तक किसी और को नहीं मिला।", "AAJ TAK KISI AUR KO NAHI MILA.")]),
    ("ek", SAFFRON, "The duty board: the 2 beside SEKHON becomes 1; Sekhon salutes before his Gnat", "punch",
     [("जो हमेशा नंबर दो रहना चाहता था,", "JO HAMESHA NUMBER 2 REHNA CHAHTA THA,"), ("वो वायुसेना का", "WO VAYUSENA KA"), ("नंबर एक बन गया।", "NUMBER 1 BAN GAYA.")]),
]
SPEC = [{"key": k, "accent": a, "text": "", "visual": v, "vo": [(tone, chunks)]} for k, a, v, tone, chunks in LINES]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "CHHAH": RED, "BOMB": RED, "CHHOTA": SKY, "26": GOLD, "AKELE": RED, "SHABD": GOLD, "NIRMALJIT": SAFFRON, "SEKHON": SAFFRON, "LUDHIANA": GOLD, "VAYUSENA": SKY,
    "GNAT": SKY, "BROTHER": GOLD, "JAWA": GOLD, "SHAADI": SAFFRON, "GHUMMAN": GREEN, "NUMBER": GOLD, "1971": RED, "SRINAGAR": SKY, "DAR": RED, "KOHRA": SKY, "RADAR": RED,
    "SABRE": RED, "SANDESH": GOLD, "AKELA": RED, "CHHODUNGA": GOLD, "1800": RED, "KHAALI": GREEN, "DHUAN": RED, "AAKHRI": GOLD, "GOLI": RED, "37": RED, "BHARAT": SAFFRON,
    "PAKISTAN": GREEN, "DATA": GOLD, "PARAM": GOLD, "VIR": GOLD, "CHAKRA": GOLD, "1": SAFFRON,
}


# ============================================================ places and props

def rim(ctx, x, y, r=560, c="#FFC880", a=.35):
    glow(ctx, x, y, r, hexc(c), a)


def face_shot(ctx, t, who, mood, s=3.0, cy=690, x=540, **kw):
    person(ctx, x, cy + 800 * s, s, t, who, full=True, mood=mood, pose=kw.pop("pose", "none"), **kw)


def pilot(ctx, t, who="sekhon_f", mood="firm", bank=0.0, bg=None, s=3.0, mask=False, dark=False, shake=0.0, look=(0, 0), z=1.0, **kw):
    """Cockpit close-up; the world tilts behind the canopy."""
    ctx.save()
    camera(ctx, 1.35, 540, 800)
    ctx.translate(540, 800)
    ctx.rotate(bank)
    ctx.translate(-540, -800)
    (bg or (lambda: aw.air(ctx, t, "storm", 900)))()
    ctx.restore()
    ctx.save()
    camera(ctx, z, 540, 720)
    ctx.translate(shake * 9 * math.sin(t * 47), shake * 9 * math.cos(t * 39))
    rim(ctx, 300, 560, 520, "#FFE0B0", .30)
    face_shot(ctx, t, who, mood, s, 700, look=look, front=lambda: aw.helmet(ctx, dark, mask), **kw)
    aw.canopy(ctx, t)
    ctx.restore()


def wood_room(ctx, t):
    """Crew room hut at Srinagar: plank walls, a frosted window, an iron stove and a hanging lamp."""
    def base(c):
        vgrad(c, ((0, "#1E1610"), (.3, "#7A5636"), (.6, "#5E4028"), (1, "#1A100A")))
        for k in range(9):
            y = 130 * k - 40
            form(c, [(fg.SPAN[0], y), (fg.SPAN[1], y), (fg.SPAN[1], y + 124), (fg.SPAN[0], y + 124)], mix(hexc("#8A6440"), (1, .85, .6), .12 * (k % 2)), hexc("#4A3018"), (0, y), (0, y + 124), k=0, w=3)
        c.rectangle(90, 300, 330, 400)
        g = cairo.LinearGradient(0, 300, 0, 700)
        g.add_color_stop_rgb(0, *hexc("#7AA0C4"))
        g.add_color_stop_rgb(1, *hexc("#E8F2FA"))
        c.set_source(g)
        c.fill()
        c.save()
        c.rectangle(90, 300, 330, 400)
        c.clip()
        hm.ridge(c, 690, 260, hexc("#FFFFFF"), hexc("#6A8AAE"), 4, 4)
        for x, y in ((90, 700), (420, 700), (90, 300), (420, 300)):
            soft(c, x, y, 120, 90, (1, 1, 1), .9)
        c.restore()
        for d in (90, 255, 420):
            line(c, [(d, 292), (d, 708)], hexc("#3A2212"), 15)
        for d in (300, 500, 700):
            line(c, [(82, d), (428, d)], hexc("#3A2212"), 15)
        form(c, [(fg.SPAN[0], 1130), (fg.SPAN[1], 1130), (fg.SPAN[1], H + 100), (fg.SPAN[0], H + 100)], hexc("#6A4A2E"), hexc("#140C06"), (0, 1130), (0, H), k=0, w=3)
        tube(c, [(960, -40), (960, 780)], [26, 26], (hexc("#6A7078"), hexc("#343A42"), hexc("#0E1014")), 8)
        form(c, [(870, 780), (1050, 780), (1070, 860), (1060, 1150), (860, 1150), (850, 860)], hexc("#5A6068"), hexc("#14161A"), (860, 0), (1060, 0), k=.05, w=3)
        form(c, [(900, 900), (1020, 900), (1020, 1020), (900, 1020)], hexc("#FFC04A"), hexc("#C0380E"), (0, 900), (0, 1020), k=.05, w=6, edge=hexc("#1A1C20"))
    fg.stamp(ctx, fg.cached("crewroom", base))
    glow(ctx, 960, 960, 330 + 20 * math.sin(t * 9), hexc("#FF9A3A"), .55)
    glow(ctx, 560, 160, 560, hexc("#FFD890"), .5)


def board(ctx, x, y, s, change=0.0):
    """Chalk duty board. change 0..1 wipes the 2 beside SEKHON and writes a 1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    soft(ctx, 14, 24, 360, 260, (0, 0, 0), .5)
    form(ctx, [(-330, -220), (330, -220), (330, 220), (-330, 220)], hexc("#B8824A"), hexc("#5A3618"), (-330, -220), (330, 220), k=0, w=3)
    form(ctx, [(-304, -194), (304, -194), (304, 194), (-304, 194)], hexc("#2E4A3E"), hexc("#16261E"), (-300, -190), (300, 190), k=0, w=2)
    for k in range(5):
        soft(ctx, -200 + 100 * k, -40 + 80 * rnd(k, 2), 130, 50, (1, 1, 1), .07)
    chalk = hexc("#F4F2E6")
    text(ctx, "18 SQUADRON", 0, -142, 58, hexc("#FFD98A"), font=CAPTION_FONT, bold=False)
    line(ctx, [(-260, -98), (260, -98)], chalk, 4, .7)
    text(ctx, "1", -230, -32, 92, chalk, font=CAPTION_FONT, bold=False, a=1 if change < .05 else .35)
    text(ctx, "GHUMMAN", 50, -32, 80, chalk, font=CAPTION_FONT, bold=False, a=1 if change < .05 else .5)
    text(ctx, "SEKHON", 34, 98, 80, chalk if change < .5 else hexc("#FFD21E"), font=CAPTION_FONT, bold=False)
    if change < .5:
        text(ctx, "2", -230, 98, 92, chalk, font=CAPTION_FONT, bold=False, a=1 - clamp(change / .4) * .9)
    if change > 0:
        soft(ctx, -230, 98, 80, 62, (1, 1, 1), .28 * clamp(change / .4))
    if change > .5:
        q = ease_out_back(clamp((change - .5) / .4))
        glow(ctx, -230, 98, 170, hexc("#FFD21E"), .7 * clamp(q))
        text(ctx, "1", -230, 98, 92 + 60 * max(.01, q) * .9, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(.1, .08, 0), stroke_w=6)
    ctx.restore()


def village(ctx, t):
    """Punjab morning: mustard rows, brick house, a shisham tree and a tube-well."""
    def base(c):
        vgrad(c, ((0, "#3A78B8"), (.22, "#8AC0E0"), (.42, "#FFE0A0"), (1, "#FFF0C8")))
        glow(c, 820, 560, 620, hexc("#FFE08A"), .95)
        circle(c, 820, 560, 70, hexc("#FFFBE0"))
        for k, (x, y, s) in enumerate(((220, 300, 1.0), (760, 240, .9))):
            fg.cloud(c, x, y, s, (1, 1, 1), hexc("#E0B890"), k)
        for k in range(int((fg.SPAN[1] - fg.SPAN[0]) / 49)):
            soft(c, 40 * k * (1 if fg.SPAN[0] > -300 else 1.23) + fg.SPAN[0] + 160, 852 - 20 * rnd(k, 2), 50, 46, hexc("#5E7E3A" if k % 2 else "#7A9A4A"), .9)
        form(c, [(fg.SPAN[0], 860), (fg.SPAN[1], 860), (fg.SPAN[1], H + 100), (fg.SPAN[0], H + 100)], hexc("#F0C82A"), hexc("#4A6A1A"), (0, 860), (0, H), k=0, w=0)
        for j in range(20):
            u = j / 19
            y = 872 + (H - 860) * u ** 1.7
            for k in range(int((fg.SPAN[1] - fg.SPAN[0]) / 32.1)):
                x = fg.SPAN[0] + 120 + (27 if fg.SPAN[0] > -300 else 31) * k + 14 * (j % 2)
                soft(c, x, y + 8 * rnd(k, j), 9 + 26 * u, 7 + 18 * u, hexc(("#FFE23A", "#E8B81A", "#5A8A22")[(k + j) % 3]), .9)
        form(c, [(90, 900), (90, 660), (420, 660), (420, 900)], hexc("#D88A5A"), hexc("#8A4428"), (90, 660), (420, 900), k=0, w=3)
        for j in range(12):
            for k in range(8):
                line(c, [(96 + 42 * k + 20 * (j % 2), 676 + 19 * j), (130 + 42 * k + 20 * (j % 2), 676 + 19 * j)], hexc("#7A3A22"), 2, .5)
        form(c, [(66, 660), (80, 632), (430, 632), (444, 660)], hexc("#F0E2C0"), hexc("#A88A5A"), (0, 632), (0, 660), k=0, w=2)
        form(c, [(220, 900), (220, 750), (290, 750), (290, 900)], hexc("#3E6E8A"), hexc("#16303E"), (220, 0), (290, 0), k=0, w=4)
        for x in (124, 330):
            form(c, [(x, 800), (x, 736), (x + 62, 736), (x + 62, 800)], hexc("#2A3A44"), hexc("#0E161C"), (x, 736), (x, 800), k=0, w=5, edge=hexc("#F0E2C0"))
        tube(c, [(566, 920), (560, 780), (584, 640)], [26, 20, 14], (hexc("#A87A4A"), hexc("#6A4626"), hexc("#2A180A")), 8)
        for k in range(26):
            soft(c, 580 + 190 * (rnd(k, 4) - .5) * 1.5, 560 + 190 * (rnd(k, 5) - .5), 76, 60, hexc(("#3E6A2A", "#5E8E3A", "#8AB04A")[k % 3]), .85)
    fg.stamp(ctx, fg.cached("punjab", base))
    for k in range(12):
        q = (t * .1 + rnd(k, 3)) % 1
        circle(ctx, rnd(k, 1) * W + 30 * math.sin(t + k), lerp(1500, 700, q), 3 + 2 * rnd(k, 2), hexc("#FFF2A0"), .8 * math.sin(math.pi * q))


def child(ctx, x, y, s, t, flip=False, look=(0, -1)):
    """A small boy with a patka: shorter body, bigger head."""
    p = {**_S, "beard": None, "tache": None, "hat": "none", "cloth": (hexc("#FFFFFF"), hexc("#E0D8C8"), hexc("#8A7E6A")), "age": 0.0}
    fg.WHO["bachcha"] = p
    person(ctx, x, y, s, t, "bachcha", "cheer", "awe", flip=flip, look=look)
    ctx.save()
    ctx.translate(x, y - 800 * s)
    ctx.scale((-1 if flip else 1) * s * 1.42, s * 1.42)
    fg.face(ctx, t, "bachcha", "awe", look=look)
    form(ctx, [(-47, -20), (-52, -46), (-34, -72), (0, -82), (34, -72), (52, -46), (47, -20), (24, -38), (0, -44), (-24, -38)], hexc("#FFB04A"), hexc("#B0560E"), (-40, -80), (46, -24), k=.17, w=1.6)
    circle(ctx, 0, -88, 17, hexc("#B0560E"))
    circle(ctx, -2, -90, 14, hexc("#FFA03A"))
    ctx.restore()


def motorcycle(ctx, x, y, s, t):
    """Heavy two-stroke of the sixties: maroon tank, chrome, wire wheels."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    soft(ctx, 0, 108, 420, 34, (0, 0, 0), .55)
    ch = (hexc("#FFFFFF"), hexc("#B8C2CC"), hexc("#3E4852"))
    for wx in (-250, 250):
        circle(ctx, wx, 0, 112, hexc("#14141A"))
        circle(ctx, wx, 0, 88, hexc("#C8D0D8"))
        circle(ctx, wx, 0, 80, hexc("#5A4A3E"))
        for k in range(18):
            a = k * math.tau / 18
            line(ctx, [(wx, 0), (wx + 80 * math.cos(a), 80 * math.sin(a))], hexc("#E8ECF0"), 2.4)
        circle(ctx, wx, 0, 24, hexc("#9AA4AE"))
        ctx.new_sub_path()
        ctx.arc(wx, 0, 126, -math.pi * .95, -math.pi * .12)
        stroke(ctx, hexc("#5A0E16"), 24)
        ctx.new_sub_path()
        ctx.arc(wx, -3, 126, -math.pi * .9, -math.pi * .3)
        stroke(ctx, hexc("#C83A48"), 10)
    tube(ctx, [(250, 0), (190, -200)], [13, 13], ch, 8)
    tube(ctx, [(-250, 0), (-40, 30), (90, 20), (170, -150)], [12, 14, 14, 12], (hexc("#6A6A74"), hexc("#2A2A32"), hexc("#08080C")), 8)
    form(ctx, [(-60, -70), (90, -70), (100, 40), (60, 62), (-40, 62), (-76, 20)], hexc("#D8E0E6"), hexc("#4A545E"), (-60, -70), (90, 60), k=.08, w=3,
         inside=lambda: [line(ctx, [(-70, -56 + 17 * k), (100, -56 + 17 * k)], hexc("#3A444E"), 5) for k in range(5)])
    tube(ctx, [(60, 40), (-60, 84), (-330, 72)], [13, 17, 21], ch, 9)
    form(ctx, [(-30, -100), (10, -176), (120, -190), (186, -150), (170, -96), (60, -78)], hexc("#F06070"), hexc("#5A0A14"), (40, -190), (80, -80), k=.16, w=3,
         blobs=[(80, -166, 70, 14, (1, 1, 1), .8)], inside=lambda: form(ctx, [(20, -110), (40, -146), (130, -150), (140, -112)], (1, 1, 1), hexc("#A8B4C0"), (0, -150), (0, -110), k=.12, w=2))
    text(ctx, "JAWA", 84, -129, 30, hexc("#7A0E1A"), font=CAPTION_FONT, bold=False)
    form(ctx, [(-250, -120), (-210, -150), (-60, -134), (-20, -106), (-60, -84), (-230, -88)], hexc("#4A4048"), hexc("#0C080A"), (0, -150), (0, -84), k=.16, w=3)
    tube(ctx, [(190, -200), (170, -250), (110, -256)], [9, 9, 10], ch, 7)
    circle(ctx, 226, -186, 40, hexc("#7A848E"))
    circle(ctx, 236, -186, 33, hexc("#FFF4C8"))
    glow(ctx, 240, -186, 90, hexc("#FFF0B0"), .6)
    ctx.restore()


def radio_set(ctx, t, x, y, s, live=True, red=False):
    """Grey military radio with a glowing dial and a handset lying beside it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    soft(ctx, 0, 180, 420, 50, (0, 0, 0), .6)
    form(ctx, [(-330, -190), (330, -190), (344, 170), (-344, 170)], hexc("#8A9A7A"), hexc("#2E3A28"), (-330, -190), (330, 170), k=.02, w=5)
    form(ctx, [(-290, -150), (40, -150), (40, 0), (-290, 0)], hexc("#FFE0A0"), hexc("#C87A1E"), (0, -150), (0, 0), k=.03, w=8, edge=hexc("#1E261A"))
    cx, cy = -125, 40
    for k in range(13):
        a = math.pi * (1.14 + .72 * k / 12)
        line(ctx, [(cx + 150 * math.cos(a), cy + 160 * math.sin(a)), (cx + 170 * math.cos(a), cy + 180 * math.sin(a))], hexc("#3A2410"), 4)
    amp = .30 if live else .05
    a = math.pi * 1.5 + amp * math.sin(t * 17) * (.6 + .4 * math.sin(t * 5.3))
    ctx.save()
    ctx.rectangle(-290, -150, 330, 150)
    ctx.clip()
    line(ctx, [(cx, cy), (cx + 172 * math.cos(a), cy + 182 * math.sin(a))], hexc("#B01E14"), 7)
    ctx.restore()
    for k in range(8):
        line(ctx, [(90, -146 + 20 * k), (290, -146 + 20 * k)], hexc("#141A10"), 9)
    for k, kx in enumerate((-240, -110, 20, 150)):
        circle(ctx, kx, 88, 44, hexc("#11150E"))
        circle(ctx, kx - 3, 85, 36, hexc("#4E5A44"))
        a = -2.2 + k * .9
        line(ctx, [(kx, 86), (kx + 30 * math.cos(a), 86 + 30 * math.sin(a))], (1, 1, 1), 6)
    on = (math.sin(t * 9) > 0) or not red
    col = hexc("#FF3A2A" if red else "#6AFF8A")
    circle(ctx, 268, 88, 22, hexc("#1A1E16"))
    circle(ctx, 268, 88, 17, col if on else mix(col, (0, 0, 0), .7))
    if on:
        glow(ctx, 268, 88, 120, col, .9)
    ctx.restore()


def handset(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    k = (hexc("#7A7E88"), hexc("#2A2C34"), hexc("#08080C"))
    tube(ctx, [(0, -62), (20, -30), (22, 20), (0, 62)], [12, 10, 10, 12], k, 8, 1.6)
    for d in (-1, 1):
        form(ctx, [(-26, d * 62 - 18), (6, d * 62 - 20), (10, d * 62 + 18), (-26, d * 62 + 16)], k[0], k[2], (-26, d * 62 - 18), (10, d * 62 + 18), k=.16, w=1.6)
    ctx.restore()


def table(ctx, y, lit="#A87848", dark="#1E1008"):
    form(ctx, [(fg.SPAN[0], y), (fg.SPAN[1], y), (fg.SPAN[1] + 60, H + 100), (fg.SPAN[0] - 60, H + 100)], hexc(lit), hexc(dark), (0, y), (0, H), k=0, w=4)
    for k in range(7):
        line(ctx, [(540 + (k - 3) * 170, y), (540 + (k - 3) * 330, H + 40)], hexc(dark), 4, .45)


def binoculars(ctx):
    """Rig units, over the eyes, with both gloved hands."""
    p = fg.WHO["snow2"]
    fg.sleeve(ctx, p, (-92, -676), (-176, -640), (-58, -776), "fist", -1, 1.1)
    fg.sleeve(ctx, p, (92, -676), (176, -640), (58, -776), "fist", 1, 1.1)
    for d in (-1, 1):
        tube(ctx, [(d * 21, -800), (d * 23, -792)], [30, 34], (hexc("#5A6A5A"), hexc("#28342A"), hexc("#080C08")), 8, 2)
        circle(ctx, d * 23, -790, 25, hexc("#0A0E12"))
        circle(ctx, d * 23, -790, 21, hexc("#3E6E9A"))
        soft(ctx, d * 23 - 7, -798, 12, 8, (1, 1, 1), .9)


def wreck_panel(ctx, x, y, s, t):
    """A torn strip of the fuselage with exactly 37 holes."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-.12)
    ctx.scale(s, s)
    soft(ctx, 10, 60, 430, 220, hexc("#26364E"), .55)
    pts = [(-400, -150), (-300, -196), (-170, -176), (-60, -206), (90, -184), (230, -210), (380, -160), (404, -60), (366, 20), (400, 110), (300, 170), (150, 150), (20, 188), (-130, 158), (-280, 184), (-396, 120),
           (-366, 10)]

    def inner():
        for k in range(6):
            soft(ctx, -330 + 130 * k, -140 + 60 * rnd(k, 3), 110, 46, hexc("#5E6E56"), .7)
        for k in range(5):
            line(ctx, [(-300 + 150 * k, -210), (-306 + 150 * k, 200)], hexc("#4A5868"), 4, .6)
            for j in range(12):
                circle(ctx, -292 + 150 * k, -190 + 34 * j, 3.4, hexc("#3A4656"))
        for k, col in enumerate(("#FF8F1F", "#FFFFFF", "#128A2E")):
            circle(ctx, 150, -10, 118 - 38 * k, hexc(col))
        soft(ctx, -330, 120, 190, 110, (0, 0, 0), .6)
        soft(ctx, 360, -140, 150, 110, (0, 0, 0), .55)
    form(ctx, pts, hexc("#F2F6FA"), hexc("#7A8898"), (-380, -190), (380, 180), k=.05, w=5, inside=inner)
    n = 0
    for k in range(200):
        hx, hy = -340 + 680 * rnd(k, 21), -140 + 280 * rnd(k, 22)
        if any(math.hypot(hx - a, hy - b) < 48 for a, b in _HOLES[:n]):
            continue
        if n == len(_HOLES):
            _HOLES.append((hx, hy))
        n += 1
        if n == 37:
            break
    for k, (hx, hy) in enumerate(_HOLES[:37]):
        q = clamp((t - .25 - k * .05) / .12)
        if q <= 0:
            continue
        r = 9 + 5 * rnd(k, 7)
        for j in range(7):
            a = j * math.tau / 7 + k
            line(ctx, [(hx + r * math.cos(a), hy + r * math.sin(a)), (hx + 1.9 * r * math.cos(a), hy + 1.9 * r * math.sin(a))], hexc("#2A323C"), 4)
        circle(ctx, hx, hy, r * 1.25, hexc("#C8D2DC"))
        circle(ctx, hx, hy, r, hexc("#0A0E14"))
        glow(ctx, hx, hy, 42, hexc("#FFE0A0"), .55 * (1 - clamp((t - .4 - k * .05) / .5) * .6))
    ctx.restore()


_HOLES = []


def medal(ctx, x, y, s, t):
    """Param Vir Chakra: bronze disc, four vajras round the emblem, plain purple ribbon."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-78, -420), (78, -420), (78, -170), (0, -140), (-78, -170)], hexc("#9A5AC0"), hexc("#3E1660"), (-78, -420), (78, -150), k=.02, w=2.4)
    line(ctx, [(-40, -420), (-40, -158)], (1, 1, 1), 9, .16)
    tube(ctx, [(-86, -166), (86, -166)], [12, 12], (hexc("#F0C080"), hexc("#A86A30"), hexc("#4A2A0E")), 7)
    tube(ctx, [(0, -160), (0, -122)], [13, 13], (hexc("#F0C080"), hexc("#A86A30"), hexc("#4A2A0E")), 7)
    soft(ctx, 10, 20, 170, 170, (0, 0, 0), .5)
    for k in range(13):
        u = k / 12
        circle(ctx, -8 * u, -10 * u, 134 - 14 * u, mix(hexc("#5A3010"), hexc("#D89A58"), u))
    ctx.new_sub_path()
    ctx.arc(0, 0, 126, 0, math.tau)
    stroke(ctx, hexc("#FFD9A0"), 4, .8)
    for k in range(4):
        ctx.save()
        ctx.rotate(k * math.pi / 2)
        form(ctx, [(-5, -34), (-17, -58), (-9, -78), (-21, -100), (0, -116), (21, -100), (9, -78), (17, -58), (5, -34)], hexc("#FFE2B0"), hexc("#8A5420"), (-20, -110), (20, -40), k=.14, w=2)
        ctx.restore()
    circle(ctx, 0, 0, 38, hexc("#6A3C14"))
    circle(ctx, -2, -2, 34, hexc("#E0A868"))
    for d in (-1, 0, 1):                                       # the lion capital in small
        circle(ctx, d * 12, -8, 8, hexc("#8A5420"))
        circle(ctx, d * 12 - 1, -9, 6.4, hexc("#FFE2B0"))
    form(ctx, [(-20, 0), (20, 0), (15, 18), (-15, 18)], hexc("#FFE2B0"), hexc("#8A5420"), (0, 0), (0, 18), k=.06, w=1.6)
    q = (t * .5) % 1
    ctx.save()
    ctx.arc(0, 0, 130, 0, math.tau)
    ctx.clip()
    soft(ctx, lerp(-260, 260, q), 0, 46, 220, (1, 1, 1), .6, .5)
    ctx.restore()
    ctx.restore()


def hall(ctx, t):
    """Ceremonial hall: sandstone columns, red carpet, tricolour drapes."""
    def base(c):
        vgrad(c, ((0, "#3A1E12"), (.35, "#C8925A"), (.62, "#E8C08A"), (1, "#3A1A10")))
        e0 = int((fg.SPAN[0] + 200) / 230)
        for k in range(e0, 5 - e0):
            x = 60 + 240 * k
            form(c, [(x - 44, 1120), (x - 38, 220), (x + 38, 220), (x + 44, 1120)], hexc("#FFE6BE"), hexc("#9A6A3E"), (x - 44, 0), (x + 44, 0), k=.01, w=2,
                 inside=lambda x=x: [line(c, [(x - 28 + 14 * j, 220), (x - 30 + 15 * j, 1120)], hexc("#A87848"), 4, .5) for j in range(5)])
            form(c, [(x - 66, 224), (x - 58, 176), (x + 58, 176), (x + 66, 224)], hexc("#FFF0D0"), hexc("#B88A58"), (0, 176), (0, 224), k=.04, w=2)
        for k in range(e0, 4 - e0):
            x = 180 + 240 * k
            form(c, [(x - 66, 960), (x - 66, 420), (x, 320), (x + 66, 420), (x + 66, 960)], hexc("#FFF4D8"), hexc("#E0A860"), (x, 330), (x, 960), k=.08, w=3)
        form(c, [(fg.SPAN[0], 1110), (fg.SPAN[1], 1110), (fg.SPAN[1], H + 100), (fg.SPAN[0], H + 100)], hexc("#C8A070"), hexc("#3A2010"), (0, 1110), (0, H), k=0, w=3)
        form(c, [(330, 1110), (750, 1110), (1160, H + 100), (-80, H + 100)], hexc("#D8303A"), hexc("#5A0A12"), (0, 1110), (0, H), k=0, w=5, edge=fg.GOLD)
    fg.stamp(ctx, fg.cached("hall", base))
    glow(ctx, 540, 330, 620, hexc("#FFE8B0"), .6)


def dossier(ctx, x, y, s, ang, kind):
    """A record file with a flag and silhouettes of two Sabres: struck out for India, returning for Pakistan."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    soft(ctx, 14, 20, 250, 300, (0, 0, 0), .55)
    c = ("#E8B070", "#9A6228") if kind == "india" else ("#A8C098", "#4E6E48")
    form(ctx, [(-220, -280), (220, -280), (224, 290), (-216, 292)], hexc(c[0]), hexc(c[1]), (-220, -280), (220, 290), k=.004, w=3)
    form(ctx, [(-190, -250), (190, -250), (192, 260), (-188, 262)], hexc("#FFFBEE"), hexc("#E4D6B0"), (-190, -250), (190, 260), k=.004, w=2)
    if kind == "india":
        for k, col in enumerate(("#FF8F1F", "#FFFFFF", "#128A2E")):
            ctx.rectangle(-165, -226 + 24 * k, 108, 24)
            rgba(ctx, hexc(col))
            ctx.fill()
        circle(ctx, -111, -190, 9, hexc("#12308A"))
    else:
        ctx.rectangle(-165, -226, 108, 72)
        rgba(ctx, hexc("#0E6A3A"))
        ctx.fill()
        ctx.rectangle(-165, -226, 27, 72)
        rgba(ctx, (1, 1, 1))
        ctx.fill()
        circle(ctx, -96, -190, 20, (1, 1, 1))
        circle(ctx, -90, -195, 17, hexc("#0E6A3A"))
        fg.star(ctx, -83, -200, 8, (1, 1, 1))
    ctx.rectangle(-165, -226, 108, 72)
    stroke(ctx, hexc("#3A342C"), 2)
    for k in range(4):
        line(ctx, [(-30, -218 + 18 * k), (160 - 40 * (k % 2), -218 + 18 * k)], hexc("#4A443A"), 6, .65)
    for j in range(2):
        aw.sabre(ctx, 0, -50 + 130 * j, .40, 1, 0, burn=False)
        if kind == "india":
            for d in (-1, 1):
                line(ctx, [(-100, -50 + 130 * j - d * 46), (100, -50 + 130 * j + d * 46)], hexc("#D8201A"), 13, .9)
        else:
            line(ctx, [(130, -40 + 130 * j), (150, -16 + 130 * j), (182, -70 + 130 * j)], hexc("#128A2E"), 13)
    for k in range(3):
        line(ctx, [(-160, 180 + 24 * k), (150 - 60 * (k == 2), 180 + 24 * k)], hexc("#4A443A"), 6, .65)
    ctx.restore()


def wedding_photo(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(.03 + .006 * math.sin(t * 2))
    ctx.scale(s, s)
    soft(ctx, 18, 28, 330, 380, (0, 0, 0), .55)
    form(ctx, [(-300, -350), (300, -350), (300, 350), (-300, 350)], hexc("#FFD98A"), hexc("#8A5A18"), (-300, -350), (300, 350), k=0, w=4)
    form(ctx, [(-268, -318), (268, -318), (268, 318), (-268, 318)], hexc("#5A3410"), hexc("#3A1E08"), (0, -318), (0, 318), k=0, w=2)
    ctx.save()
    ctx.rectangle(-256, -306, 512, 612)
    ctx.clip()
    vg = cairo.LinearGradient(0, -306, 0, 306)
    vg.add_color_stop_rgb(0, *hexc("#FFE6B0"))
    vg.add_color_stop_rgb(1, *hexc("#E07A4A"))
    ctx.set_source(vg)
    ctx.paint()
    for k in range(22):
        a = k * .7
        glow(ctx, -240 + 500 * rnd(k, 1), -290 + 300 * rnd(k, 2), 40, hexc(("#FFE08A", "#FF9AB0", "#FFFFFF")[k % 3]), .5 + .2 * math.sin(a + t * 3))
    for k in range(9):                                         # marigold string
        for j in range(5):
            circle(ctx, -240 + 60 * k, -300 + 22 * j + 10 * (k % 2), 12, hexc(("#FF9A1A", "#FFC83A")[(j + k) % 2]))

    def garland():
        for d in (-1, 1):
            for j in range(13):
                u = j / 12
                circle(ctx, d * lerp(40, 4, u ** 2), lerp(-706, -500, u), 13, hexc(("#FF8A1A", "#FFD03A", "#E83A4A")[j % 3]))
                circle(ctx, d * lerp(40, 4, u ** 2) - 3, lerp(-706, -500, u) - 3, 6, hexc("#FFE8A0"), .8)
    person(ctx, -108, 1250, 1.62, t, "sekhon_wed", "none", "smile", full=False, look=(.4, 0), front=garland)

    def veil():
        ctx.save()
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        fg.smooth(ctx, [(-120, -440), (-112, -640), (-70, -780), (-56, -860), (0, -892), (56, -860), (70, -780), (112, -640), (120, -440)], k=.14)
        fg.smooth(ctx, [(-40, -700), (-50, -780), (-42, -834), (0, -858), (42, -834), (50, -780), (40, -700), (26, -560), (0, -470), (-26, -560)], k=.14)
        g = cairo.LinearGradient(-100, -880, 110, -440)
        g.add_color_stop_rgb(0, *hexc("#F04A5E"))
        g.add_color_stop_rgb(1, *hexc("#8A0E22"))
        ctx.set_source(g)
        ctx.fill_preserve()
        stroke(ctx, fg.GOLD, 5)
        ctx.restore()
        circle(ctx, 0, -850, 8, fg.GOLD_L)
        garland()
    person(ctx, 124, 1290, 1.60, t, "dulhan", "none", "smile", full=False, look=(-.4, .1), front=veil)
    ctx.restore()
    line(ctx, [(-240, -280), (-120, 280)], (1, 1, 1), 60, .10)
    ctx.restore()


WIDE = [False]                                                 # set by core/widescreen.py


def sabre_swarm(ctx, t, n=6, x=540, y=430, s=.34):
    if WIDE[0]:
        for k in range(n):
            aw.sabre_front(ctx, x + (k - 2.5) * 300, y + 130 + 90 * (k % 2) + 8 * math.cos(t * 2.6 + k), s * 1.12, t, .04 * math.sin(t * 2 + k))
        return
    for k in range(n):
        c, r_ = k % 3, k // 3
        aw.sabre_front(ctx, x + (c - 1) * 300 + 90 * (r_ - .5) + 8 * math.sin(t * 3 + k), y + r_ * 150 + abs(c - 1) * -60 + 8 * math.cos(t * 2.6 + k), s * (1 + .25 * r_), t, .04 * math.sin(t * 2 + k))


# ============================================================ shots: f(ctx, u, t) with u 0..1 inside the shot

def s_hook(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 540, 1000)
    aw.airfield(ctx, t + 3, "dawn", .28)
    sabre_swarm(ctx, t, 6, 540, 330, .36)
    for k in range(3):
        q = (t * .8 + k / 3) % 1
        aw.bomb(ctx, 230 + 300 * k, lerp(520, 960, q), .5, 1.2)
    for k, (bx, at) in enumerate(((250, -.12), (850, .55), (330, 1.3))):
        aw.blast(ctx, bx, 1010 + 20 * k, clamp((t - at) / 1.6) if t > at else 0, 1.0)
    aw.gnat_front(ctx, 540 + 5 * math.sin(t * 30), *((lerp(1050, 1150, u), lerp(1.0, 1.4, u * u)) if WIDE[0] else (lerp(1180, 1330, u), lerp(1.15, 1.75, u * u))), t)
    ctx.restore()


def s_daud(ctx, u, t):
    ctx.save()
    camera(ctx, 1.12, 540, 1100)
    aw.airfield(ctx, t, "dawn", .35)
    ctx.restore()
    for k in range(9):
        y = 1260 + 60 * k
        x = (rnd(k, 3) * 1500 - t * (1700 + 200 * k)) % 1700 - 300
        line(ctx, [(x, y), (x + 260, y)], (1, 1, 1), 5 + k, .35)
    aw.blast(ctx, lerp(260, -200, u), 1180, clamp(.1 + u * .8), 1.2)
    x = lerp(330, 660, ease_in_out(u))
    aw.gnat(ctx, x, 1130 + 4 * math.sin(t * 40), 1.35, t, gear=True)
    for k in range(8):
        q = (t * 2 + k / 8) % 1
        soft(ctx, x - 300 - 420 * q, 1250 - 60 * q, 60 + 90 * q, 40 + 50 * q, hexc("#E8ECF0"), .6 * (1 - q))


def s_ladka(ctx, u, t):
    pilot(ctx, t, mood="firm", bank=.10 * math.sin(t * 1.2), z=lerp(1.0, 1.10, u), look=(.3 * math.sin(t), -.2))


def s_alone(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.12, 1.0, u), 540, 800)
    aw.air(ctx, t, "storm", 500)
    sabre_swarm(ctx, t, 6, 540, 360, .46)
    aw.gnat(ctx, lerp(430, 560, u), 1120, .82, t, -.10)
    ctx.restore()


def s_radio(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.14, ease_in_out(u)), 470, 820)
    wood_room(ctx, t)
    table(ctx, 1030)
    radio_set(ctx, t, 520, 860, 1.25, True)
    handset(ctx, 800, 1190, 1.7, 1.35)
    ctx.restore()
    ctx.rectangle(fg.SPAN[0], -100, fg.SPAN[1] - fg.SPAN[0], H + 200)
    rgba(ctx, hexc("#0A0806"), .28)
    ctx.fill()
    glow(ctx, 400, 780, 420, hexc("#FFB84A"), .5)


def s_naam(ctx, u, t):
    ctx.save()
    camera(ctx, 1.4, 540, 800)
    aw.airfield(ctx, t, "day", .12)
    ctx.restore()
    rim(ctx, 300, 500, 640)
    face_shot(ctx, t, "sekhon", "smile", lerp(3.0, 3.3, ease_in_out(u)), 700, look=(.15, -.05), lit="#FFE0A8", lit_a=.22, pose="stand")


def s_village(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.14, ease_in_out(u)), 330, 800)
    village(ctx, t)
    for k in range(7):                                         # birds crossing the morning sky
        x, y, w = -120 + 420 * t + 74 * k, 470 + 34 * abs(k - 3) - 20 * t, 20 + 12 * math.sin(t * 11 + k)
        line(ctx, [(x - 22, y - w * .6), (x, y), (x + 22, y - w * .6)], hexc("#2A2420"), 5)
    person(ctx, 800, 1560, .86, t, "pita", "stand", "smile", walk=True, flip=True)
    ctx.restore()


def s_pita(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.08, u), 540, 900)
    village(ctx, t)
    aw.gnat(ctx, lerp(-250, 1250, u), (530 if WIDE[0] else 400) - 60 * u, .62, t, -.06)
    contact(ctx, 690, 1560, 120)
    contact(ctx, 380, 1560, 80)
    person(ctx, 690, 1560, .98, t, "pita", "point", "smile", look=(-.3, -.9), flip=True)
    child(ctx, 370, 1560, .60, t)
    ctx.restore()


def s_bachpan(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(2.3, 2.6, ease_in_out(u)), 370, 1090, 540, 800)
    village(ctx, t)
    child(ctx, 370, 1560, .60, t, look=(lerp(-.8, .8, u), -1))
    ctx.restore()


def s_kad(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.07, u), 540, 900)
    aw.airfield(ctx, t, "day", .12)
    soft(ctx, 560, 1500, 620, 50, (0, 0, 0), .5)
    aw.gnat(ctx, 640, 1270, 2.15, t, gear=True, burn=False, pilot=False)
    contact(ctx, 235, 1600, 130)
    person(ctx, 235, 1600, 1.18, t, "sekhon", "stand", "smile", look=(.7, .1), lit="#FFE0A8", lit_a=.15)
    ctx.restore()


def s_tang(ctx, u, t):
    pilot(ctx, t, mood="smile", bg=lambda: aw.airfield(ctx, t, "day", .1), s=lerp(3.5, 3.6, u), look=(.5 * math.sin(t * 2), .2), shake=.12)


def s_crew(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.06, u), 540, 900)
    wood_room(ctx, t)
    contact(ctx, 200, 1640, 130)
    contact(ctx, 895, 1640, 130)
    person(ctx, 200, 1640, 1.12, t, "ghumman", "stand", "smile", look=(.7, 0))
    person(ctx, 895, 1640, 1.12, t, "jawan", "stand", "smile", look=(-.7, 0))
    contact(ctx, 550, 1760, 150)
    person(ctx, 550, 1760, 1.26, t, "sekhon", "cheer", "smile", talk=True, look=(.5 * math.sin(t * 1.6), 0))
    ctx.restore()


def s_crew2(ctx, u, t):
    ctx.save()
    camera(ctx, 1.4, 540, 700)
    wood_room(ctx, t)
    ctx.restore()
    rim(ctx, 760, 700, 620, "#FFB060", .4)
    face_shot(ctx, t, "sekhon", "smile", lerp(3.3, 3.6, ease_in_out(u)), 720, look=(.2, 0), lit="#FFC070", lit_a=.2, pose="stand")


def s_jawa(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 540, 1100)
    village(ctx, t)
    form(ctx, [(fg.SPAN[0], 1330), (fg.SPAN[1], 1300), (fg.SPAN[1], H + 100), (fg.SPAN[0], H + 100)], hexc("#C8A070"), hexc("#5A3E22"), (0, 1300), (0, H), k=.02, w=0)
    contact(ctx, 300, 1500, 130)
    person(ctx, 300, 1500, 1.06, t, "sekhon_blue", "stand", "smile", look=(.5, .2))
    motorcycle(ctx, 575, 1460, 1.16, t)
    ctx.restore()


def s_shaadi(ctx, u, t):
    ctx.save()
    camera(ctx, 1.25, 540, 700)
    wood_room(ctx, t)
    ctx.restore()
    ctx.rectangle(fg.SPAN[0], -100, fg.SPAN[1] - fg.SPAN[0], H + 200)
    rgba(ctx, hexc("#1A0E06"), .35)
    ctx.fill()
    glow(ctx, 540, 720, 640, hexc("#FFD890"), .7)
    wedding_photo(ctx, 540, 740, lerp(1.30, 1.42, ease_in_out(u)), t)


def s_board(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.05, u), 540, 900)
    wood_room(ctx, t)
    board(ctx, 540, 430, 1.15)
    contact(ctx, 290, 1650, 140)
    contact(ctx, 800, 1650, 140)
    person(ctx, 290, 1650, 1.16, t, "sekhon", "point", "smile", talk=True, look=(.8, 0))
    person(ctx, 800, 1650, 1.16, t, "ghumman", "stand", "smile", look=(-.8, 0))
    ctx.restore()


def s_board2(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.35, 1.55, ease_in_out(u)), 540, 480, 540, 720)
    wood_room(ctx, t)
    board(ctx, 540, 430, 1.15)
    ctx.restore()


def s_jung(ctx, u, t):
    ctx.save()
    camera(ctx, 1.0 + .06 * u, 540, 800)
    hm.glacier(ctx, t, "day")
    for k, (x, y, s) in enumerate(((250, 520, .62), (820, 640, .74), (430, 900, 1.15))):
        aw.gnat(ctx, x - 160 + 360 * u + 40 * k * u, y - 60 * u + 8 * math.sin(t * 2 + k), s, t + k, -.08)
    ctx.restore()


def s_srinagar(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.10, u), 540, 900)
    aw.airfield(ctx, t, "day", .2)
    aw.gnat_front(ctx, 540, lerp(560, 1180, ease_in_out(u)), lerp(.5, 1.35, ease_in_out(u)), t)
    ctx.restore()


def s_dar(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.08, u), 420, 900)
    aw.airfield(ctx, t, "dawn", .3)
    soft(ctx, 700, 1450, 520, 44, (0, 0, 0), .45)
    aw.gnat(ctx, 760, 1270, 1.75, t, gear=True, burn=False, pilot=False, flip=True)
    contact(ctx, 300, 1640, 140)
    person(ctx, 300, 1640, 1.16, t, "sekhon", "behind", "calm", look=(.3, -.9))
    ctx.restore()


def s_dar2(ctx, u, t):
    ctx.save()
    camera(ctx, 1.4, 540, 800)
    aw.airfield(ctx, t, "dawn", .3)
    ctx.restore()
    rim(ctx, 320, 520, 600, "#FFC890", .45)
    face_shot(ctx, t, "sekhon", "sad" if u < .55 else "firm", lerp(3.2, 3.7, ease_in_out(u)), 720, look=(.1, lerp(-1, 0, ease_in_out(u))), lit="#FFC890", lit_a=.25, pose="stand")


def s_kohra(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.10, u), 540, 900)
    aw.airfield(ctx, t, "storm", .9)
    for d, s in ((-1, 1.0), (1, 1.0)):
        aw.gnat_front(ctx, 540 + d * 250, 1270, s, t, lamp=False)
    ctx.restore()
    aw.fog(ctx, t * 1.4, 820, 1650, .55, 10)


def s_lookout(ctx, u, t):
    ctx.save()
    camera(ctx, 1.1, 540, 800)
    hm.glacier(ctx, t, "storm")
    ctx.restore()
    aw.fog(ctx, t, 500, 1100, .6)
    s = lerp(2.1, 2.3, u)
    person(ctx, 540, 760 + 800 * s, s, t, "snow2", "none", "firm", full=True, front=lambda: binoculars(ctx))
    for k in range(8):                                         # sandbags
        x, y = -40 + 165 * k, 1640 + 14 * (k % 2)
        form(ctx, [(x - 96, y), (x - 80, y - 60), (x + 80, y - 60), (x + 96, y), (x + 80, y + 56), (x - 80, y + 56)], hexc("#C8B888"), hexc("#5E5232"), (x, y - 60), (x, y + 60), k=.16, w=3)
        form(ctx, [(x - 16, y + 108), (x, y + 48), (x + 160, y + 48), (x + 176, y + 108), (x + 160, y + 164), (x, y + 164)], hexc("#B8A878"), hexc("#4E4228"), (x, y + 48), (x, y + 164), k=.16, w=3)
    hm.snowfall(ctx, t, 60)


def s_sabres(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.16, u), 540, 760)
    aw.air(ctx, t, "storm", 300)
    for k in range(6):
        c, r_ = k % 3, k // 3
        z = lerp(.28, .72, ease_in_out(u)) * (1 + .3 * r_)
        aw.sabre_front(ctx, 540 + (c - 1) * lerp(230, 400, u) + 120 * (r_ - .5), lerp(560, 640, u) + r_ * lerp(150, 330, u) - abs(c - 1) * 60 + 8 * math.sin(t * 3 + k), z, t, .05 * math.sin(t * 2 + k))
    ctx.restore()
    aw.fog(ctx, t * 2, 420, 1300, lerp(.95, .25, ease_in_out(clamp(u * 1.4))), 12)


def s_pakpilot(ctx, u, t):
    pilot(ctx, t, "pak_f", "firm", bank=-.12 + .1 * u, mask=True, dark=True, s=3.0, look=(.3, .4))


def s_chauki(ctx, u, t):
    ctx.save()
    camera(ctx, 1.2, 540, 800)
    hm.glacier(ctx, t, "storm")
    ctx.restore()
    for k in range(3):
        aw.sabre(ctx, lerp(-200, 900, u) + 190 * k, 330 + 90 * k, .42, t, .02)
    s = 2.9
    p = fg.WHO["snow"]
    rim(ctx, 320, 560, 520, "#FFFFFF", .3)
    person(ctx, 540, 800 + 800 * s, s, t, "snow", "none", "fear", full=True, talk=True, look=(-.7, -.5), shiver=.3)
    handset(ctx, 540 + 66 * s, 800 + 30 * s, s * .80, -.10)
    ctx.save()
    ctx.translate(540, 800 + 800 * s)
    ctx.scale(s, s)
    fg.sleeve(ctx, p, (96, -676), (176, -590), (90, -750), "fist", 1, 1.1)
    ctx.restore()
    hm.snowfall(ctx, t, 70)


def s_sandesh(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.16, ease_in_out(u)), 560, 860)
    wood_room(ctx, t)
    table(ctx, 1030)
    radio_set(ctx, t, 520, 850, 1.2, True, True)
    ctx.restore()
    ctx.rectangle(fg.SPAN[0], -100, fg.SPAN[1] - fg.SPAN[0], H + 200)
    rgba(ctx, hexc("#12060A"), .42)
    ctx.fill()
    glow(ctx, 850, 960, 520, hexc("#FF4A3A"), .35 + .3 * (math.sin(t * 9) > 0))
    handset(ctx, 560, 1150 + 8 * math.sin(t * 20), 2.2, 1.45 + .03 * math.sin(t * 30))


def s_bekhabar(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.08, u), 540, 1000)
    aw.airfield(ctx, t, "storm", .6)
    for k, (x, y, s) in enumerate(((720, 1080, 1.0), (380, 1360, 1.5))):
        aw.gnat_front(ctx, x, y, s, t + k)
    ctx.restore()


def s_ghumman(ctx, u, t):
    ctx.save()
    camera(ctx, 1.1, 540, 1000)
    aw.airfield(ctx, t, "storm", .5)
    x = lerp(560, 1080, u * u)
    aw.gnat(ctx, x, 1010 - 60 * u * u, .72, t, -.05 * u, gear=True)
    for k in range(7):
        q = (t * 2 + k / 7) % 1
        soft(ctx, x - 190 - 300 * q, 1070, 50 + 70 * q, 30 + 30 * q, (1, 1, 1), .6 * (1 - q))
    aw.gnat(ctx, lerp(280, 360, u), 1360, 1.4, t, gear=True)
    ctx.restore()


def s_saath(ctx, u, t):
    pilot(ctx, t, mood="speak", talk=True, bg=lambda: aw.airfield(ctx, t, "storm", .5), z=lerp(1.0, 1.12, u), shake=.35, look=(.4, 0), s=3.2)


def s_bam(ctx, u, t):
    ctx.save()
    camera(ctx, 1.08, 540, 1000)
    ctx.translate((10 if u > .35 else 0) * math.sin(t * 60), (10 if u > .35 else 0) * math.cos(t * 53))
    aw.airfield(ctx, t, "storm", .35)
    aw.sabre(ctx, lerp(-300, 900, u), 420, .85, t, .03)
    x = lerp(560, 760, u)
    if u < .35:
        q = u / .35
        aw.bomb(ctx, lerp(150, 250, q), lerp(500, 1230, q * q), 1.0, lerp(.6, 1.4, q))
    aw.blast(ctx, 250, 1290, clamp((u - .35) / .75), 1.7)
    aw.gnat(ctx, x, 1240 + 6 * math.sin(t * 40), 1.25, t, gear=True)
    ctx.restore()
    flash(ctx, u, .35, (1, .9, .6), .8, .14)


def s_udaan(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.1, 1.0, u), 540, 900)
    aw.airfield(ctx, t, "storm", .3)
    aw.blast(ctx, 420, 1330, clamp(.30 + .6 * u), 1.9)
    q = ease_out_cubic(u)
    x, y = lerp(360, 700, q), lerp(1180, 560, q)
    aw.gnat(ctx, x, y, lerp(1.1, 1.5, q), t, -.42, gear=u < .5)
    for k in range(12):
        z = k / 12
        soft(ctx, x - 250 - 260 * z, y + 110 + 420 * z, 60 + 90 * z, 60 + 90 * z, hexc("#4A4038"), .7 * (1 - z) * (1 - .6 * u))
    ctx.restore()


def s_bichhad(ctx, u, t):
    ctx.save()
    camera(ctx, 1.05, 540, 800)
    aw.air(ctx, t, "storm", 450)
    ctx.push_group()
    aw.gnat(ctx, lerp(640, 900, u), lerp(620, 430, u), lerp(.72, .40, u), t, -.15)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(1 - ease_in_out(u) * .95)
    aw.fog(ctx, t * 2, 260, 800, lerp(.3, .95, u), 10)
    aw.gnat(ctx, 430, 1060 + 10 * math.sin(t * 2), 1.15, t, -.04)
    ctx.restore()


def s_akela(ctx, u, t):
    def bg():
        aw.air(ctx, t, "storm", 600)
        aw.fog(ctx, t * 2, 300, 1200, .8)
    pilot(ctx, t, mood="fear" if u < .6 else "firm", bg=bg, look=(math.sin(t * 2.6), -.3), z=lerp(1.08, 1.0, u))


def s_peechha(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.08, u), 600, 800)
    ctx.translate(540, 800)
    ctx.rotate(.07)
    ctx.translate(-540, -800)
    ctx.save()
    camera(ctx, 1.18, 540, 800)
    aw.air(ctx, t, "storm", 1300)
    ctx.restore()
    for k, (x, y) in enumerate(((760, 470), (880, 760))):
        aw.sabre(ctx, x + 14 * math.sin(t * 3 + k), y + 18 * math.sin(t * 2.4 + k * 2), .80, t, .04 * math.sin(t * 2 + k))
    gx, gy = lerp(120, 330, ease_in_out(u)), lerp(1180, 1060, u)
    aw.gnat(ctx, gx, gy, 1.15, t, -.22)
    if u > .35:
        aw.tracers(ctx, t, gx + 200, gy - 60, 880, 640, 8, 120)
        glow(ctx, gx + 150, gy - 20, 80, hexc("#FFE08A"), .6 + .4 * math.sin(t * 60))
    ctx.restore()


def s_chhodunga(ctx, u, t):
    pilot(ctx, t, mood="strain", talk=True, bank=-.35 + .2 * u, z=lerp(1.06, 1.22, ease_in_out(u)), shake=.5, look=(0, -.2), s=3.2)


def s_goliyan(ctx, u, t):
    ctx.save()
    ctx.save()
    camera(ctx, 1.35, 540, 800)
    ctx.translate(540, 800)
    ctx.rotate(.22 * math.sin(t * 1.5))
    ctx.translate(-540, -800)
    aw.air(ctx, t, "storm", 1200)
    ctx.restore()
    aw.sabre_front(ctx, 540, 460, 1.05, t, .10 * math.sin(t * 2), True)
    gx = 540 + 330 * math.sin(t * 2.5)
    for d in (-1, 1):
        aw.tracers(ctx, t, 540 + d * 60, 470, 540 + 330 * math.sin(t * 2.5 - 1.3) + d * 120, 1500, 12, 200, 9)
    aw.gnat_front(ctx, gx, 1060 + 40 * math.cos(t * 5), .95, t, .75 * math.cos(t * 2.5), gear=False)
    ctx.restore()


def s_khaali(ctx, u, t):
    def bg():
        aw.air(ctx, t, "storm", 900)
        aw.gnat(ctx, lerp(200, 900, u), 470, .6, t, -.3)
    pilot(ctx, t, "pak_f", "fear", bank=.12, mask=True, dark=True, s=3.1, look=(lerp(-.8, .8, u), -.4), bg=bg, shake=.2)


def s_ped(ctx, u, t):
    ctx.save()
    aw.air(ctx, t, "storm", 1300, low=True)
    aw.gnat(ctx, 540 + 40 * math.sin(t * 2), 1080 + 60 * math.sin(t * 2.2), 1.35, t, .10 * math.cos(t * 2.2))
    aw.sabre(ctx, -60 + 220 * u, 860 + 30 * math.sin(t * 2), .8, t, .05)
    aw.tracers(ctx, t, 200, 880, 1200, 960, 6, 160)
    ctx.restore()


def s_dobara(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.10, u), 540, 800)
    aw.air(ctx, t, "storm", 500, low=True)
    q = ease_in_out(u)
    for d in (-1, 1):
        aw.sabre_front(ctx, 540 + d * lerp(150, 270, q), lerp(160, 560, q), lerp(.45, 1.0, q), t, d * .22, u > .6)
    aw.gnat(ctx, 520, 1060 if WIDE[0] else 1240, .95, t, -.03)
    ctx.restore()


def s_dhuan(ctx, u, t):
    ctx.save()
    ctx.translate((1 - u) * 14 * math.sin(t * 60), 0)
    aw.air(ctx, t, "storm", 900, low=True)
    x, y = 690, 960 + 50 * math.sin(t * 1.5)
    aw.smoke(ctx, t, x - 120, y - 10, -700, -420, 24, 62)
    aw.gnat(ctx, x, y, 1.15, t, .05 + .03 * math.sin(t * 7))
    if u < .45:
        aw.tracers(ctx, t, -100, 500, 620, 980, 10, 160, 9)
        for k in range(7):
            if math.sin(t * 40 + k * 2) > .2:
                glow(ctx, x - 220 + 62 * k, y - 10 + 30 * math.sin(k * 3), 46, hexc("#FFE890"), .95)
    ctx.restore()


def s_dhuan2(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.1, 1.0, u), 540, 800)
    aw.air(ctx, t, "dawn", 260)
    x, y = lerp(640, 480, u), lerp(720, 900, u)
    aw.smoke(ctx, t, x + 90, y - 20, 560, -520, 22, 40)
    aw.gnat(ctx, x, y, .85, t, .12, flip=True)
    ctx.restore()


def s_aakhri(ctx, u, t):
    def bg():
        aw.air(ctx, t, "dawn", 500)
        for k in range(8):
            q = (t * .7 + k / 8) % 1
            soft(ctx, lerp(fg.SPAN[1] - 130, fg.SPAN[0] + 100, q), 560 + 400 * rnd(k, 3), 190, 150, hexc("#1A1612"), .55)
    pilot(ctx, t, mood="speak" if u < .5 else "calm", talk=u < .95, bank=.10 * math.sin(t), s=lerp(3.2, 3.75, ease_in_out(u)), look=(0, lerp(0, -.25, u)), shake=.3, bg=bg, sweat=.8, lit="#FFB070", lit_a=.25)
    for k in range(5):
        q = (t * .5 + k / 5) % 1
        soft(ctx, 180 + 170 * k + 40 * math.sin(t + k), lerp(1350, 500, q), 130 + 90 * q, 100 + 70 * q, hexc("#3A342E"), .34 * math.sin(math.pi * q))


def s_neeche(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.12, u), 540, 900)
    aw.air(ctx, t, "dawn", 200)
    q = u
    x, y = lerp(250, 620, q), lerp(520, 1120, q * q)
    aw.smoke(ctx, t, x - 60, y - 40, -520, -560, 22, 40)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, -1 if u > .45 else 1)
    aw.gnat(ctx, 0, 0, .8, t, .55 * (-1 if u > .45 else 1), burn=False, pilot=u < .6)
    ctx.restore()
    if u > .6:                                                 # the canopy flies off
        z = (u - .6) / .4
        ctx.save()
        ctx.translate(x - 160 * z, y - 260 * z)
        ctx.rotate(5 * z)
        form(ctx, [(60, 10), (40, -26), (0, -40), (-44, -26), (-64, 10)], aw.GLASS[0], aw.GLASS[1], (0, -40), (0, 10), k=.15, w=4, edge=hexc("#22303E"))
        ctx.restore()
    ctx.restore()


def s_dhuan_door(ctx, u, t):
    """Far away: only a column of smoke behind the ridge."""
    ctx.save()
    camera(ctx, lerp(1.0, 1.08, u), 620, 900)
    hm.glacier(ctx, t, "dawn")
    for k in range(18):
        q = (t * .16 + k / 18) % 1
        soft(ctx, 690 + 120 * q * q + 16 * math.sin(t + k), lerp(930, 330, q), 34 + 100 * q, 34 + 90 * q, hexc("#2A2420"), .62 * (1 - q))
    for x, s, w in ((300, .86, "jawan"), (470, .86, "jawan2")):
        contact(ctx, x, 1470, 100)
        person(ctx, x, 1470, s, t + x, w, "attention", "sad", look=(.6, -.5))
    ctx.restore()


def s_nishan(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 540, 1000)
    hm.glacier(ctx, t, "dawn", 560)
    glow(ctx, 540, 900, 640, hexc("#FFF0D0"), .5)
    wreck_panel(ctx, 540, 960, 1.18, t)
    for k in range(7):
        soft(ctx, 100 + 150 * k, 1220 + 20 * (k % 2), 130, 40, (1, 1, 1), .95)
    ctx.restore()
    hm.snowfall(ctx, t, 60)


def s_record(ctx, u, t, both=False):
    ctx.save()
    camera(ctx, lerp(1.0, 1.06, u), 540, 900)
    vgrad(ctx, ((0, "#1A120C"), (.4, "#5A3E26"), (1, "#1A100A")))
    table(ctx, 380, "#8A5A32", "#2A160A")
    glow(ctx, 540, 520, 640, hexc("#FFDC98"), .55)
    if both:
        dossier(ctx, 300, 800, .96, -.06, "india")
        q = ease_out_cubic(clamp(u * 3.5))
        dossier(ctx, lerp(1400, 785, q), 880, .96, .06, "pak")
    else:
        dossier(ctx, 540, 830, lerp(1.35, 1.45, u), -.03, "india")
    ctx.restore()


def s_afsar(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 540, 800)
    vgrad(ctx, ((0, "#121C16"), (.35, "#3E5A48"), (.62, "#2E4436"), (1, "#0C140E")))
    for k in range(3):                                         # bookshelf
        y = 420 + 210 * k
        for j in range(int((fg.SPAN[0] + 200) / 65), 16 - int((fg.SPAN[0] + 200) / 65)):
            h = 110 + 60 * rnd(j, k)
            col = hexc(("#8A3A34", "#C8A868", "#3A5A7A", "#5E7E4A", "#D8CDB0")[(j * 3 + k) % 5])
            form(ctx, [(-20 + 70 * j, y), (-20 + 70 * j, y - h), (40 + 70 * j, y - h), (40 + 70 * j, y)], mix(col, (1, 1, 1), .2), mix(col, (0, 0, 0), .5), (-20 + 70 * j, 0), (40 + 70 * j, 0), k=0, w=2)
        line(ctx, [(fg.SPAN[0], y + 8), (fg.SPAN[1], y + 8)], hexc("#5A3A20"), 20)
    glow(ctx, 820, 520, 480, hexc("#FFE0A0"), .6)
    person(ctx, 540, 1790, 1.7, t, "pak_off", "none", "calm" if u > .55 else "firm", full=False, look=(0, lerp(.9, -.1, ease_in_out(clamp(u * 1.5 - .3)))))
    table(ctx, 1080, "#9A6A3E", "#2A180C")
    fg.paper(ctx, 520, 1200, -.08, 1.9, 0)
    ctx.save()
    ctx.translate(540, 1790)
    ctx.scale(1.7, 1.7)
    p = fg.WHO["pak_off"]
    w = 8 * math.sin(t * 6) * (u < .55)
    fg.sleeve(ctx, p, (-96, -676), (-168, -500), (-96, -392), "relaxed", -1, 1.05)
    fg.sleeve(ctx, p, (96, -676), (176, -500), (48 + w, -400), "fist", -1, 1.05)
    line(ctx, [(36 + w, -396), (4 + w, -340)], hexc("#1A2A5A"), 6)
    ctx.restore()
    ctx.restore()


def s_datta(ctx, u, t):
    ctx.save()
    ctx.save()
    camera(ctx, 1.1, 540, 800)
    aw.air(ctx, t, "dawn", 900)
    ctx.restore()
    for k in range(4):
        aw.sabre(ctx, [130, 930, 110, 960][k], [430, 480, 1180, 1120][k] + 12 * math.sin(t * 2 + k), .50, t, .04, flip=k % 2 == 1)
    glow(ctx, 540, 800, 480, hexc("#FFF0C0"), .8)
    aw.gnat(ctx, 540, 800, lerp(1.1, 1.3, u), t, -.08)
    ctx.restore()


def s_pita_medal(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.5, 1.75, ease_in_out(u)), 540, 800)
    hall(ctx, t)
    ctx.restore()
    rim(ctx, 320, 520, 620)

    def arms():
        p = fg.WHO["pita"]
        fg.sleeve(ctx, p, (-92, -676), (-140, -560), (-34, -560), "open", 1, 1.1)
        fg.sleeve(ctx, p, (92, -676), (140, -560), (34, -560), "open", -1, 1.1)
    s = 2.5
    person(ctx, 540, 640 + 800 * s, s, t, "pita", "none", "sad", full=True, look=(0, .7), tear=clamp(u * 1.4), front=arms, lit="#FFE0A8", lit_a=.2)
    medal(ctx, 540, 1235, .72, t)


def s_medal(ctx, u, t):
    vgrad(ctx, ((0, "#1A0A24"), (.45, "#4A1E5E"), (1, "#12061A")))
    for k in range(18):
        a = k * math.tau / 18 + t * .08
        ctx.move_to(540, 800)
        ctx.line_to(540 + 1700 * math.cos(a - .05), 800 + 1700 * math.sin(a - .05))
        ctx.line_to(540 + 1700 * math.cos(a + .05), 800 + 1700 * math.sin(a + .05))
        ctx.close_path()
        rgba(ctx, hexc("#FFD890"), .12)
        ctx.fill()
    glow(ctx, 540, 800, 640, hexc("#FFD890"), .7)
    medal(ctx, 540, 830, lerp(1.9, 2.25, ease_in_out(u)), t)
    sparks(ctx, t, 30, hexc("#FFE8A8"), 1500, 250)


def s_mitaya(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.35, 1.62, ease_in_out(u)), 500, 480, 540, 720)
    wood_room(ctx, t)
    board(ctx, 540, 430, 1.15, clamp((u - .25) / .6))
    ctx.restore()


def s_salaam(ctx, u, t):
    ctx.save()
    camera(ctx, lerp(1.10, 1.0, ease_in_out(u)), 540, 900)
    aw.airfield(ctx, t, "dawn", .15)
    for k in range(16):
        an = -math.pi + k * math.pi / 15 + .02 * math.sin(t)
        ctx.move_to(540, 780)
        ctx.line_to(540 + 1600 * math.cos(an - .03), 780 + 1600 * math.sin(an - .03))
        ctx.line_to(540 + 1600 * math.cos(an + .03), 780 + 1600 * math.sin(an + .03))
        ctx.close_path()
        rgba(ctx, (1, .95, .78), .16)
        ctx.fill()
    glow(ctx, 540, 760, 560, hexc("#FFF2C8"), .75)
    flag(ctx, 120, 1300, t, "india", 2.3, 400)
    soft(ctx, 560, 1480, 640, 50, (0, 0, 0), .4)
    aw.gnat_front(ctx, 560, 1180, 1.65, t, lamp=False)
    contact(ctx, 540, 1700, 160)
    person(ctx, 540, 1700, 1.20, t, "sekhon", "salute", "smile", lit="#FFE0A8", lit_a=.3)
    ctx.restore()


# scene -> [(cue word or fraction where the shot starts, shot)], sounds as (shot index, offset, name)
SHOTS = {
    "chhah": ([(0, s_hook)], [(0, .02, "boom"), (0, .6, "boom"), (0, 1.3, "thud")]),
    "daud": ([(0, s_daud)], [(0, .05, "whoosh"), (0, .5, "soft_thud")]),
    "ladka": ([(0, s_ladka), ("AUR", s_alone)], [(1, 0, "whoosh")]),
    "shabd": ([(0, s_radio)], [(0, .1, "beep"), (0, 1.2, "tick"), (0, 1.5, "tick")]),
    "naam": ([(0, s_naam), ("AUR", s_village)], [(0, .1, "shimmer"), (1, 0, "soft_thud")]),
    "pita": ([(0, s_pita), ("BETA", s_bachpan)], [(0, .3, "whoosh"), (1, 0, "shimmer")]),
    "kad": ([(0, s_kad), ("UDAANE", s_tang)], [(1, 0, "thud")]),
    "brother": ([(0, s_crew), ("SABNE", s_crew2)], [(0, .1, "soft_thud"), (1, 0, "pop")]),
    "jawa": ([(0, s_jawa), ("SHAADI", s_shaadi)], [(0, .1, "soft_thud"), (1, 0, "shimmer")]),
    "number": ([(0, s_board), ("HAMESHA", s_board2)], [(1, .1, "soft_thud")]),
    "jung": ([(0, s_jung), ("USE", s_srinagar)], [(0, 0, "boom"), (1, 0, "whoosh")]),
    "dar": ([(0, s_dar), ("KAHIN", s_dar2)], [(1, 0, "soft_thud")]),
    "kohra": ([(0, s_kohra), ("WAHAN", s_lookout)], [(0, .1, "whoosh"), (1, 0, "soft_thud")]),
    "sabre": ([(0, s_sabres), ("CHHIPKAR", s_pakpilot)], [(0, .2, "whoosh"), (1, 0, "thud")]),
    "chauki": ([(0, s_chauki)], [(0, .1, "whoosh"), (0, 1.2, "beep"), (0, 1.5, "beep")]),
    "sandesh": ([(0, s_sandesh), ("PILOTON", s_bekhabar)], [(0, .1, "beep"), (0, .45, "beep"), (1, 0, "thud")]),
    "saath": ([(0, s_ghumman), ("SEKHON", s_saath)], [(0, .1, "whoosh"), (1, 0, "soft_thud")]),
    "bam": ([(0, s_bam), ("DHUEN", s_udaan)], [(0, .9, "boom"), (1, .1, "whoosh")]),
    "akela": ([(0, s_bichhad), ("SEKHON", s_akela)], [(0, .1, "whoosh"), (1, 0, "soft_thud")]),
    "chhodunga": ([(0, s_peechha), ("RADIO", s_chhodunga)], [(0, .1, "whoosh"), (0, 1.2, "thud"), (1, 0, "thud")]),
    "goliyan": ([(0, s_goliyan), ("SAARI", s_khaali)], [(0, .3, "thud"), (0, .6, "thud"), (0, .9, "thud"), (1, .1, "tick"), (1, .3, "tick")]),
    "ped": ([(0, s_ped), ("TABHI", s_dobara)], [(0, .1, "whoosh"), (1, .1, "whoosh")]),
    "dhuan": ([(0, s_dhuan), ("GNAT", s_dhuan2)], [(0, .2, "thud"), (0, .4, "boom"), (1, 0, "soft_thud")]),
    "aakhri": ([(0, s_aakhri)], [(0, .1, "beep")]),
    "zameen": ([(0, s_neeche), ("ZAMEEN", s_dhuan_door)], [(0, .3, "whoosh"), (1, 0, "soft_thud")]),
    "nishan": ([(0, s_nishan)], [(0, .25 + .15 * k, "tick") for k in range(12)]),
    "record": ([(0, s_record), ("PAKISTAN", lambda c, u, t: s_record(c, u, t, True))], [(0, .1, "soft_thud"), (1, .15, "thud")]),
    "afsar": ([(0, s_afsar), ("LADKA", s_datta)], [(1, 0, "whoosh")]),
    "chakra": ([(0, s_pita_medal), ("VAYUSENA", s_medal)], [(0, .1, "soft_thud"), (1, 0, "shimmer")]),
    "ek": ([(0, s_mitaya), ("WO", s_salaam)], [(0, .9, "soft_thud"), (1, 0, "boom"), (1, .1, "shimmer")]),
}
CUT = .06                                                      # the picture changes just before the word


class Shot(Cued):
    key = ""

    def cuts(self, d):
        shots, n = SHOTS[self.key][0], len(SHOTS[self.key][0])
        out = [0.0]
        for i, (at, _) in enumerate(shots[1:], 1):
            x = self.cue(at, d * i / n) - CUT
            out.append(min(max(x, out[-1] + .7), d - .6))
        return out

    def events(self, d):
        c = self.cuts(d)
        return [(c[i] + off, name) for i, off, name in SHOTS[self.key][1] if c[i] + off < d - .05]

    def draw(self, ctx, t, d):
        c = self.cuts(d)
        i = max(k for k, x in enumerate(c) if t >= x or k == 0)
        end = c[i + 1] if i + 1 < len(c) else d
        ctx.save()
        SHOTS[self.key][0][i][1](ctx, clamp((t - c[i]) / max(.1, end - c[i])), t - c[i])
        ctx.restore()
        if self.key == "ek" and t > d - .3 and not WIDE[0]:                    # loop back into the first frame
            ctx.push_group()
            s_hook(ctx, 0.0, 0.0)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - .3)) / .3))


SCENE_CLASSES = {k: type("S_" + k, (Shot,), {"key": k}) for k in SHOTS}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


# 16:9 camera (core/widescreen.py): shot -> (centre y on the tall scene, zoom)
FRAMES = {
    "s_hook": (845, .93), "s_daud": (930, 1.0), "s_ladka": (825, .97), "s_radio": (880, 1.0), "s_village": (985, .95), "s_pita": (945, .88), "s_kad": (1040, .92), "s_tang": (830, .95),
    "s_crew": (1040, 1.0), "s_jawa": (1000, .95), "s_shaadi": (770, .95), "s_board": (725, .92), "s_board2": (770, 1.0), "s_jung": (760, 1.0), "s_srinagar": (900, 1.0), "s_dar": (1020, .95),
    "s_alone": (790, .97), "s_khaali": (790, .93), "s_dar2": (825, 1.0), "s_kohra": (1010, 1.0), "s_lookout": (930, .92), "s_sabres": (790, 1.0), "s_chauki": (755, .97), "s_sandesh": (910, 1.0), "s_bekhabar": (1080, .95), "s_ghumman": (1070, .95),
    "s_saath": (830, .97), "s_bam": (830, .90), "s_bichhad": (790, 1.0), "s_peechha": (790, .95), "s_chhodunga": (815, .95), "s_goliyan": (740, .96), "s_ped": (960, 1.0), "s_dobara": (745, 1.0),
    "s_dhuan": (890, 1.0), "s_dhuan2": (800, 1.0), "s_aakhri": (815, .93), "s_dhuan_door": (900, .92), "s_nishan": (900, 1.0), "s_record": (850, 1.0), "<lambda>": (850, 1.0), "s_afsar": (800, .97),
    "s_datta": (800, 1.0), "s_pita_medal": (870, .98), "s_medal": (790, .95), "s_mitaya": (770, 1.0), "s_salaam": (915, .91),
}


def thumbnail_wide(ctx):
    """Movie-poster thumbnail on a 1920x1080 canvas: who it is and that it is a short movie."""
    ctx.save()
    ctx.translate(420, -330)
    aw.air(ctx, 1.0, "dawn", 0, haze=0)
    ctx.restore()
    ctx.rectangle(0, 0, 1920, 1080)
    rgba(ctx, hexc("#1A0A1E"), .38)
    ctx.fill()
    glow(ctx, 620, 470, 900, hexc("#FF8A2A"), .75)
    glow(ctx, 1480, 420, 620, hexc("#FFD890"), .75)
    for k, (x, y, z, r) in enumerate(((130, 330, .42, .10), (420, 250, .50, -.06), (730, 300, .44, .08), (1010, 235, .40, -.10))):
        aw.sabre_front(ctx, x, y, z, 1.0 + k, r, k in (1, 2))
    aw.smoke(ctx, 1.0, 330, 560, -520, 150, 22, 46)
    aw.tracers(ctx, .6, 420, 270, 560, 560, 5, 90, 8)
    aw.tracers(ctx, .8, 730, 320, 760, 600, 5, 90, 8)
    aw.gnat(ctx, 590, 530, 1.22, 1.0, -.10)
    sparks(ctx, 1.3, 26, hexc("#FFC060"), 900, 150, r=1.5)
    person(ctx, 1500, 470 + 800 * 3.15, 3.15, 1.0, "sekhon", "stand", "firm", look=(-.25, 0), lit="#FFC890", lit_a=.28)
    g = cairo.LinearGradient(0, 560, 0, 1080)                  # dark floor for the title
    g.add_color_stop_rgba(0, .04, .02, .05, 0)
    g.add_color_stop_rgba(.45, .04, .02, .05, .80)
    g.add_color_stop_rgba(1, .02, .01, .03, 1)
    ctx.set_source(g)
    ctx.rectangle(0, 560, 1920, 520)
    ctx.fill()
    rrect(ctx, 56, 44, 560, 124, 14)
    rgba(ctx, hexc("#D8141E"))
    ctx.fill()
    text(ctx, "SHORT MOVIE", 336, 108, 98, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, "NIRMALJIT SINGH", 60, 755, 148, (1, 1, 1), font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "SEKHON", 56, 935, 270, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=26)
    medal(ctx, 1160, 935, .56, .6)
    text(ctx, "PARAM VIR", 1262, 890, 92, (1, 1, 1), font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "CHAKRA", 1262, 985, 92, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=14)


UPLOAD = {
    "titles": [
        "6 Sabre vs 1 Gnat: Nirmaljit Sekhon Ki Aakhri Udaan #shorts",
        "Vayusena Ka Akela Param Vir Chakra: Nirmaljit Singh Sekhon #shorts",
        "37 Goliyan Lagi, Phir Bhi Akela Lada: Flying Officer Sekhon #shorts",
    ],
    "title": "6 Sabre vs 1 Gnat: Nirmaljit Sekhon Ki Aakhri Udaan #shorts",
    "thumb_text": "6 vs 1",
    "queries": ["nirmaljit singh sekhon", "flying officer sekhon", "param vir chakra air force"],
    "description": (
        "Flying Officer Nirmaljit Singh Sekhon, 18 Squadron, Indian Air Force. 14 December 1971, Srinagar: 6 Pakistani Sabre jets ne "
        "airfield par hamla kiya. Sekhon ne girte bamon ke beech apna chhota sa Gnat udaya aur akele ladte rahe. Wo Vayusena ke "
        "ek hi Param Vir Chakra vijeta hain. Dost unhe Brother kehte the, aur wo hamesha number 2 rehna chahte the.\n\n"
        "Note: do Sabre ko maarne ki baat Param Vir Chakra ke citation se hai. Pakistan ke Air Cdre Kaiser Tufail likhte hain ki "
        "unka koi Sabre nahi gira, par wo bhi maante hain ki Sekhon akele maidaan mein date rahe. Scenes animated hain.\n\n"
        "Sources: Param Vir Chakra citation (Bharat Rakshak), Kaiser Tufail (A Hard Nut to Crack), The Quint (Air Cdre B S Ghumman ki "
        "yaadein), The Tribune, Swarajya, Wikipedia.\n\n"
        "#Shorts #NirmaljitSinghSekhon #ParamVirChakra #IndianAirForce #RealityShift"
    ),
    "tags": ["nirmaljit singh sekhon", "flying officer sekhon", "param vir chakra", "indian air force", "gnat vs sabre", "1971 war", "srinagar 1971", "sekhon biography",
             "indian air force story", "reality shift"],
    "hashtags": ["#Shorts", "#NirmaljitSinghSekhon", "#ParamVirChakra"],
    "pinned_comment": "6 jahaaz saamne the aur saathi bichhad chuka tha. Aapke hisaab se Sekhon ko kya karna chahiye tha: AKELE LADNA, ya LAUT KAR madad lana? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    aw.airfield(ctx, 1.0, "dawn", .2)
    sabre_swarm(ctx, 1.0, 6, 540, 720, .40)
    aw.gnat_front(ctx, 830, 1340, 1.1, 1.0)
    glow(ctx, 360, 1150, 620, hexc("#FFE0A0"), .6)
    person(ctx, 380, 1240 + 800 * 2.7, 2.7, 1.0, "sekhon", "stand", "firm", full=False, lit="#FFE0A8", lit_a=.25)
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, .03, .05, .14, 1)
    g.add_color_stop_rgba(.7, .03, .05, .14, .8)
    g.add_color_stop_rgba(1, .03, .05, .14, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    text(ctx, "6 vs 1", 540, 230, 280, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=28)
    text(ctx, "AKELA PARAM VIR", 540, 450, 130, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.sekhon_pvc")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
