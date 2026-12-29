"""Episode 2 in full figures: every character head to toe, in the Divya Rahasya shaded rig (../patra.py)."""
import sys, json, pathlib
R = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(R.parent), str(R.parent/"ep01")]
import patra as P
from draw import *
from patra import cut, REST
R = pathlib.Path(__file__).resolve().parent; T = json.load(open(R/"timing.json"))
def pillows(c):
    def cot():
        for x in (150, 905): c.rectangle(x, 1370, 30, 190); fill(c, "#4B2C1A")
        c.rectangle(120, 1385, 845, 34); fill(c, "#7A4A2A")
        for i in range(27): ln(c, [(132+i*31, 1388), (148+i*31, 1416)], "#C9A877", 5)
    pc.cutout(c, cot, edge=5)
    for x, r, col, dk in ((250, -.06, "#A8414B", "#6A1F2B"), (440, .05, "#C99A3A", "#80591C"), (640, -.04, "#4E7C74", "#294A46"), (835, .07, "#A8414B", "#6A1F2B")):
        c.save(); c.translate(x, 1328); c.rotate(r)
        def p():
            smooth(c, [(-105, -56), (0, -44), (105, -56), (96, 0), (105, 58), (0, 48), (-105, 58), (-96, 0)]); fill(c, lin(0, -56, 0, 58, (0, col), (1, dk)))
            for q in (-1, 1): ln(c, [(q*86, -40), (q*52, -14), (q*44, 6)], dk, 5)
        pc.cutout(c, p, edge=5); c.restore()
def flying(c, u):
    c.save(); c.translate(1500*u*u+80*u, -900*u); c.rotate(.5*u)
    def s(): smooth(c, [(120, 1390), (260, 1200-120*u), (480, 1290), (700, 1130), (960, 1250), (1000, 1430), (780, 1500), (560, 1420), (330, 1520)]); fill(c, lin(0, 1150, 0, 1500, (0, "#F6F1E4"), (1, "#9A969A"))); [ln(c, [(x, 1260), (x+30, 1350), (x-10, 1450)], "#8D8A90", 7, .7) for x in (330, 520, 740, 880)]
    pc.cutout(c, s); c.restore()
def door(c, tq, crawl):
    c.set_source(lin(0, 0, 0, H, (0, "#3B2A22"), (1, "#5C3B28"))); c.paint()
    def d():
        c.rectangle(330, 330, 620, 1600); fill(c, "#2C1A12"); c.rectangle(365, 370, 550, 1560); fill(c, "#6A4024")
        for x in range(365, 915, 92): c.rectangle(x, 370, 6, 1560); fill(c, "#3B2214")
        c.rectangle(520, 640, 320, 26); fill(c, "#8C8F98"); ell(c, 520, 653, 30, 30); fill(c, "#6B6E78"); ell(c, 840, 653, 24, 24); fill(c, "#6B6E78")
    pc.cutout(c, d)
    y = 1500-1500*crawl; c.save(); c.translate(170+18*math.sin(tq*9), y); c.set_source_rgba(.01, .01, .03, .82); k = math.sin(tq*12)      # crawling shadow
    smooth(c, [(-48, -60), (0, -90), (48, -60), (58, 90), (30, 230), (-30, 230), (-58, 90)]); c.fill(); ell(c, 0, -135, 46, 56); c.fill(); smooth(c, [(-46, -140), (46, -140), (64, 20), (0, 50), (-64, 20)]); c.fill()
    c.set_line_width(24); c.set_line_cap(1); c.set_line_join(1)
    for q in (-1, 1):
        for a in ([(q*40, -40), (q*120, -90-q*k*30), (q*95, -210-q*k*50)], [(q*34, 200), (q*130, 160+q*k*30), (q*110, 320+q*k*50)]): c.move_to(*a[0]); c.line_to(*a[1]); c.line_to(*a[2]); c.stroke()
    c.restore()
def floor(c): pc.torn_layer(c, 1530, "#4A3022", 12, amp=14)
POINT = ((-126, -570), (-112, -450), (150, -560), (190, -430)); PULL = ((-150, -580), (-190, -450), (150, -580), (190, -450)); UP = ((-150, -600), (-150, -760), (150, -600), (150, -760))
MOUTH = ((-126, -590), (-16, -712), (126, -590), (16, -706))
def parivar4(c, tq, moods, papaJ=REST, look=(0, .8), golook=(-.8, .3), sh=0.):
    """Whole family on their feet behind the cot."""
    y = 1420
    cut(c, lambda: P.aadmi(c, 165, y, .8, tq, "dada_ap", moods[0], look=look), 165, y, tq, 1, s=.8)
    cut(c, lambda: P.maa(c, 410, y, .77, tq, moods[1], look=look), 410, y, tq, 2, s=.77)
    cut(c, lambda: P.aadmi(c, 665, y, .82, tq, "papa_ap", moods[2], J=papaJ, look=look), 665, y, tq, 3, s=.82)
    cut(c, lambda: P.golu(c, 915, y, 1.02, tq, moods[3], golook, .5, shiver=sh), 915, y, tq, 4, h=520, w=190, s=1.02)
def khaat(c, tq, bed="body", dy=250):
    c.save(); c.translate(0, dy); body_side(c, 0, tq) if bed == "body" else pillows(c); c.restore()
def dadi_piche(c, tq, x, y, s, a):
    """Dadi standing in the dark, barely lit."""
    cut(c, lambda: P.dadi(c, x, y, s, tq, 0, .75), x, y, tq, 7, s=s, edge=3)
    c.set_source(rad(x, y-520*s, 760*s, (0, "#04060E", a), (.7, "#04060E", a*.9), (1, "#04060E", 0))); c.paint()
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); tq = pc.step(t); c.save(); P.papa_pale(0); lx, ly, lr, dk = 540, 1150, 1500, .85
    pr = lambda a, b: cl((t-T[a])/(T[b]-T[a]))
    if t < T["B"]:
        u = t/T["B"]; pc.cam(c, 540, 1100, 1+.1*u, 0); yard(c, tq); dadi_piche(c, tq, 800, 1370, .93, .62-.3*u)
        cut(c, lambda: P.golu(c, 390, 1560, 1.75, tq, "dar", (0, 0), .5, shiver=.6), 390, 1560, tq, 4, h=520, w=190, s=1.75); khaat(c, tq, dy=300); lx, ly, lr = 420, 1050, 1350
    elif t < T["B2"]:
        u = pr("B", "B2"); pc.cam(c, 600, 1250, 1+.1*u, 0); yard(c, tq)
        cut(c, lambda: P.aadmi(c, 170, 1420, .84, tq, "dada_ap", "sleep", down=True, nod=1), 170, 1420, tq, 1, s=.84)
        cut(c, lambda: P.maa(c, 430, 1420, .84, tq, "sleep", sit=True), 430, 1420, tq, 2, s=.84)
        cut(c, lambda: P.aadmi(c, 700, 1420, .88, tq, "papa_ap", "sleep", down=True, nod=.8), 700, 1420, tq, 3, s=.88)
        x = 1130-210*ease(u*2.2); cut(c, lambda: P.golu(c, x, 1430, 1.05, tq, "dar", (-1, .2), .3), x, 1430+10*abs(math.sin(tq*9))*(u < .45), tq, 4, h=520, w=190, s=1.05); khaat(c, tq)
    elif t < T["C"]:
        u = pr("B2", "C"); k = 8*math.sin(tq*16); pc.cam(c, 540, 1200, 1+.09*u, 0); yard(c, tq); diya(c, 90, 1640, 1, tq)
        cut(c, lambda: P.aadmi(c, 370+k, 1620, 1.25, tq, "papa_ap", "calm" if u < .3 else "sad", down=True, look=(1, .1)), 370+k, 1620, tq, 3, s=1.25)
        cut(c, lambda: P.golu(c, 770, 1630, 1.6, tq, "dar", (-1, -.1), .2+.6*abs(math.sin(tq*9)), J=((-130, -270), (-172+k*.6, -300), (98, -236), (88, -150))), 770, 1630, tq, 4, h=520, w=230, s=1.6)
    elif t < T["D"]:
        u = pr("C", "D"); P.papa_pale(ease(u*1.8)); pc.cam(c, 540, 1000, 1+.55*ease(u), 0); yard(c, tq); floor(c)
        cut(c, lambda: P.golu(c, 880, 1590, 1.2, tq, "dar", (-1, -.6), .3), 880, 1590, tq, 4, h=520, w=190, s=1.2)
        cut(c, lambda: P.aadmi(c, 500, 1660, 1.2, tq, "papa_ap", "dar", look=(-.3, .6)), 500, 1660, tq, 3, s=1.2)
    elif t < T["E"]:
        u = pr("D", "E"); P.papa_pale(1); pc.cam(c, 760-440*u, 1330, 1.35, 1, 540, 1050); yard(c, tq); parivar4(c, tq, ("sad", "sad", "dar", "dar"), look=(0, 1)); khaat(c, tq); lx, ly, lr = 540, 1150, 1250
    elif t < T["F"]:
        P.papa_pale(1); q = t-T["pull"]; x, y = pc.shake(tq, T["pull"], 30); c.translate(x, y); pc.cam(c, 540, 1300, 1+.05*pr("E", "pull")+.12*cl(q/2.2), 0); yard(c, tq)
        J = POINT if q < -.35 else (PULL if q < 0 else UP if q < .6 else REST); f = ("shock", "dar", "dar", "dar") if q >= 0 else ("calm", "sad", "dar", "dar")
        parivar4(c, tq, f, J, sh=q > 0); khaat(c, tq, "body" if q < 0 else "pillows")
        if 0 <= q < .7: c.save(); c.translate(0, 200); flying(c, q/.7); c.restore()
    elif t < T["G"]:
        u = pr("F", "G"); pc.cam(c, 540, 1100, 1+.05*u, 0); door(c, tq, cl((u-.12)/.8)); floor(c); diya(c, 960, 1720, 1, tq)
        cut(c, lambda: P.maa(c, 640, 1680, 1.2, tq, "dar", look=(-.9, 0), talk=T["07"] < t < T["07"]+1.9, shiver=1), 640, 1680, tq, 2, s=1.2)
    elif t < T["H"]:
        u = pr("G", "H"); v = cl((tq-T["hand"])/.9); pc.cam(c, 480, 1000, 1+.3*ease(u*1.2), 0); yard(c, tq); floor(c); c.set_source_rgba(.01, .015, .04, .55); c.paint()
        cut(c, lambda: P.golu(c, 540, 1690, 2.1, tq, "dar", (0, .1) if t < T["hand"]+1.2 else (-1, .5), .2+.3*v, shiver=.5*v), 540, 1690, tq, 4, h=520, w=190, s=2.1)
        if v > 0: c.save(); c.translate(415, 1035); c.scale(1, .15+.85*ease(v)); pc.cutout(c, lambda: P.claw(c, 0, 0, 1.25, .1), edge=5, bbox=(-120, -70, 240, 300)); c.restore()
        lx, ly, lr = 520, 1080, 1350
    elif t < T["I"]:
        u = pr("H", "I"); pc.cam(c, 640, 950, 1+.25*ease(u), 0); door(c, tq, 1.4); floor(c); diya(c, 960, 1720, 1, tq)
        cut(c, lambda: P.maa(c, 640, 1680, 1.2, tq, "dar", look=(0, .3), joints=MOUTH if u > .35 else None, shiver=1), 640, 1680, tq, 2, s=1.2)
    else:
        u = pr("I", "end"); v = ease((tq-T["I"])/.6); x, y = pc.shake(tq, T["I"], 22); c.translate(x, y); pc.cam(c, 540, 1000, 1+.32*u, .9); yard(c, tq); floor(c); c.set_source_rgba(.01, .015, .04, .6); c.paint()
        X = 700; cut(c, lambda: P.dadi(c, X, 1660, 1.0+.32*v, tq, .75, .55+.4*u+.05*math.sin(tq*9), claws=(0, 1), lean=-.07*v), X, 1660, tq, 7, s=1.35, w=420)
        cut(c, lambda: P.golu(c, 400, 1690, 1.75, tq, "dar", (1 if u > .3 else 0, -.4 if u > .3 else 0), .7, shiver=1), 400, 1690, tq, 4, h=520, w=190, s=1.75)
        pc.cutout(c, lambda: P.claw(c, 298, 1145, 1.05, .1), edge=5, bbox=(190, 1080, 220, 260)); lx, ly, lr, dk = 560, 950, 1300, .92
    c.restore(); light(c, lx, ly, lr, tq, dk)
    if t < T["B"]: label(c, t, -.4, ["DADI KI AAKHRI RAAT", "PART 2"], 300, ("PART 2",), 76)
    if T["B"] < t < T["B2"]: label(c, t, T["B"]+.1, ["RAAT", "11 BAJE"], 330, ("11 BAJE",), 88)
    pc.grain(c, .8); return s
