"""Shared sets, props and helpers for Parts 3 on. `from kit import *` in epNN/scenes.py."""
import sys, json, pathlib, math
A = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(A), str(A/"ep01"), str(A/"ep02")]
import patra as P
from draw import *
from patra import cut, REST, m, form, tube, soft, stroke, hexc, rgba, line, circle, DEAD
NIGHT = (.01, .015, .04)
def start(ep):
    R = A/f"ep{ep}"; return R, json.load(open(R/"timing.json"))
def new(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.save(); P.papa_pale(0); return s, c, pc.step(t)
def dark(c, a): c.set_source_rgba(*NIGHT, a); c.paint()
def silh(c, fn, col=(.01, .01, .03), a=.85):
    """fn() as one flat shadow"""
    c.push_group(); fn(); g = c.pop_group(); c.set_source_rgba(*col, a); c.mask(g)
def veil(c, x, y, r, a):
    c.set_source(rad(x, y, r, (0, "#04060E", a), (.7, "#04060E", a*.9), (1, "#04060E", 0))); c.paint()
# --- cast shortcuts: feet at (x, y)
def golu(c, x, y, s, tq, look=(0, 0), mouth=.4, sh=0., rot=0., **k):
    cut(c, lambda: P.golu(c, x, y, s, tq, k.pop("mood", "dar"), look, mouth, shiver=sh, **k), x, y, tq, 4, h=520, w=230, s=s)
def aadmi(c, who, x, y, s, tq, mood="calm", edge=6, **k): cut(c, lambda: P.aadmi(c, x, y, s, tq, who, mood, **k), x, y, tq, 3 if who == "papa_ap" else 1, s=s, edge=edge)
def maa(c, x, y, s, tq, mood="calm", **k): cut(c, lambda: P.maa(c, x, y, s, tq, mood, **k), x, y, tq, 2, s=s)
def dadi(c, x, y, s, tq, turn=0., smile=.6, edge=5, w=420, **k): cut(c, lambda: P.dadi(c, x, y, s, tq, turn, smile, **k), x, y, tq, 7, s=s, w=w, edge=edge, h=1150)
def claw(c, x, y, s, rot=0.): pc.cutout(c, lambda: P.claw(c, x, y, s, rot), edge=5, bbox=(x-190*s, y-190*s, 380*s, 380*s))
_face, _hair = P._dadi_face, P._hair
def back_hair(c, t, back):
    """Her head seen from behind: nothing but hair."""
    if back: return _hair(c, t, True)
    peeth(c); w1, w2 = hexc("#E4E4EC"), hexc("#7E8294"); sw = 7*math.sin(t*1.7)
    tips = [(74+sw, 150), (52, 118), (44+sw, 214), (24, 150), (8+sw, 250), (-10, 160), (-30+sw, 226), (-46, 128), (-78+sw, 170)]
    form(c, [(0, -86), (40, -76), (60, -34), (56, 24), (64, 90)]+tips+[(-66, 90), (-55, 24), (-61, -34), (-42, -76)], w1, hexc("#3E4056"), (-40, -80), (50, 230), k=.1, w=1.3)
    for k in range(-9, 10): c.move_to(k*.8+3, -82); c.curve_to(k*6.4, -60, k*6.6+3*math.sin(k*3), 20, k*7+sw*.7+7*math.sin(k*2.7), 110+44*math.sin(k*1.7)); stroke(c, (1, 1, 1) if k % 3 == 0 else hexc("#5A5E72"), 2.2, .6)
    for a, b in ((-1, 26), (1, 40)): c.move_to(a*50, -50); c.curve_to(a*82, -20, a*70, 40, a*(80+b*.3)+sw, 70+b); stroke(c, w1, 3, .8)
def peeth(c):
    """Bent back under the sheet, drawn just before the head (head frame: neck at 0, 1.18 scale)."""
    q = lambda *p: [(x/1.18, (y+790)/1.18) for x, y in p]; L, B, Dk = P.KAFAN
    form(c, q((-34, -728), (0, -738), (34, -728), (80, -706), (94, -668), (76, -560), (72, -440), (-72, -440), (-76, -560), (-94, -668), (-80, -706)), m.mix(B, L, .6), m.mix(B, Dk, .7), (-70, 60), (70, 280), k=.12, w=1.3)
    for i in range(6): y = (-690+i*46+790)/1.18; soft(c, 3, y+5, 15, 13, Dk, .9); soft(c, -2, y, 9, 7, (1, 1, 1), .75)
    for d in (-1, 1): c.move_to(d*20, 100); c.curve_to(d*46, 110, d*50, 160, d*34, 186); stroke(c, Dk, 6, .5)
def from_back(fn):
    P._dadi_face, P._hair = (lambda *a: None), back_hair
    try: fn()
    finally: P._dadi_face, P._hair = _face, _hair
def hang_hair(c, t, back):
    """She hangs head down, so the hair falls past the top of her head (up, in her own frame)."""
    sw = 10*math.sin(t*1.9); w1, w2 = hexc("#F0F0F4"), hexc("#7E8294")
    c.save(); c.scale(1, .62)
    if back:
        form(c, [(-60, 50), (-72, -20), (-84, -160), (-70+sw, -330), (-44+sw, -430), (-20+sw, -350), (0+sw, -460), (24+sw, -360), (50+sw, -440), (74+sw, -320), (84, -160), (72, -20), (60, 50)], w2, hexc("#34364A"), (0, 0), (0, -420), w=1.2)
        for k in range(-8, 9): c.move_to(k*7, 20); c.curve_to(k*9, -100, k*9, -200, k*8+sw+5*math.sin(k*2.1), -330-50*math.sin(k*1.7)); stroke(c, w1 if k % 2 else hexc("#5A5E72"), 2.4, .65)
    else:
        for d in (-1, 1):
            form(c, [(d*47, 20), (d*52, -10), (d*48, -60), (d*56, -170), (d*44+sw, -260), (d*22+sw, -190), (d*6, -78), (d*30, -50)], w1, w2, (0, -20), (0, -250), w=1.1)
            for k in range(4): c.move_to(d*(46-7*k), -22-8*k); c.curve_to(d*(46-6*k), -90, d*(46-7*k), -150, d*(44-8*k)+sw*.7, -215); stroke(c, hexc("#6E7286") if k % 2 else (1, 1, 1), 1.5, .6)
    c.restore()
HANG = ((-120, -800), (-104, -985), (120, -800), (104, -985))
def dadi_ulti(c, x, y, s, tq, smile=.7, J=HANG, edge=5, turn=0., rot=0.):
    """Hanging by the feet from (x, y)."""
    def d():
        P._hair = hang_hair
        try: c.save(); c.translate(x, y); c.rotate(math.pi+rot); c.translate(-x, -y); P.dadi(c, x, y, s, tq, turn, smile, J); c.restore()
        finally: P._hair = _hair
    pc.piece(c, d, x, y, tq, seed=7, sway=.02, edge=edge, bbox=(x-420*s, y-80*s, 840*s, 1400*s))
def lalten(c, x, y, s, tq):
    c.save(); c.translate(x, y); c.scale(s, s)
    def d():
        c.new_path(); c.arc(0, 26, 30, math.pi, 0); stroke(c, hexc("#5A5E68"), 6); c.rectangle(-26, 24, 52, 14); fill(c, "#7A3A22"); c.rectangle(-22, 38, 44, 70); fill(c, "#FFD98A"); c.rectangle(-34, 106, 68, 22); fill(c, "#7A3A22")
        for q in (-1, 1): ln(c, [(q*24, 38), (q*30, 72), (q*24, 106)], "#4A2214", 5)
    pc.cutout(c, d, edge=4, lift=(4, 6)); f = flick(tq); smooth(c, [(-9, 100), (0, 58*f), (9, 100)]); fill(c, "#FF8A1F"); c.set_source(rad(0, 76, 260*f, (0, "#FFC860", .5), (1, "#FF8A1A", 0))); c.arc(0, 76, 260*f, 0, 7); c.fill(); c.restore()
def raat(c, tq, moon=(800, 300, 78)):
    x, y, r = moon; c.set_source(lin(0, 0, 0, 1500, (0, "#060B1C"), (1, "#1B3058"))); c.paint()
    for i in range(60): ell(c, (i*271) % 1080, (i*157) % 1100, 2+i % 2, 2+i % 2); c.set_source_rgba(1, 1, .9, .35+.3*math.sin(tq*2+i)); c.fill()
    ell(c, x, y, r*2.3, r*2.3); c.set_source(rad(x, y, r*2.3, (.4, "#CFE0FF", .35), (1, "#CFE0FF", 0))); c.fill(); pc.disc(c, x, y, r, "#E9EEF8")
def khaprail(c, y, slope=0):
    """Clay tile roof filling everything below y."""
    def d():
        c.move_to(-200, y+slope); c.line_to(1280, y-slope); c.line_to(1280, 2300); c.line_to(-200, 2300); c.close_path(); fill(c, lin(0, y, 0, 1920, (0, "#7A4630"), (1, "#2E1A14")))
        for j in range(14):
            for i in range(-2, 16): xx = i*92+(46 if j % 2 else 0); yy = y+j*78+30; c.new_path(); c.arc(xx, yy, 44, 0, math.pi); c.set_source_rgba(.12, .05, .03, .55); c.set_line_width(6); c.stroke()
    pc.cutout(c, d, edge=6)
def rasoi(c, tq, glow=1.):
    c.set_source(lin(0, 0, 0, H, (0, "#241814"), (.7, "#5C3B28"), (1, "#3E281D"))); c.paint()
    for i in range(9): ln(c, [(-20, 150+i*160), (540, 135+i*160+12*math.sin(i)), (1100, 155+i*160)], "#2C1A12", 7, .25)
    def shelf():
        c.rectangle(90, 560, 420, 22); fill(c, "#3B2214")
        for i, (x, r, col) in enumerate(((150, 44, "#A8743A"), (255, 52, "#8C8F98"), (365, 46, "#A9603A"), (455, 36, "#8C8F98"))): smooth(c, [(x-r*.6, 562-r*1.6), (x+r*.6, 562-r*1.6), (x+r, 562-r*.8), (x+r*.6, 560), (x-r*.6, 560), (x-r, 562-r*.8)]); fill(c, col); c.rectangle(x-r*.7, 556-r*1.8, r*1.4, 12); fill(c, "#3B2A22")
    pc.cutout(c, shelf, edge=5)
    pc.torn_layer(c, 1440, "#4A3022", 12, amp=12)
    def ch():
        smooth(c, [(720, 1450), (735, 1290), (860, 1262), (985, 1290), (1010, 1450), (865, 1470)]); fill(c, "#8A4B2C"); ell(c, 865, 1405, 66, 48); fill(c, "#1A0806"); ell(c, 865, 1272, 84, 18); fill(c, "#3A1D14")
        smooth(c, [(790, 1262), (775, 1190), (865, 1165), (955, 1190), (940, 1262), (865, 1276)]); fill(c, "#2A2A30")
    pc.cutout(c, ch, edge=5); f = flick(tq)
    for r, col in ((1, "#FF6A1F"), (.6, "#FFD34D")): smooth(c, [(865+6*math.sin(tq*17), 1420-86*f*r*glow), (865+38*r, 1400), (865, 1432), (865-38*r, 1400)]); fill(c, col)
def maans(c, x, y, s, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def d():
        ln(c, [(-20, 0), (60, 6), (128, 0)], "#EADFC4", 22); ell(c, 132, -12, 14, 14); fill(c, "#EADFC4"); ell(c, 132, 12, 14, 14); fill(c, "#EADFC4")
        smooth(c, [(-96, -10), (-60, -54), (10, -50), (52, -14), (48, 26), (0, 54), (-66, 46)]); fill(c, lin(0, -54, 0, 54, (0, "#B8323A"), (1, "#5A0E18")))
        ln(c, [(-60, -22), (-20, -32), (20, -20)], "#E8909A", 6, .8); ln(c, [(-50, 14), (-10, 6), (30, 14)], "#E8909A", 5, .6)
    pc.cutout(c, d, edge=4, lift=(4, 6)); c.restore()
def baithi(c, x, y, s, tq, back=False, turn=0., smile=.6, J=None, mid=None, h=430, lean=0., claws=(1, 1)):
    """Dadi squatting on the floor at (x, y): the torn sheet pooled round her folded legs."""
    J = J or ((-150, -560), (-60, -660), (150, -560), (60, -660))
    def d():
        c.save(); c.translate(x, y); c.rotate(lean); c.translate(-x, -y); c.save(); c.rectangle(x-600*s, y-900*s, 1200*s, 890*s); c.clip()
        fn = lambda: P.dadi(c, x, y+h*s, s, tq, turn, smile, J, claws); from_back(fn) if back else fn(); c.restore()
        L, B, Dk = P.KAFAN; c.translate(x, y); c.scale(s, s)
        form(c, [(-74, -128), (70, -132), (140, -112), (196, -52), (238, 4), (190, 2), (168, 26), (110, 8), (60, 28), (0, 10), (-48, 30), (-110, 8), (-160, 28), (-196, 4), (-246, 12), (-200, -56), (-146, -108)], m.mix(B, L, .4), Dk, (-120, -180), (160, 20), k=.14, w=1.8,
             inside=lambda: [(c.move_to(q*16, -128), c.curve_to(q*30+6*math.sin(q*2), -96, q*46, -50, q*50+8*math.sin(q*3), 14), stroke(c, Dk, 6, .45)) for q in range(-4, 5)])
        c.restore()
        if mid: mid()
    pc.piece(c, d, x, y, tq, seed=7, sway=.004, edge=5, bbox=(x-420*s, y-720*s, 840*s, 780*s))
def aag(c, x, y, s, tq, n=7, w=300):
    """Pyre flames, base centre (x, y)."""
    for r, col, a in ((1, "#D8380F", .85), (.74, "#FF8A1F", .9), (.46, "#FFD34D", .95), (.22, "#FFFBE0", .95)):
        for i in range(n):
            u = (i+.5)/n*2-1; h = (330-170*abs(u))*r*(1+.22*math.sin(tq*11+i*2.3+r)); b = w*.27*r**.6; X = u*w; k = 26*math.sin(tq*7+i*1.7)
            c.save(); c.translate(x, y); c.scale(s, s); smooth(c, [(X-b, -6), (X-b*.72, -h*.42), (X+k, -h), (X+b*.72, -h*.42), (X+b, -6), (X, 14)]); c.set_source_rgba(*hx(col, a)); c.fill(); c.restore()
def chita(c, x, y, s, tq, body=True, fire=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    def logs():
        for j in range(3):
            for i in range(4-j % 2): X = -290+i*190+(90 if j % 2 else 0); ln(c, [(X-60, -30-j*52), (X+60, -34-j*52), (X+175, -28-j*52)], "#4B2C1A" if (i+j) % 2 else "#6A4024", 44); ell(c, X+182, -28-j*52, 17, 22); fill(c, "#C9A070")
        for q in (-1, 1): ln(c, [(q*350, 10), (q*338, -120), (q*344, -250)], "#3B2214", 26)
    pc.cutout(c, logs, edge=5)
    if body: pc.cutout(c, lambda: (smooth(c, [(-330, -150), (-320, -240), (-270, -262), (-210, -210), (0, -232), (200, -205), (290, -232), (330, -160), (200, -140), (-200, -140)]), fill(c, lin(0, -260, 0, -140, (0, "#F6F1E4"), (1, "#8D8A90")))), edge=4)
    c.restore()
    if fire: aag(c, x, y-120*s, s*fire, tq)
def shamshan(c, tq):
    c.set_source(lin(0, 0, 0, 1400, (0, "#070A1A"), (.6, "#1E2A4E"), (1, "#5A3A4A"))); c.paint()
    for i in range(40): ell(c, (i*271) % 1080, (i*157) % 700, 2+i % 2, 2+i % 2); c.set_source_rgba(1, 1, .9, .3+.25*math.sin(tq*2+i)); c.fill()
    pc.torn_layer(c, 880, "#141B33", 5, amp=46)
    def tree():
        for a, w in (([(150, 1200), (165, 900), (130, 600), (170, 330)], 46), ([(150, 780), (60, 640), (20, 480)], 22), ([(145, 660), (270, 540), (320, 400)], 24), ([(290, 500), (380, 450), (420, 380)], 12), ([(160, 430), (90, 340), (80, 250)], 14)): ln(c, a, "#0C0A14", w)
    pc.cutout(c, tree, edge=4)
    pc.torn_layer(c, 1080, "#27406A", 6, amp=6); [ln(c, [(x, 1120+i*24), (x+90, 1116+i*24), (x+190, 1121+i*24)], "#8FB2E0", 4, .35) for i, x in enumerate((640, 780, 700, 860))]
    pc.torn_layer(c, 1200, "#4A3527", 9, amp=16); pc.torn_layer(c, 1640, "#2E2018", 12, amp=18)
def khaat_upar(c, tq):
    """Cot seen from straight above."""
    def d():
        c.rectangle(110, 300, 860, 1420); fill(c, "#7A4A2A"); c.rectangle(150, 340, 780, 1340); fill(c, "#8F6B48")
        for i in range(27): ln(c, [(150, 350+i*50), (540, 352+i*50), (930, 350+i*50)], "#C9A877", 16, .8)
        for i in range(16): ln(c, [(165+i*50, 340), (167+i*50, 1000), (165+i*50, 1680)], "#A8865A", 12, .7)
    c.set_source(lin(0, 0, 0, H, (0, "#2A1B1A"), (1, "#3E281D"))); c.paint(); pc.cutout(c, d)
    pc.cutout(c, lambda: (smooth(c, [(210, 400), (540, 380), (870, 400), (890, 520), (870, 640), (540, 655), (210, 640), (190, 520)]), fill(c, lin(0, 380, 0, 650, (0, "#7A2B35"), (1, "#4C1620")))))
def khaat_neeche(c, tq, y=640, sag=0.):
    """We are under the cot: its webbing above, legs either side, floor below."""
    def d():
        c.rectangle(-60, y-80, 1200, 80); fill(c, "#6A4024")
        for i in range(24): ln(c, [(-40+i*50, y-84), (-24+i*50, y-40), (-10+i*50, y+6)], "#C9A877", 11)
        for x in (30, 985): c.rectangle(x, y-60, 64, 1100); fill(c, lin(x, 0, x+64, 0, (0, "#7A4A2A"), (1, "#3B2214")))
    pc.cutout(c, d, edge=5)
def lait(c, fn, x, y, side=1):
    """Turn a standing figure on its side; feet go to (x, y), head to screen right (side=1)."""
    c.save(); c.translate(x, y); c.rotate(math.pi/2*side); fn(); c.restore()
