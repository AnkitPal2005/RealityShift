"""Part 7, 4 baje: the pyre is lit. Maa screams from inside it. Maa is also holding Golu's hand."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from kit import *
R, T = start("07")
STILLS = [.4, 1.5, 3, T["B"]+.5, T["02e"]-.2, T["C"]+1.5, T["D"]+1, T["E"]+1, T["05e"]-.2, T["F"]+.4, T["F"]+1.6, T["G"]+1.5, T["H"]+.5, T["08e"], T["I"]+.4, T["09"]+1, T["J"]+.03, T["J"]+.3, T["K"]+.4, T["10e"], T["L"]+.6, T["11e"], T["M"]+.3, T["tie"]+1, T["12e"], T["N"]-.3, T["N"]+.6, T["13e"], T["O"]+.6, T["14e"]-.6, T["Q"]+.05, T["15"]+1, T["Z"]+.2, T["end"]-.1]
LOK = ((-126, -566), (-60, -470), (126, -566), (170, -400))            # Maa's right-side hand goes down to Golu
def glow(c, x, y, r, a, tq): f = flick(tq); c.set_source(rad(x, y, r*f, (0, "#FF8A1F", a), (1, "#FF5A1F", 0))); c.paint()
def haath_chita(c, x, y, s, tq, u):
    """A bangled arm pushes out between the logs."""
    v = ease(u*1.6); k = 10*math.sin(tq*13); c.save(); c.translate(x, y); c.scale(s, s); L, B, D = P.p.MAA_SKIN
    def d():
        e, w = (46*v+k*.3, -120*v), (30+k, -250*v)
        tube(c, [(0, 20), (24*v, -50*v), e, ((e[0]+w[0])/2, (e[1]+w[1])/2), w], [24, 22, 19, 16, 13], (L, B, D), 13, 1.5)
        for i in range(5): q = .5+.09*i; X, Y = e[0]+(w[0]-e[0])*q, e[1]+(w[1]-e[1])*q; line(c, [(X-19, Y+3), (X+19, Y-3)], hexc("#D81E34" if i % 2 else "#E8B94A"), 8)
        m.hand(c, w[0], w[1], .12*math.sin(tq*11), (L, B, D), "relaxed", 1.15, 1)
    pc.cutout(c, d, edge=4); c.restore()
def maa_x(c, x, y, s, tq, mood, sh=0., **k):
    """The other Maa: same sari, wrong hand."""
    maa(c, x, y, s, tq, mood, shiver=sh, **k)
def frame(t):
    s, c, tq = new(t); pr = lambda a, b: cl((t-T[a])/(T[b]-T[a])); lx, ly, lr, dk = 540, 1200, 1500, .8
    if t < T["B"]:                                            # she drops back dead
        g = cl((t-1.05)/.45)**2; x, y = pc.shake(tq, 1.5, 24); c.translate(x, y); pc.cam(c, 540, 1050, 1.02+.08*t/T["B"], .1); yard(c, tq); dark(c, .4); pc.torn_layer(c, 1560, "#4A3022", 12, amp=14)
        if g >= .35:
            golu(c, 800, 1600, 1.5, tq, (-1, -.4 if g < 1 else .8), 1 if t < 1.6 else .35, sh=1 if t < 1.6 else .3, J=((-130, -270), (-110, -390), (130, -270), (110, -390)) if t < 1.6 else P.GR)
        if t < 1.05: dadi(c, 400+4*math.sin(tq*40), 1560, 1.25, tq, -.5, .9, J=((-150, -520), (-200, -340), (150, -580), (240, -600)))
        else:
            c.save(); c.translate(400+560*g, 1570+170*g); c.rotate(-math.pi/2*g)
            pc.cutout(c, lambda: P.dadi(c, 0, 0, .9+.35*(1-g), T["B"] if g >= 1 else tq, 0, .9-.75*g), edge=5); c.restore()
        if g < .35:
            golu(c, 800, 1600, 1.5, tq, (-1, -.4 if g < 1 else .8), 1 if t < 1.6 else .35, sh=1 if t < 1.6 else .3, J=((-130, -270), (-110, -390), (130, -270), (110, -390)) if t < 1.6 else P.GR)
        lx, ly, lr = 560, 1000 if g < 1 else 1300, 1350
    elif t < T["C"]:                                          # the pyre
        u = pr("B", "C"); f = ease((u-.15)/.4); pc.cam(c, 540, 1150, 1+.09*u, 0); shamshan(c, tq)
        aadmi(c, "papa_ap", 200, 1500, 1.0, tq, "sad", look=(1, .2), J=((-126, -570), (-112, -450), (170, -560), (270, -500)))
        chita(c, 640, 1600, 1.0, tq, True, max(.05, f)); mx, my = 470, 1500-500
        ln(c, [(440, 1020), (510, 985), (600, 940)], "#6A4024", 18); aag(c, 606, 948, .2, tq, 3)                     # his burning torch
        golu(c, 905, 1790, 1.1, tq, (-.8, -.6), .2, mood="calm"); glow(c, 640, 1350, 900, .3*f, tq); lx, ly, lr = 620, 1250, 1500
    elif t < T["E"]:                                          # the hand
        u = pr("C", "E"); k = "C" if t < T["D"] else "D"; pc.cam(c, 540, 1050, 1+.16*ease(u), .3); shamshan(c, tq); chita(c, 890, 1400, .5, tq, True, 1); glow(c, 890, 1250, 700, .3, tq)
        maa(c, 380, 1690, 1.3, tq, "calm" if k == "C" else "smile", look=(.7, .5), talk=T["04"] < t < T["04e"], joints=LOK)
        golu(c, 740, 1720, 1.5, tq, (-.7, -.8) if k == "D" else (.5, -.2), .1, mood="calm", J=((-104, -250), (-112, -340+40*(1-ease((t-T["C"])/.5))), (98, -236), (88, -150))); lx, ly, lr, dk = 620, 1150, 1500, .75
    elif t < T["F"]:
        u = pr("E", "F"); pc.cam(c, 540, 1200, 1+.35*ease(u), .3); shamshan(c, tq); chita(c, 540, 1560, 1.25, tq, True, 1.15+.1*math.sin(tq*9)); glow(c, 540, 1300, 950, .4, tq)
        golu(c, 300, 1850, 1.15, tq, (.8, -.6), .5, sh=.6); lx, ly, lr = 540, 1200, 1500
    elif t < T["G"]:                                          # Golu! mujhe bachao!
        u = pr("F", "G"); x, y = pc.shake(tq, T["F"], 30, 3); c.translate(x, y); pc.cam(c, 540, 1250, 1.3+.2*u, .5); shamshan(c, tq); chita(c, 540, 1560, 1.25, tq, False, 0); aag(c, 540, 1390, 1.35, tq); haath_chita(c, 520, 1420, 1.35, tq, u); aag(c, 540, 1480, .95, tq, 9, 330); glow(c, 540, 1250, 900, .4, tq); lx, ly, lr = 540, 950, 1400
    elif t < T["I"]:                                          # whose hand is this?
        k = "G" if t < T["H"] else "H"; u = pr("G", "I"); pc.cam(c, 640, 1200, 1.06+(.0 if k == "G" else .5*ease(pr("H", "I")*1.4)), .15 if k == "G" else .5); shamshan(c, tq); chita(c, 930, 1330, .4, tq, True, 1); dark(c, .25)
        maa(c, 380, 1690, 1.3, tq, "smile", look=(.8, .5), joints=LOK if k == "G" else ((-126, -566), (-60, -470), (126, -566), (176, -440)))
        golu(c, 740, 1720, 1.5, tq, (0, 0) if k == "G" else (-.9, .6 if u < .8 else -.7), .4, sh=.5+.5*(k == "H"), J=((-104, -250), (-112, -340), (98, -236), (88, -150)))
        if k == "H":                                          # her fingers have grown long
            claw(c, 582, 1190, 1.02, -.35)
        lx, ly, lr = 560, 1080, 1350
    elif t < T["K"]:
        q = tq-T["J"]; u = pr("I", "K"); x, y = pc.shake(tq, T["J"], 40, 3); c.translate(x, y); pc.cam(c, 430, 720 if q < 0 else 700, 1.12+.22*u+(.3 if q >= 0 else 0), .75, 540, 850); shamshan(c, tq); dark(c, .45)
        X, Y, S = 380, 1690, 1.3
        maa(c, X, Y, S, tq, "smile", look=(0, 0), joints=((-126, -566), (-60, -470), (126, -566), (176, -440)))
        if q < 0:                                             # smile cuts up her cheeks, pupils gone
            v = ease((t-T["I"])/1.2); hx_, hy = X, Y-800*S
            for d in (-1, 1): ln(c, [(hx_+d*14*S, hy+31*S), (hx_+d*(18+12*v)*S, hy+(29-6*v)*S), (hx_+d*(20+19*v)*S, hy+(26-18*v)*S)], "#4A0E12", 5)
        else:                                                 # Dadi, in Maa's sari
            def d():
                c.save(); c.translate(X, Y-800*S); c.scale(1.5, 1.5); c.rotate(.06*math.sin(tq*20)); P._dadi_face(c, tq, 0, 1); c.restore()
                c.save(); c.translate(X, Y-800*S); c.scale(1.5, 1.5); w1 = hexc("#F0F0F4")
                for z in (-1, 1):
                    for i in range(5): c.move_to(z*(6+i*4), -66); c.curve_to(z*(34+i*4), -58, z*(50+i*2), -10, z*(44+i*5)+5*math.sin(tq*4+i), 70+i*18); stroke(c, w1 if i % 2 else hexc("#8C8E9C"), 4, .95)
                c.restore()
            pc.cutout(c, d, edge=0, lift=(3, 5))
        golu(c, 740, 1720, 1.5, tq, (-.7, -1), .3 if q < 0 else 1, sh=1, J=((-104, -250), (-112, -340), (98, -236), (88, -150))); claw(c, 582, 1190, 1.02, -.35); lx, ly, lr, dk = 540, 800, 1150, .92
    elif t < T["L"]:                                          # Papa pulls the real Maa out
        u = pr("K", "L"); g = ease((t-T["K"]-.25)/1.3); x, y = pc.shake(tq, T["K"]+.3, 16, 2); c.translate(x, y); pc.cam(c, 480, 1150, 1.05+.1*u, .3); shamshan(c, tq); chita(c, 800, 1560, 1.05, tq, False, 0); aag(c, 800, 1430, 1.1, tq)
        X = 780-240*g; maa(c, X, 1600, 1.1, tq, "dar", look=(-.9, 0), shiver=1, joints=((-150, -600), (-250, -590), (126, -570), (80, -450)))
        if g < 1: aag(c, 830, 1600, .85*(1-.5*g), tq, 6, 260)
        aadmi(c, "papa_ap", 210, 1640, 1.15, tq, "shock" if u < .7 else "sad", look=(1, 0), J=((-140, -590), (-60, -520), (150, -600), (min(250, (X-250*1.1-210)/1.15), -565)))
        glow(c, 800, 1300, 900, .35, tq); lx, ly, lr = 540, 1150, 1500
    elif t < T["M"]:                                          # Dada is back, alive
        u = pr("L", "M"); g = ease(u*2.6); pc.cam(c, 560, 1050, 1.02+.14*u, .3); shamshan(c, tq); chita(c, 130, 1330, .4, tq, True, 1); X = 1250-520*g
        aadmi(c, "dada_ap", X, 1660-12*abs(math.sin(tq*9))*(g < 1), 1.25, tq, "anger" if False else "shock", look=(-1, .3), talk=T["11"] < t < T["11e"], J=((-160, -590), (-268, -500+8*math.sin(tq*10)), (150, -590), (120, -450)))
        golu(c, 250, 1740, 1.45, tq, (1, -.6), .5, sh=.6); lx, ly, lr = 600, 1050, 1500
    elif t < T["N"]:                                          # the red thread of Part 1, tied again
        if t < T["tie"]:
            q = t-T["M"]; pc.cam(c, 560, 1000, 1.05+.1*q, .3); shamshan(c, tq); dark(c, .4)
            dadi(c, 650, 1500, 1.3, tq, .6, 1, J=((-150, -520), (-230, -330), (150, -520), (170, -330)), lean=-.12); golu(c, 300, 1790, 1.4, tq, (.7, .9), .6, sh=1, J=((-98, -236), (-88, -150), (110, -230), (190, -170))); lx, ly, lr = 480, 1100, 1300
        else:
            k = cl((t-T["tie"])/(T["N"]-.5-T["tie"])); done = t > T["N"]-.5; x, y = pc.shake(tq, T["N"]-.5, 24, 5); c.translate(x, y); pc.cam(c, 540, 930, 1.1+.22*k, 0); feet(c, tq, min(k*1.05, 1), 0, False)
            if not done:
                for d in (-1, 1):                             # Golu's shaking hands
                    a, b = 540+d*(165+22*math.sin(tq*8+d)), 905+10*math.sin(tq*31+d); ln(c, [(540+d*60, 880), (540+d*110, 888), (a, b-10)], "#C81E1E", 7)
                    def h(): tube(c, [(a+d*330, b+330), (a+d*170, b+170), (a+d*24, b+24)], [58, 50, 34], P.KID, 12, 1.6); tube(c, [(a+d*420, b+420), (a+d*300, b+300), (a+d*215, b+215)], [84, 80, 74], P.MUST, 12, 1.6); m.hand(c, a+d*16, b+16, -d*2.35+math.pi, P.KID, "relaxed", 2.5, d)
                    pc.cutout(c, h, edge=6)
            else: [ln(c, [(540, 868), (540+d*46, 838), (540+d*74, 870), (540+d*34, 886), (540, 872)], "#D81E1E", 9) for d in (-1, 1)]; [ln(c, [(540, 872), (540+d*22, 920), (540+d*40, 965)], "#D81E1E", 8) for d in (-1, 1)]
            lx, ly, lr = 540, 900, 1100
    elif t < T["O"]:                                          # sunrise
        u = pr("N", "O"); v = ease(u*1.3); pc.cam(c, 540, 1100, 1+.07*u, 0); c.set_source(lin(0, 0, 0, 1300, (0, "#3E5C94"), (.55, "#E89A6A"), (1, "#FFD79A"))); c.paint()
        sy = 1010-330*v; c.set_source(rad(540, sy, 800, (0, "#FFF0B8", .9), (1, "#FFC060", 0))); c.paint(); pc.disc(c, 540, sy, 120, "#FFF3C4"); pc.torn_layer(c, 900, "#A8705E", 5, amp=46); pc.torn_layer(c, 1080, "#E0A070", 6, amp=6); pc.torn_layer(c, 1190, "#8A6244", 9, amp=14)
        for i in range(5): X, Y = 150+170*i+60*u, 420+50*math.sin(i*2.2); k = 14*math.sin(tq*9+i); ln(c, [(X-30, Y-k), (X-12, Y-10), (X, Y), (X+12, Y-10), (X+30, Y-k)], "#4A3034", 6)
        y = 1440; k = (0, .9)
        aadmi(c, "dada_ap", 150, y, .82, tq, "sad", look=k); maa(c, 400, y, .8, tq, "sad", look=k); aadmi(c, "papa_ap", 660, y, .84, tq, "sad", look=k); golu(c, 915, y+10, 1.05, tq, (-.7, .7), .05, mood="calm")
        c.save(); c.translate(0, 260); body_side(c, 0, tq); c.restore(); c.set_source(rad(540, sy, 1500, (0, "#FFE0A0", .22), (1, "#FFE0A0", 0))); c.paint(); dk = 0
    else:                                                     # that night
        khl = t >= T["14"]+(T["14e"]-T["14"])*.62
        if not khl: u = pr("O", "14e"); pc.cam(c, 540, 900, 1+.12*u, .2); khaat_upar(c, tq); golu(c, 540, 1500, 2.0, tq, (0, 0) if u < .35 else (0, 1), .1, mood="calm" if u < .35 else "dar"); lx, ly, lr = 540, 850, 1250
        else:
            u = cl((t-T["14"]-(T["14e"]-T["14"])*.62)/3); x, y = pc.shake(tq, T["Q"], 30, 4); c.translate(x, y); pc.cam(c, 540, 1500, 2.5+.25*u, 1, 540, 760); khaat_upar(c, tq)
            golu(c, 540, 1500, 2.0, tq, (0, 1), .5, sh=.4*(t > T["Q"]))
            for i in range(4): ln(c, [(452, 1480+i*5), (540, 1487+i*5+3*(i % 2)), (628, 1480+i*5)], "#D81E1E" if i % 2 else "#A81418", 5)
            for d in (-1, 1): ln(c, [(540, 1486), (540+d*24, 1470), (540+d*36, 1488), (540, 1492)], "#D81E1E", 5); ln(c, [(540, 1492), (540+d*12, 1516), (540+d*20, 1540)], "#D81E1E", 4)
            v = ease((tq-T["Q"])/.3)
            if t >= T["Q"]:                                   # her hand comes up over the end of the cot
                c.save(); c.translate(628, 1700-85*v); c.rotate(math.pi-.12); pc.cutout(c, lambda: (tube(c, [(0, -760), (0, -300), (0, -20)], [34, 25, 18], DEAD, 9, 1.4), P.claw(c, 0, 0, 1.05)), edge=3); c.restore()
            lx, ly, lr, dk = 540, 800, 1150, .92
        if t > T["Z"]+.45: dark(c, cl((t-T["Z"]-.45)/.3)*.97)
    c.restore()
    if dk: light(c, lx, ly, lr, tq, dk)
    if t < T["B"]: label(c, t, -.4, ["DADI KI AAKHRI RAAT", "PART 7"], 250, ("PART 7",), 76)
    if T["B"] < t < T["C"]: label(c, t, T["B"]+.1, ["SUBAH", "4 BAJE"], 250, ("4 BAJE",), 88)
    if T["O"]+.1 < t < T["Q"]: label(c, t, T["O"]+.1, ["US RAAT"], 250, ("US RAAT",), 88)
    if t > T["Z"]+.6: label(c, t, T["Z"]+.6, ["SAMAAPT"], 880, ("SAMAAPT",), 120)
    pc.grain(c, .8); return s
