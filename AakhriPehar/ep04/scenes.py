"""Part 4, 1 baje: Dadi eats raw meat on the kitchen floor. Her head turns right round."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from kit import *
R, T = start("04")
STILLS = [.8, 3, T["B"]+1.5, T["C"]+1, T["03e"]-.2, T["D"]+1.2, T["04e"]-.2, T["E"]+2, T["F"]+.3, T["07"]+.8, T["G"]+.4, T["turn"]+.35, T["turn"]+1, T["08e"], T["H"]+.05, T["09"]+.8, T["end"]-.1]
EAT = ((-212, -560), (-60, -640), (212, -545), (60, -640))
def chew(tq): return 9*abs(math.sin(tq*7))
def jhaanki(c, tq, u):
    """Maa and Golu in the doorway, looking in."""
    c.set_source(lin(0, 0, 0, H, (0, "#3B2A22"), (1, "#5C3B28"))); c.paint()
    def d(): c.rectangle(560, 330, 460, 1400); fill(c, "#2C1A12"); c.rectangle(590, 365, 400, 1365); fill(c, "#160A08")
    pc.cutout(c, d); f = flick(tq); c.save(); c.rectangle(590, 365, 400, 1365); c.clip(); c.set_source(rad(790, 1300, 700*f, (0, "#FF8A1F", .6), (1, "#FF6A1F", 0))); c.paint()
    k = chew(tq)
    silh(c, lambda: baithi(c, 800, 1590, .72, tq, back=True, J=EAT, lean=.012*k/3), (.03, .01, .01), .96); c.restore()
    pc.torn_layer(c, 1700, "#4A3022", 12, amp=12)
def frame(t):
    s, c, tq = new(t); pr = lambda a, b: cl((t-T[a])/(T[b]-T[a])); lx, ly, lr, dk = 540, 1150, 1500, .85; k = chew(tq)
    def peeche(x=470, y=1610, sc=1.42, look=True): baithi(c, x, y+(k if t < T["stop"] else 0), sc, tq if t < T["stop"] else T["stop"], back=True, J=EAT, lean=.012*k/3 if t < T["stop"] else 0)
    if t < T["B"]:                                            # the sound: a shadow behind the lit door
        u = t/T["B"]; pc.cam(c, 760, 1150, 1+.18*u, .4); jhaanki(c, tq, u); golu(c, 300, 1720, 1.55, tq, (1, 0), .4, sh=.5); lx, ly, lr = 660, 1150, 1350
    elif t < T["C"]:
        u = pr("B", "C"); pc.cam(c, 540, 1100, 1+.06*u, 0); yard(c, tq); dark(c, .25); pc.torn_layer(c, 1560, "#4A3022", 12, amp=14); talk = t > T["B"]+(T["C"]-T["B"])*.45
        maa(c, 380, 1690, 1.15, tq, "calm" if talk else "sleep", look=(.9, .3), talk=talk); golu(c, 760, 1700, 1.45, tq, (-1, -.5), .3+.4*abs(math.sin(tq*9))*(not talk), J=((-130, -270), (-176+6*math.sin(tq*14), -310), (98, -236), (88, -150)))
    elif t < T["D"]:                                          # the shadow on the wall
        u = pr("C", "D"); pc.cam(c, 540, 1000, 1+.1*u, 0); rasoi(c, tq); c.save(); c.translate(0, 0)
        silh(c, lambda: baithi(c, 420, 1500+k, 1.75+.12*u, tq, back=True, J=EAT, lean=.012*k/3), (.02, .01, .02), .8); c.restore()
        maa(c, 250, 2010, 1.0, tq, "dar", look=(.6, -.5)); golu(c, 720, 1950, 1.25, tq, (-.3, -1), .5, sh=.6); lx, ly, lr = 560, 1000, 1500
    elif t < T["E"]:                                          # from behind
        u = pr("D", "E"); pc.cam(c, 480, 1200, 1+.22*ease(u), .4); rasoi(c, tq); peeche()
        for i, (x, y, q, r) in enumerate(((800, 1650, .8, .3), (170, 1660, .7, -.4), (640, 1745, .6, 2.5))): maans(c, x, y, q, r)
        lx, ly, lr = 640, 1250, 1350
    elif t < T["F"]:                                          # how she was when alive, then the lump in her hands
        u = pr("E", "F"); pc.cam(c, 540, 1000, 1+.1*u, 0); rasoi(c, tq)
        J = ((-150, -560), (-70, -640-k), (150, -560), (70, -640-k)); baithi(c, 520, 1640, 1.42, tq, J=J, turn=-.4, smile=.35+.3*abs(math.sin(tq*7)), mid=lambda: maans(c, 520, 1640+(430-625-k)*1.42, 1.05, .1*math.sin(tq*7)))
        for x, y, q, r in ((860, 1690, .8, .3), (150, 1700, .7, -.4)): maans(c, x, y, q, r)
        c.set_source_rgba(.02, .01, .03, .25); c.paint(); lx, ly, lr = 620, 1200, 1300
    elif t < T["G"]:                                          # Amma? the chewing stops
        u = pr("F", "G"); q = t-T["stop"]; pc.cam(c, 540, 1100, 1.0+(.0 if q < 0 else .12*u), 0); rasoi(c, tq); peeche(620, 1560, 1.12)
        maa(c, 250, 2080, 1.25, tq, "dar", look=(.9, -.2), talk=T["06"] < t < T["06e"], shiver=q > 0); golu(c, 900, 1990, 1.25, tq, (-.8, -.4), .3, sh=q > 0); lx, ly, lr = 600, 1200, 1350
    elif t < T["H"]:                                          # the head turns
        q = cl((tq-T["turn"])/1.5); pc.cam(c, 540, 1000, 1.05+.35*ease(q), .3); rasoi(c, tq); st = math.floor(q*6)/6
        def d():
            face = st > .3; f0, h0 = P._dadi_face, P._hair
            P._dadi_face, P._hair = (lambda c, *a: (peeth(c), f0(c, *a)), h0) if face else ((lambda *a: None), back_hair)
            try: baithi(c, 520, 1640, 1.42, T["stop"], turn=(1-st)*1.7 if face else 0, smile=.1+.75*cl((q-.75)/.25), J=((-200, -530), (-150, -400), (200, -530), (150, -400)))
            finally: P._dadi_face, P._hair = f0, h0
        d()
        lx, ly, lr = 600, 1050, 1250; dk = .9
    else:
        q = tq-T["H"]; u = pr("H", "end"); v = ease(q/.2); x, y = pc.shake(tq, T["H"], 36, 4); c.translate(x, y); pc.cam(c, 540, 950, 1+.25*u, .5); rasoi(c, tq); dark(c, .35)
        dadi(c, 560, 1650+160*v, 1.1+.42*v, tq, .1, .55+.4*u+.05*math.sin(tq*9), J=((-150, -520), (-210, -330), (150, -540), (80, -500)), lean=.03*math.sin(tq*2)); X, Y, z = 560, 1650+160*v, 1.1+.42*v
        maans(c, X+70*z, Y-420*z, 1.35, -.3+.1*math.sin(tq*5)); claw(c, X+80*z, Y-505*z, 1.0, .1); lx, ly, lr, dk = 560, 820, 1250, .93
    c.restore(); light(c, lx, ly, lr, tq, dk)
    if t < T["B"]: label(c, t, -.4, ["DADI KI AAKHRI RAAT", "PART 4"], 250, ("PART 4",), 76)
    if T["B"] < t < T["C"]: label(c, t, T["B"]+.1, ["RAAT", "1 BAJE"], 250, ("1 BAJE",), 88)
    pc.grain(c, .8); return s
