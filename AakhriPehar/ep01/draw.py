import sys, json, math, pathlib
R = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(R.parent.parent/"SanatanKatha"))
import cairo
from core import papercut as pc
T = json.load(open(R/"timing.json")); W, H = 1080, 1920
cl = lambda u: max(0., min(1., u)); ease = lambda u: 1-(1-cl(u))**3
def hx(s, a=1): s = s.lstrip("#"); return tuple(int(s[i:i+2], 16)/255 for i in (0, 2, 4))+(a,)
def smooth(c, p, close=True):
    n = len(p); g = (lambda i: p[i % n]) if close else (lambda i: p[max(0, min(n-1, i))]); c.move_to(*p[0])
    for i in range(n if close else n-1):
        a, b, d, e = g(i-1), g(i), g(i+1), g(i+2)
        c.curve_to(b[0]+(d[0]-a[0])/6, b[1]+(d[1]-a[1])/6, d[0]-(e[0]-b[0])/6, d[1]-(e[1]-b[1])/6, *d)
    if close: c.close_path()
def fill(c, col): c.set_source_rgba(*hx(col)) if isinstance(col, str) else c.set_source(col); c.fill()
def ln(c, p, col, w, a=1):
    c.new_path(); smooth(c, p, False); c.set_source_rgba(*hx(col, a)); c.set_line_width(w); c.set_line_cap(1); c.stroke()
def rad(x, y, r, *st):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for o, col, a in st: g.add_color_stop_rgba(o, *hx(col, a))
    return g
def lin(x0, y0, x1, y1, *st):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in st: g.add_color_stop_rgba(o, *hx(col))
    return g
def ell(c, x, y, rx, ry): c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.restore()
def flick(tq): return 1+.07*math.sin(tq*23)+.05*math.sin(tq*37+1)
def diya(c, x, y, s, tq):
    c.save(); c.translate(x, y); c.scale(s, s)
    def d():
        smooth(c, [(-95, -18), (0, -6), (95, -18), (60, 38), (0, 48), (-60, 38)]); fill(c, "#A8481F")
        ell(c, 0, -17, 88, 13); fill(c, "#E07A35"); ell(c, 0, -16, 72, 8); fill(c, "#4A1A0C")
    pc.cutout(c, d, edge=4, lift=(5, 8)); f = flick(tq); k = 6*math.sin(tq*19)
    for r, col in ((1, "#FF8A1F"), (.65, "#FFD34D"), (.33, "#FFFBE0")):
        smooth(c, [(k*r, -20-105*f*r), (24*r, -42*r-10), (0, -14), (-24*r, -42*r-10)]); fill(c, col)
    c.restore()
def light(c, x, y, r, tq, dark=.9):
    f = flick(tq); c.set_source(rad(x, y, 420*f, (0, "#FFB347", .34), (1, "#FF8A1A", 0))); c.paint()
    c.set_source(rad(x, y, r*f, (0, "#02040A", 0), (.42, "#02040A", .18), (.8, "#02040A", dark*.8), (1, "#02040A", dark))); c.paint()

SK = {"dada": "#A86C40", "maa": "#C98A58", "papa": "#B0703F", "golu": "#C4834F"}
WORRY = ("golu",)   # who has raised, frightened eyebrows
def person(c, x, y, s, who, sleep, tq, look=0, seed=0):
    c.save(); c.translate(x, y); c.scale(s, s); br = 3*math.sin(tq*1.8+seed)
    cloth = {"dada": "#D9CFB8", "maa": "#8E2F3C", "papa": "#3F6A7A", "golu": "#D9912B"}[who]; dk = {"dada": "#A2977F", "maa": "#5E1B28", "papa": "#27454F", "golu": "#9A5F17"}[who]
    def body():
        smooth(c, [(-135, -6), (-120, -62), (-82, -100), (-74, -185+br), (-30, -214+br), (30, -214+br), (74, -185+br), (82, -100), (120, -62), (135, -6), (0, 8)]); fill(c, lin(0, -210, 0, 10, (0, cloth), (1, dk)))
        ln(c, [(-108, -28), (-30, -52), (40, -26)], dk, 6); ln(c, [(108, -28), (40, -54), (-20, -30)], dk, 6)
        for q in (-1, 1): ln(c, [(q*70, -165+br), (q*88, -110), (q*36, -72)], dk, 7); ell(c, q*28, -70, 20, 16); fill(c, SK[who])
        c.rectangle(-18, -236+br, 36, 34); fill(c, SK[who])
    pc.cutout(c, body, edge=5, lift=(6, 9))
    c.translate(0, -222+br); c.rotate((.42 if seed % 2 else -.42)*sleep)
    if sleep: c.translate(0, 14)
    def head():
        if who == "maa": smooth(c, [(-70, 30), (-76, -60), (0, -146), (76, -60), (70, 30), (0, 44)]); fill(c, cloth)
        for q in (-1, 1): ell(c, q*55, -52, 11, 17); fill(c, SK[who])
        smooth(c, [(0, -122), (48, -98), (54, -48), (36, 0), (0, 18), (-36, 0), (-54, -48), (-48, -98)]); fill(c, SK[who])
        if who == "dada":
            smooth(c, [(-62, -80), (-54, -136), (0, -160), (54, -136), (62, -80), (0, -96)]); fill(c, "#C8452E")
            for q in (-1, 0, 1): ln(c, [(-52, -96-q*16), (0, -118-q*16), (52, -92-q*16)], "#8E2A1B", 5)
            smooth(c, [(-34, -22), (0, -30), (34, -22), (44, -8), (0, -14), (-44, -8)]); fill(c, "#EDEDED")
        else:
            smooth(c, [(-56, -58), (-52, -112), (0, -138), (52, -112), (56, -58), (34, -94), (0, -100), (-34, -94)]); fill(c, "#17131C")
            if who == "papa": smooth(c, [(-26, -20), (0, -27), (26, -20), (0, -14)]); fill(c, "#17131C")
            if who == "maa": ell(c, 0, -78, 6, 6); fill(c, "#C81E1E")
        for q in (-1, 1):
            if sleep: ln(c, [(q*22-13, -52), (q*22, -46), (q*22+13, -52)], "#24120C", 4)
            else:
                blink = (tq % 2.3) < .1; R_ = 17 if who == "golu" else 13
                if blink: ln(c, [(q*23-14, -52), (q*23, -48), (q*23+14, -52)], "#24120C", 5)
                else: ell(c, q*23, -54, R_, R_*1.05); fill(c, "#FFF8E8"); ell(c, q*23+look*7, -52, 7, 7); fill(c, "#140A08")
                ln(c, [(q*36, -78), (q*22, -84), (q*10, -86 if who in WORRY else -78)], "#17131C", 5)
        ln(c, [(0, -44), (5, -28), (-3, -25)], "#6E3F22", 4)
        if who == "golu" and not sleep: ell(c, 0, -7, 10, 7); fill(c, "#3A120E")
        elif who != "dada": ln(c, [(-13, -7), (0, -9), (13, -7)], "#5A2318", 4)
    pc.cutout(c, head, edge=5, lift=(5, 7)); c.restore()

def yard(c, tq):
    c.set_source(lin(0, 0, 0, 1100, (0, "#060B1C"), (1, "#1B3058"))); c.paint()
    for i in range(40): ell(c, (i*271) % 1080, (i*157) % 640, 2+i % 2, 2+i % 2); c.set_source_rgba(1, 1, .9, .35+.3*math.sin(tq*2+i)); c.fill()
    ell(c, 800, 300, 170, 170); c.set_source(rad(800, 300, 170, (.4, "#CFE0FF", .35), (1, "#CFE0FF", 0))); c.fill(); pc.disc(c, 800, 300, 78, "#E9EEF8")
    pc.torn_layer(c, 640, "#0E1A33", 5, amp=50)
    def house():
        c.rectangle(90, 600, 720, 620); fill(c, "#5C3B28"); c.move_to(30, 620); c.line_to(170, 450); c.line_to(740, 450); c.line_to(880, 620); c.close_path(); fill(c, "#3B2A22")
        for i in range(17): ln(c, [(180+i*34, 458), (70+i*48, 612)], "#241812", 5)
        c.rectangle(360, 740, 200, 480); fill(c, "#0A0608"); c.rectangle(340, 720, 240, 24); fill(c, "#2C1A12")
        for i in range(6): ell(c, 370+i*36, 762+10*math.sin(i*math.pi/5), 13, 13); fill(c, "#E58A1F" if i % 2 else "#C95B14")
        c.rectangle(160, 800, 110, 120); fill(c, "#120A0A"); c.rectangle(212, 800, 6, 120); fill(c, "#4A2E1E")
    pc.cutout(c, house, edge=6)
    def tulsi():
        c.rectangle(905, 960, 130, 180); fill(c, "#8A4B2C"); c.rectangle(890, 940, 160, 30); fill(c, "#A9603A")
        for i in range(12): ell(c, 970+48*math.sin(i*2.1), 890-(i % 5)*28, 26, 18); fill(c, "#24513A" if i % 2 else "#2F6A48")
    pc.cutout(c, tulsi, edge=5); pc.torn_layer(c, 1130, "#6B4630", 9, amp=14); pc.torn_layer(c, 1640, "#3E281D", 12, amp=20)

def body_side(c, br, tq):
    def cot():
        for x in (150, 905): c.rectangle(x, 1370, 30, 190); fill(c, "#4B2C1A")
        c.rectangle(120, 1385, 845, 34); fill(c, "#7A4A2A")
        for i in range(27): ln(c, [(132+i*31, 1388), (148+i*31, 1416)], "#C9A877", 5)
    pc.cutout(c, cot, edge=5); b = br*52
    P = [(140, 1398), (150, 1290), (182, 1228), (222, 1262), (262, 1318), (400, 1312), (520, 1290-b*.5), (640, 1258-b), (745, 1276-b*.7), (800, 1298), (830, 1246), (880, 1216), (930, 1252), (948, 1330), (956, 1398)]
    def sheet():
        smooth(c, P+[(960, 1470), (820, 1452), (690, 1478), (540, 1450), (400, 1476), (260, 1452), (134, 1470)]); fill(c, lin(0, 1200, 0, 1480, (0, "#F6F1E4"), (.5, "#CFC9BE"), (1, "#8D8A90")))
        for x in (300, 420, 560, 700, 790): ln(c, [(x, 1330-b*.4), (x-14, 1390), (x+10, 1450)], "#8D8A90", 6, .7)
        ln(c, [(560, 1300-b*.7), (650, 1290-b), (740, 1310-b*.6)], "#A8A4A2", 6, .8)
        for i in range(9): ell(c, 540+i*26, 1306-b*.75+14*math.sin(i*math.pi/8), 14, 13); fill(c, "#E58A1F" if i % 2 else "#D4551A")
    pc.cutout(c, sheet, edge=5)

def wide(c, tq, sleep=0, br=0, look=0):
    yard(c, tq); f = 1-.0
    person(c, 190, 1335, 1.25, "dada", sleep, tq, 1, 1); person(c, 425, 1325, 1.2, "maa", sleep, tq, .6, 2)
    person(c, 655, 1325, 1.25, "papa", sleep, tq, .4, 3); person(c, 880, 1330, .95, "golu", 0, tq, look, 4)
    body_side(c, br, tq); diya(c, 1010, 1610, .8, tq); diya(c, 80, 1620, .65, tq+3)

def feet(c, tq, tie, gap, hand):
    c.set_source(lin(0, 0, 0, H, (0, "#1A1420"), (1, "#4A2E20"))); c.paint(); pc.torn_layer(c, 1420, "#5B3A28", 4, amp=16)
    def sh():
        smooth(c, [(60, 260), (300, 170), (540, 240), (780, 170), (1020, 260), (1060, 800), (960, 1010), (760, 930), (540, 1000), (320, 930), (120, 1010), (20, 800)]); fill(c, lin(0, 170, 0, 1010, (0, "#77757F"), (1, "#EDE7DA")))
        for x in (200, 380, 540, 700, 880): ln(c, [(x, 330), (x+20*math.sin(x), 640), (x-12, 930)], "#8D8A90", 9, .7)
    pc.cutout(c, sh)
    for q in (-1, 1):
        c.save(); c.translate(540+q*140, 1430); c.rotate(q*gap*.34); c.scale(q*1.05, 1.05)
        def foot():
            smooth(c, [(-62, -10), (0, 26), (66, -14), (86, -190), (120, -400), (60, -490), (-60, -500), (-112, -420), (-84, -220)]); fill(c, lin(0, -500, 0, 30, (0, "#9C7B68"), (1, "#6A4C40")))
            for i, (x, y, r, k) in enumerate(((-84, -545, 48, 1.35), (-14, -556, 30, 1.3), (38, -535, 27, 1.25), (82, -500, 24, 1.2), (116, -458, 21, 1.15))):
                ell(c, x, y, r, r*k); fill(c, "#97766A"); ell(c, x, y-r*.9, r*.62, r*.38); fill(c, "#3B2F3A")
            for p in ([(-60, -400), (0, -380), (70, -410)], [(-50, -270), (10, -250), (60, -275)], [(-30, -120), (10, -60), (30, -10)]): ln(c, p, "#4A3028", 6, .7)
        pc.cutout(c, foot, edge=6); c.restore()
    if gap < .02:
        for i in range(int(math.ceil(tie*7))):
            y = 845+i*9; ln(c, [(415, y+6), (540, y+14+(i % 2)*5), (665, y+4)], "#C81E1E" if i % 3 else "#F08070", 7)
        if hand:
            x = 700+140*math.sin(tq*7)*(1 if tie < 1 else 0)+80; y = 870+40*math.cos(tq*7); ln(c, [(660, 875), ((660+x)/2, 890), (x, y)], "#C81E1E", 6)
            def h():
                smooth(c, [(x+40, y-60), (x+400, y+60), (x+420, y+260), (x+60, y+90)]); fill(c, "#D9CFB8")
                smooth(c, [(x-22, y-24), (x+30, y-58), (x+96, y-34), (x+104, y+50), (x+40, y+66), (x-14, y+30)]); fill(c, "#A86C40")
                for i in range(3): ln(c, [(x-8, y-14+i*22), (x+24, y-20+i*22), (x+46, y-10+i*22)], "#6E3F22", 5)
            pc.cutout(c, h, edge=5)
    else:
        k = 12*math.sin(tq*9)*math.exp(-gap)
        ln(c, [(330, 850), (380, 900+k), (350, 1010), (400, 1100+k)], "#C81E1E", 8); ln(c, [(740, 850), (700, 930-k), (740, 1040), (690, 1130-k)], "#C81E1E", 8)

def face(c, turn, op, smile, tq):
    """turn 1 = looking away to the left, 0 = straight at us"""
    def hair():
        smooth(c, [(0, -345), (190, -290), (285, -110), (300, 120), (250, 330), (-250, 330), (-300, 120), (-285, -110), (-190, -290)]); fill(c, "#B9BCC8")
        for i in range(-6, 7): ln(c, [(i*14, -335), (i*42, -160), (i*46, 200)], "#767B8E", 4, .7)
    pc.cutout(c, hair, edge=6); dx = -120*turn
    def f():
        smooth(c, [(0, -270), (150, -215), (218, -60), (200, 110), (120, 250), (0, 318), (-120, 250), (-200, 110), (-218, -60), (-150, -215)]); fill(c, rad(150, 200, 620, (0, "#D99A62", 1), (.45, "#96694E", 1), (1, "#4A3A40", 1)))
        c.save(); smooth(c, [(0, -270), (150, -215), (218, -60), (200, 110), (120, 250), (0, 318), (-120, 250), (-200, 110), (-218, -60), (-150, -215)]); c.clip(); c.translate(dx, 0); c.scale(1-.28*turn, 1)
        for i in range(4): ln(c, [(-120+i*8, -175+i*27), (0, -192+i*27), (120-i*8, -175+i*27)], "#3A1D14", 6, .75)
        for q in (-1, 1):
            ell(c, q*92, -38, 80, 66); c.set_source(rad(q*92, -38, 80, (.3, "#1C0D10", .95), (1, "#1C0D10", 0))); c.fill()
            if op < .05: ln(c, [(q*92-50, -36), (q*92, -20), (q*92+50, -36)], "#1C0D0A", 9)
            else:
                smooth(c, [(q*92-54, -38), (q*92, -38-46*op), (q*92+54, -38), (q*92, -38+40*op)]); fill(c, "#FFF3D6")
                ell(c, q*92-24*turn, -39, 10, 10); fill(c, "#050203")
                for a, b in ((-46, -20), (46, 24)): ln(c, [(q*92+a, -38), (q*92+(a+b)/2, -44), (q*92+b, -36)], "#B3261A", 3)
            ln(c, [(q*42, -92), (q*96, -112), (q*160, -128)], "#D9D9DE", 13)
            for k in (0, 1): ln(c, [(q*52, 30+k*22), (q*95, 46+k*22), (q*142, 24+k*22)], "#3A1D14", 6, .75)
            ln(c, [(q*48, 92), (q*110, 130), (q*(118+22*smile), 215)], "#3A1D14", 7, .8)
        smooth(c, [(0, -60), (22, 40), (40, 88), (0, 104), (-40, 88), (-22, 40)]); c.set_source_rgba(*hx("#6B4030", .75)); c.fill()
        for q in (-1, 1): ell(c, q*19, 90, 11, 8); fill(c, "#120707")
        w, u = 74+84*smile, 58*smile
        smooth(c, [(-w, 168-u), (0, 172+u*.25), (w, 168-u), (w*.6, 190+u*.8), (0, 192+u*1.25), (-w*.6, 190+u*.8)]); fill(c, "#160505")
        if smile > .3:
            for x, y, h in ((-80, 156, 30), (-42, 174, 34), (4, 178, 26), (50, 172, 36), (92, 150, 26)): c.rectangle(x*w/158-13, y-(1-smile)*-6, 27, h*smile); fill(c, "#E3CF9C")
        ln(c, [(-w, 168-u), (0, 172+u*.25), (w, 168-u)], "#4A1A14", 8); c.restore()
    pc.cutout(c, f, edge=0, lift=(4, 8))

def head_shot(c, tq, slide=0, turn=1, op=1, smile=0, suck=0):
    c.set_source(lin(0, 0, 0, H, (0, "#2A1B1A"), (1, "#5B3A28"))); c.paint()
    for i in range(14): ln(c, [(-40, 90+i*145), (540, 60+i*145+20*math.sin(i)), (1120, 100+i*145)], "#C9A877", 16, .16)
    def pil(): smooth(c, [(110, 420), (540, 350), (970, 420), (1010, 850), (940, 1180), (540, 1240), (140, 1180), (70, 850)]); fill(c, lin(0, 350, 0, 1240, (0, "#7A2B35"), (1, "#4C1620")))
    pc.cutout(c, pil)
    c.save(); c.translate(540-26*turn, 830); c.rotate(-.13*turn); c.scale(1.22, 1.22); face(c, turn, op, smile, tq); c.restore()
    top = 360+slide*860; r = 1-slide
    def sheet():
        k = 60*math.sin(slide*math.pi)
        A = [(540, 372), (735, 425), (850, 580), (880, 800), (870, 1010), (930, 1180), (1120, 1300)]
        B = [(540, 1220), (780, 1240), (900, 1270), (1010, 1310), (1180, 1370), (1190, 1500), (1200, 1700)]
        q = [(a[0]+(b[0]-a[0])*slide, a[1]+(b[1]-a[1])*slide+k*.3) for a, b in zip(A, B)]
        smooth(c, q+[(1200, 2300), (-120, 2300)]+[(1080-x, y) for x, y in q[:0:-1]]); fill(c, lin(0, top, 0, 1900, (0, "#DDD7CB"), (.4, "#F6F1E4"), (1, "#A9A5A6")))
        if slide < .02:
            for x, y, rx, ry, a in ((440, 780, 100, 62, .5), (640, 780, 100, 62, .5), (540, 1030, 105, 34+22*suck, .42+.3*suck)):
                c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.set_source(rad(0, 0, 1, (0, "#3A3444", a), (1, "#3A3444", 0))); c.fill(); c.restore()
            ln(c, [(520, 740), (508, 880), (500, 935), (540, 955)], "#8D8A90", 12, .7)
            for q in (-1, 1): ln(c, [(540+q*250, 1000), (540+q*225, 1120), (540+q*290, 1230)], "#8D8A90", 11, .6); ln(c, [(540+q*150, 1165), (540+q*70, 1215), (540, 1222)], "#A8A4A2", 9, .6)
        else:
            for i in range(4): ln(c, [(300-i*14, top+125+i*46), (540, top+55+i*50+10*math.sin(tq*8+i)*(slide < 1)), (780+i*14, top+125+i*46)], "#9A969A", 9, .7)
        for x in (150, 330, 760, 930): ln(c, [(x, max(top+300, 1250)), (x+22, 1560), (x-10, 1900)], "#9A969A", 9, .6)
        for i in range(17):
            u = i/16; ell(c, 120+840*u, max(1330, top+240)+190*math.sin(u*math.pi), 40, 37); fill(c, "#E58A1F" if i % 2 else "#D4551A"); ell(c, 120+840*u, max(1330, top+240)+190*math.sin(u*math.pi), 17, 16); fill(c, "#F7B23C")
    pc.cutout(c, sheet); diya(c, 930, 520, 1.15, tq)

def label(c, t, a, words, y, red=(), size=72):
    if t > a: pc.label(c, 540, y, words, cl((pc.step(t)-a)/.3), red=red, size=size)
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); tq = pc.step(t); c.save()
    lx, ly, lr, dk = 540, 1300, 1250, .92
    if t < T["B"]:
        u = t/T["B"]; pc.cam(c, 540, 850, 1.12+.16*u, 0); head_shot(c, tq); lx, ly, lr = 800, 620, 1150
    elif t < T["B2"]:
        u = (t-T["B"])/(T["B2"]-T["B"]); pc.cam(c, 540, 1250, 1.02+.12*u, 0); wide(c, tq, look=-.6)
    elif t < T["C"]:
        u = (t-T["B2"])/(T["C"]-T["B2"]); pc.cam(c, 540, 950, 1.05+.12*u, 0); feet(c, tq, cl(u*1.35), 0, True); lx, ly, lr = 620, 1050, 1150
    elif t < T["D"]:
        m = T["C"]+(T["D"]-T["C"])*.6
        if t < m: u = (t-T["C"])/(m-T["C"]); pc.cam(c, 540, 1250, 1.0+.1*u, 0); wide(c, tq, 1, look=0)
        else: u = (t-m)/(T["D"]-m); pc.cam(c, 880, 1080, 2.5+.35*u, 1, 540, 900); wide(c, tq, 1, look=(-1 if int(tq*1.6) % 2 else .8)); lx, ly, lr = 640, 1000, 1200
    elif t < T["E"]:
        x, y = pc.shake(tq, T["snap"], 26); c.translate(x, y); q = t-T["snap"]; pc.cam(c, 540, 900, 1.25+.12*cl((t-T["D"])/1.1), 0)
        if -.5 < q < 0: c.translate(3*math.sin(t*90), 0)
        feet(c, tq, 1, ease(q/.16) if q > 0 else 0, False); lx, ly, lr = 540, 950, 1050
    elif t < T["F"]:
        u = (t-T["E"])/(T["F"]-T["E"]); pc.cam(c, 680, 1290, 1.1+.75*u, .8*u, 540, 960); wide(c, tq, 1, .5-.5*math.cos(2*math.pi*(tq-T["E"])/2), look=-1); lx, ly, lr = 640, 1060, 1150-150*u
    else:
        q = t-T["turn"]; sl = cl((tq-T["slide"])/1.1); sl = sl*sl*(3-2*sl); x, y = pc.shake(tq, T["turn"], 34, 4); c.translate(x, y)
        z = 1.05+.05*cl((t-T["F"])/3) + (.2+.32*cl(q/(T["end"]-T["turn"])) if q > 0 else 0); pc.cam(c, 540, 830, z, .5 if q > 0 else 0)
        head_shot(c, tq, sl, 0 if q > 0 else 1, 1, ease((q-.45)/1.3) if q > 0 else 0, .5+.5*math.sin(tq*3)); lx, ly, lr = (640, 760, 1200) if q < 0 else (600, 860, 860); dk = .92 if q < 0 else .98
    c.restore(); light(c, lx, ly, lr, tq, dk)
    if .0 <= t < T["B"]: label(c, t, -.4, ["DADI KI", "AAKHRI RAAT"], 300, ("AAKHRI RAAT",), 84)
    if T["C"] < t < T["C"]+(T["D"]-T["C"])*.6: label(c, t, T["C"]+.1, ["RAAT", "10 BAJE"], 330, ("10 BAJE",), 88)
    pc.grain(c, .8); return s
