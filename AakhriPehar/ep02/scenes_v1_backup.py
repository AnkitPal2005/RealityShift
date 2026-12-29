import sys, json, pathlib
R = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(R.parent/"ep01"))
import draw as D
from draw import *
R = pathlib.Path(__file__).resolve().parent; T = json.load(open(R/"timing.json")); D.WORRY = ("golu", "maa", "papa")
def pale(u): a, b = hx("#B0703F"), hx("#CFC3B4"); D.SK["papa"] = "#"+"".join(f"{int(255*(a[i]+(b[i]-a[i])*u)):02X}" for i in range(3))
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
def wide2(c, tq, papa=1, maa=1, dada=1, shake=0, look=-.8, plook=0, bed="body"):
    yard(c, tq); person(c, 190, 1335, 1.25, "dada", dada, tq, 1, 1); person(c, 425, 1325, 1.2, "maa", maa, tq, .6, 2)
    k = 7*math.sin(tq*16)*shake; person(c, 655+k, 1325, 1.25, "papa", papa, tq, plook, 3); person(c, 850+k*.5, 1330, .95, "golu", 0, tq, look, 4)
    if shake: ln(c, [(800+k*.5, 1220), (762+k, 1180), (735+k, 1165)], "#9A5F17", 30); ell(c, 732+k, 1163, 18, 16); fill(c, SK["golu"])
    body_side(c, 0, tq) if bed == "body" else pillows(c); diya(c, 1010, 1610, .8, tq); diya(c, 80, 1620, .65, tq+3)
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
def hand(c, u):
    c.save(); c.translate(250-150*(1-u), 1285-120*(1-u)); c.rotate(-.16)
    def h():
        smooth(c, [(-190, -150), (-60, -100), (40, -80), (130, -40), (140, 40), (60, 60), (-60, 40), (-180, -10)]); fill(c, "#84786F")
        for i, (x, l) in enumerate(((-52, 165), (4, 215), (62, 225), (116, 180))):
            ln(c, [(x, 0), (x+12, l*.5), (x+4, l)], "#9A8C80", 40); ln(c, [(x-12, l*.45), (x+10, l*.5), (x+28, l*.45)], "#4A3E3A", 5)
            smooth(c, [(x-13, l-6), (x+4, l-16), (x+20, l-6), (x+10, l+74)]); fill(c, "#120B10")
        for i in range(3): ln(c, [(-150+i*50, -100+i*14), (-120+i*50, -50+i*12), (-130+i*50, 0)], "#4A3E3A", 5, .8)
    pc.cutout(c, h, edge=5, lift=(6, 12)); ln(c, [(-60, -92), (-74, -20), (-58, 44), (-80, 150), (-60, 250)], "#C81E1E", 8); c.restore()
def golu_close(c, tq, hu, look, lean):
    c.set_source(lin(0, 0, 0, H, (0, "#070B18"), (1, "#2A1B1A"))); c.paint(); pc.torn_layer(c, 1250, "#3E281D", 9, amp=20)
    person(c, 540, 2050, 4, "golu", 0, tq, look, 4)
    if hu > 0: hand(c, ease(hu))
    if lean > 0:                                       # Dadi leans in at his ear
        c.save(); c.translate(1130-250*ease(lean), 880); c.rotate(-.12); c.scale(1.25, 1.25); face(c, .75, 1, .55+.12*math.sin(tq*9), tq); c.restore()
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); tq = pc.step(t); c.save(); pale(0); lx, ly, lr, dk = 540, 1300, 1250, .92
    pr = lambda a, b: cl((t-T[a])/(T[b]-T[a]))
    if t < T["B"]: pc.cam(c, 540, 850, 1.1+.2*t/T["B"], 0); head_shot(c, tq); lx, ly, lr = 800, 620, 1150
    elif t < T["B2"]: pc.cam(c, 540, 1250, 1+.1*pr("B", "B2"), 0); wide2(c, tq, shake=1, look=-1)
    elif t < T["C"]: pc.cam(c, 755, 1090, 1.9+.15*pr("B2", "C"), 1, 540, 900); wide2(c, tq, papa=0, shake=1, look=-1, plook=1); lx, ly, lr = 600, 1050, 1150
    elif t < T["D"]: u = pr("C", "D"); pale(ease(u*2)); pc.cam(c, 655, 1030, 3+.5*u, 1, 540, 860); wide2(c, tq, papa=0, plook=-.2); lx, ly, lr = 540, 1000, 1100
    elif t < T["E"]: u = pr("D", "E"); pale(1); pc.cam(c, 830-560*u, 1300, 2.1, 1, 540, 960); wide2(c, tq, papa=0, maa=0, dada=0); lx, ly, lr = 540, 960, 1000
    elif t < T["F"]:
        pale(1); q = t-T["pull"]; x, y = pc.shake(tq, T["pull"], 30); c.translate(x, y)
        pc.cam(c, 540, 1280, 1.12+.1*pr("E", "pull")+.22*cl(q/2.2), 0); wide2(c, tq, 0, 0, 0, bed="body" if q < 0 else "pillows", look=-.5)
        if 0 <= q < .7: flying(c, q/.7)
    elif t < T["G"]: u = pr("F", "G"); pc.cam(c, 540, 1000, 1+.07*u, 0); door(c, tq, cl((u-.12)/.8)); person(c, 640, 2100, 3.6, "maa", 0, tq, -.2, 2); lx, ly, lr = 480, 1050, 1350
    elif t < T["H"]: u = pr("G", "H"); pc.cam(c, 540, 1050, 1+.12*u, 0); golu_close(c, tq, (tq-T["hand"])/.9, 0 if t < T["hand"]+1.2 else -1, 0); lx, ly, lr = 520, 1100, 1250
    elif t < T["I"]: u = pr("H", "I"); pc.cam(c, 640, 1180, 1+.35*ease(u), 0); door(c, tq, 1.4); person(c, 640, 2100, 3.6, "maa", 0, tq, 0, 2); lx, ly, lr = 620, 1100, 1150
    else: u = pr("I", "end"); x, y = pc.shake(tq, T["I"], 20); c.translate(x, y); pc.cam(c, 700, 1080, 1.1+.18*u, 0); golu_close(c, tq, 1, 1 if u > .25 else 0, (tq-T["I"])/.7); lx, ly, lr, dk = 640, 1130, 950, .97
    c.restore(); light(c, lx, ly, lr, tq, dk)
    if t < T["B"]: label(c, t, -.4, ["DADI KI AAKHRI RAAT", "PART 2"], 300, ("PART 2",), 76)
    if T["B"] < t < T["B2"]: label(c, t, T["B"]+.1, ["RAAT", "11 BAJE"], 330, ("11 BAJE",), 88)
    pc.grain(c, .8); return s
