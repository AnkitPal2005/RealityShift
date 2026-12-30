"""Part 3, 12 baje: someone walks on the roof. Dadi hangs upside down from it."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from kit import *
R, T = start("03")
STILLS = [.6, 2.4, T["B"]+.6, T["02e"]-.3, T["C"]+.5, T["03e"]-.2, T["D"]+.6, T["D"]+1.9, T["drop"]+.3, T["05e"]-.2, T["F"]+1, T["G"]+.8, T["H"]+.05, T["end"]-.2]
CHADH = ((-140, -590), (-150, -760), (150, -600), (196, -740))
def seedhi(c, x, y0, y1):
    def d():
        for q in (-1, 1): ln(c, [(x+q*92, y0), (x+q*88, (y0+y1)/2), (x+q*84, y1)], "#8A5A30", 24)
        for i in range(int((y0-y1)/110)): ln(c, [(x-92, y0-60-i*110), (x, y0-56-i*110), (x+92, y0-60-i*110)], "#6A4024", 18)
    pc.cutout(c, d, edge=5)
def frame(t):
    s, c, tq = new(t); pr = lambda a, b: cl((t-T[a])/(T[b]-T[a])); lx, ly, lr, dk = 540, 1150, 1500, .85
    if t < T["B"]:
        u = t/T["B"]; pc.cam(c, 450, 620, 1.5+.12*u, 1, 540, 1190); yard(c, tq); x = 210+430*u; y = 462-14*abs(math.sin(tq*5.07))
        silh(c, lambda: P.dadi(c, x, y, .33, tq, -.6, .4, lean=.05*math.sin(tq*5.07)), a=1); circle(c, x+2, y-263, 2.4, (1, .95, .7)); circle(c, x+16, y-263, 2.4, (1, .95, .7))
        golu(c, 700, 1130, .62, tq, (-.7, -1), .5, sh=.5); lx, ly, lr = 500, 700, 1500
    elif t < T["C"]:
        u = pr("B", "C"); pc.cam(c, 540, 1000, 1+.06*u, 0); raat(c, tq, (560, 640, 330)); X = 420+200*u; k = tq*5.07
        dadi(c, X, 1352-12*abs(math.sin(k)), .98, tq, -.8, .35, edge=3, J=((-150, -540), (-190+30*math.sin(k), -340), (150, -540), (190-30*math.sin(k), -340)), lean=.045*math.sin(k)); veil(c, X, 860, 620, .42-.2*u); khaprail(c, 1340); lx, ly, lr = 540, 800, 1500
    elif t < T["D"]:
        u = pr("C", "D"); pc.cam(c, 540, 1000, 1.06, 0); yard(c, tq); floor_ = pc.torn_layer(c, 1560, "#4A3022", 12, amp=14); seedhi(c, 500, 1720, 330); y = 1640-360*math.floor(u*7)/7
        aadmi(c, "papa_ap", 500, y, .95, tq, "dar", look=(.2, -1), J=CHADH); lalten(c, 500+196*.95, y-760*.95, 1, tq); golu(c, 880, 1690, 1.15, tq, (-.7, -1), .4, sh=.4); lx, ly, lr = 640, y-600, 1350
    elif t < T["E"]:
        u = pr("D", "E"); pc.cam(c, 540, 1000, 1+.07*u, 0); raat(c, tq, (260, 420, 100)); aadmi(c, "papa_ap", 540, 1400, 1.02, tq, "calm", look=(-1 if int(tq*1.4) % 2 else 1, .1), talk=T["04"] < t < T["04e"], J=((-126, -570), (-112, -450), (160, -610), (214, -740)))
        lalten(c, 540+214*1.02, 1400-740*1.02, 1.15, tq); khaprail(c, 1350); v = ease((u-.55)/.25)          # behind him, her hands hold the edge
        for q, r in ((180, -.1), (400, .12)):
            if v > 0: c.save(); c.translate(q, 1790+230*(1-v)); claw(c, 0, 0, 1.5, math.pi+r); c.restore()
        c.save(); c.set_source(lin(0, 1840, 0, 1920, (0, "#0A0608"), (1, "#0A0608"))); c.rectangle(-200, 1850, 1500, 400); c.fill(); c.restore(); lx, ly, lr = 640, 900, 1500
    elif t < T["H"]:
        k = "E" if t < T["F"] else "F" if t < T["G"] else "G"; u = pr("E", "H"); pc.cam(c, 540, 1100, 1+.16*ease(u), 0); yard(c, tq); dark(c, .5); pc.torn_layer(c, 1560, "#4A3022", 12, amp=14)
        up = ease((t-T["G"]-.2)/.5); boond = cl((tq-T["drop"])/.45)
        golu(c, 540, 1700, 2, tq, (.1, -.3 if k == "E" else (.7 if k == "F" else -1.0*up)), .25+.5*up, sh=.3+.5*up, tilt=0, J=((-98, -236), (-88, -150), (110, -300), (52, -418)) if k == "F" else P.GR)
        if boond < 1: ell(c, 588, 200+615*boond, 9, 22); fill(c, "#7A0E18")
        else: pc.cutout(c, lambda: (ell(c, 588, 812, 25, 19), fill(c, "#7A0E18"), ell(c, 622, 800, 7, 6), fill(c, "#7A0E18"), ln(c, [(590, 818), (593, 840+7*cl((t-T["E"])/3)), (598, 848+14*cl((t-T["E"])/3))], "#7A0E18", 12)), edge=0, lift=(2, 3))
        def eave():
            c.rectangle(-60, -60, 1200, 190); fill(c, "#3B2A22"); [ln(c, [(i*62-20, -50), (i*62-26, 60), (i*62-20, 150)], "#241812", 16) for i in range(19)]
        pc.cutout(c, eave); 
        if k != "E":                                          # her hair, already hanging into the frame
            v = pr("F", "H"); hy = 60+190*ease(v)
            def hair(): [ln(c, [(400+i*20, 60), (404+i*20+8*math.sin(tq*2+i), 60+hy*.6), (400+i*20+14*math.sin(tq*2+i*.6), 100+hy*(1+.2*math.sin(i*2.1)))], "#C9CCD8" if i % 2 else "#7E8294", 9) for i in range(15)]
            pc.cutout(c, hair, edge=3)
        lx, ly, lr = 540, 950, 1300
    else:
        q = tq-T["H"]; u = pr("H", "end"); v = ease(q/.22); x, y = pc.shake(tq, T["H"], 34, 4); c.translate(x, y); pc.cam(c, 540, 900, 1.02+.22*u, .4); yard(c, tq); dark(c, .55); pc.torn_layer(c, 1560, "#4A3022", 12, amp=14)
        dadi_ulti(c, 540, -190-900*(1-v), 1.18, tq, .5+.5*u+.05*math.sin(tq*9), J=((-140, -800), (-150+20*math.sin(tq*3), -1010), (140, -800), (150-20*math.sin(tq*3), -1010)))
        golu(c, 540, 2060, 1.7, tq, (0, -1), 1, sh=1, J=((-130, -270), (-120, -400), (130, -270), (120, -400)))
        lx, ly, lr, dk = 540, 960, 1250, .92
    c.restore(); light(c, lx, ly, lr, tq, dk)
    if t < T["B"]: label(c, t, -.4, ["DADI KI AAKHRI RAAT", "PART 3"], 250, ("PART 3",), 76)
    if T["C"] < t < T["D"]: label(c, t, T["C"]+.1, ["RAAT", "12 BAJE"], 250, ("12 BAJE",), 88)
    pc.grain(c, .8); return s
