"""Part 5, 2 baje: Dada tells Golu that she died three days ago. She is listening."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from kit import *
R, T = start("05")
STILLS = [.8, 2.9, T["B"]+1.8, T["C"]+1.2, T["D"]+.4, T["04e"], T["E"]+.6, T["05e"]-.2, T["F"]+.4, T["06e"], T["G"]+.8, T["07e"], T["H"]+1.8, T["I"]+.06, T["09"]+.8, T["J"]+.3, T["J"]+.7, T["end"]-.1]
def kamra(c, tq):
    """Inside the house, warm: how it looked yesterday."""
    c.set_source(lin(0, 0, 0, H, (0, "#5A3A24"), (1, "#8A5A38"))); c.paint()
    def w(): c.rectangle(110, 360, 250, 300); fill(c, "#3B2214"); c.rectangle(135, 385, 200, 250); fill(c, "#16244A"); c.rectangle(230, 385, 10, 250); fill(c, "#3B2214"); c.rectangle(135, 505, 200, 10); fill(c, "#3B2214")
    pc.cutout(c, w); pc.torn_layer(c, 1500, "#6A4024", 12, amp=10)
def teen(c, tq, u):
    """Three nights crossed out on the wall."""
    for i in range(3):
        v = cl(u*3.4-i)
        if v > 0: x = 330+i*210; pc.cutout(c, lambda: (c.rectangle(x-78, 330, 156, 180), fill(c, "#F1E6CC"), c.rectangle(x-78, 330, 156, 42), fill(c, "#A8321E")), edge=4); ln(c, [(x-46, 398), (x, 442), (x+46*v, 398+92*v)], "#B3121A", 16); ln(c, [(x+46, 398), (x, 442), (x-46*v, 398+92*v)], "#B3121A", 16)
def frame(t):
    s, c, tq = new(t); pr = lambda a, b: cl((t-T[a])/(T[b]-T[a])); lx, ly, lr, dk = 540, 1150, 1500, .85
    KASH = ((-150, -590), (-60, -700), (150, -590), (60, -700))
    if t < T["B"]:
        u = t/T["B"]; pc.cam(c, 540, 1000, 1+.2*ease(u), .2); yard(c, tq); pc.torn_layer(c, 1560, "#4A3022", 12, amp=14); k = 5*math.sin(tq*30)*(u > .5)
        aadmi(c, "dada_ap", 540+k, 1640, 1.3, tq, "sad" if u < .5 else "dar", look=(0, .8) if u < .5 else (1 if int(tq*3) % 2 else -1, 0), J=((-140, -580), (-30, -600), (140, -580), (30, -600)))
        golu(c, 190, 1780, 1.15, tq, (.9, -.8), .2); diya(c, 930, 1730, 1, tq)
    elif t < T["E"]:
        k = "B" if t < T["C"] else "C" if t < T["D"] else "D"; u = pr("B", "E"); pc.cam(c, 540, 1050, 1+.26*u, .3); yard(c, tq); dark(c, .2)
        if k == "D": dadi(c, 120+30*pr("D", "E"), 1420, .8, tq, -.7, .4, edge=2); veil(c, 130, 980, 560, .72-.35*pr("D", "E"))      # far behind them
        pc.torn_layer(c, 1560, "#4A3022", 12, amp=14); talk = k != "B" and (T["03"] < t < T["03e"] or T["04"] < t < T["04e"])
        aadmi(c, "dada_ap", 380, 1660, 1.35, tq, "dar", look=(1, .1), down=True, talk=talk, J=((-140, -580), (-110, -460), (150, -590), (236, -520)))
        golu(c, 800, 1680, 1.6, tq, (-1, -.2), .15 if k == "B" else .3+.4*(k == "D"), sh=.7*(k == "D"), J=((-120, -250), (-66, -300), (98, -236), (88, -150))); diya(c, 80, 1760, .9, tq)
        if k == "D": teen(c, tq, pr("D", "E")*1.6)
    elif t < T["F"]:                                          # yesterday: she fed him
        u = pr("E", "F"); pc.cam(c, 560, 1000, 1+.22*ease(u), .3); kamra(c, tq); f = .5+.5*math.sin(tq*2.4)
        dadi(c, 700, 1640, 1.18, tq, .9, .15+.25*u, edge=5, J=((-190, -560), (-262, -470-16*f), (150, -520), (158, -318)))
        golu(c, 270, 1660, 1.55, tq, (.8, -.4), .5+.4*f, mood="calm", J=((-98, -236), (-88, -150), (86, -200), (30, -170)))
        X, Y = 700-262*1.18, 1640-(470+16*f)*1.18; pc.cutout(c, lambda: (ell(c, X-10, Y+60, 40, 26), fill(c, "#E8C88A"), ell(c, X-18, Y+54, 9, 6), fill(c, "#8A5A24")), edge=3)
        def thali(): ell(c, 470, 1660, 130, 32); fill(c, "#A8ACB8"); ell(c, 470, 1652, 108, 23); fill(c, "#6E7280"); ell(c, 440, 1642, 42, 16); fill(c, "#F4EBD6"); ell(c, 510, 1644, 36, 13); fill(c, "#D9912B")
        pc.cutout(c, thali, edge=4); veil(c, 700, 660, 330, .55*(1-ease(u*1.5))); lx, ly, lr, dk = 460, 1150, 1400, .75       # her face comes out of the shade
    elif t < T["G"]:                                          # the night before: she slept beside him
        u = pr("F", "G"); pc.cam(c, 540, 850, 1+.25*ease(u), .3); khaat_upar(c, tq)
        dadi(c, 700, 1640, 1.2, tq, .95, .2+.55*u, edge=5, J=((-190, -600), (-300, -520), (110, -520), (110, -330)))
        golu(c, 350, 1330, 1.55, 3.16, (0, 0), 0, mood="calm"); claw(c, 700-300*1.2+14, 1640-520*1.2, .95, .9); dark(c, .22); lx, ly, lr = 540, 850, 1250
    elif t < T["I"]:
        k = "G" if t < T["H"] else "H"; u = pr("G", "I"); pc.cam(c, 540, 1000, 1+.2*u, .3); yard(c, tq); dark(c, .35)
        v = ease(pr("H", "I")*1.5); dadi(c, 250, 1600-60*(1-v), 1.05+.2*v, tq, -.5, .3, edge=3); veil(c, 250, 1000, 760, .93-.35*v)          # she has come right up behind Dada
        pc.torn_layer(c, 1600, "#4A3022", 12, amp=14)
        aadmi(c, "dada_ap", 430, 1690, 1.3, tq, "dar", look=(1, 0) if k == "G" else (-1 if int(tq*2) % 2 else .8, 0), down=True, talk=T["08"] < t < T["08e"], J=((-140, -580), (-110, -460), (140, -600), (28, -716)) if k == "H" else REST)
        golu(c, 830, 1700, 1.5, tq, (-1, -.2) if k == "G" else (-1, -.8*v), .5, sh=.5+.5*v); lx, ly, lr = 560, 1100, 1300
    else:
        q = tq-T["I"]; g = cl((tq-T["J"])/.85); g = g*g; v = ease(q/.2); x, y = pc.shake(tq, T["I"], 34, 4); x2, y2 = pc.shake(tq, T["J"], 26, 3); c.translate(x+x2, y+y2); pc.cam(c, 480, 950, 1.05+.15*pr("I", "end"), .3); yard(c, tq); dark(c, .5); pc.torn_layer(c, 1600, "#4A3022", 12, amp=14)
        dx = -900*g; sc = 1.35+.1*v
        dadi(c, 400+dx, 1640, sc, tq, -.1, .45+.45*pr("I", "end")+.05*math.sin(tq*9), claws=(1, 0), J=((-150, -520), (-170, -330), (165, -530), (72, -345)), lean=.05-.25*g)
        aadmi(c, "dada_ap", 430+dx*1.02, 1850+20*g, 1.3, tq, "shock" if q > 0 else "dar", look=(1, .2), down=True, J=((-150, -600), (-150, -740), (150, -600), (190+60*g, -760+120*g)))
        claw(c, 430+dx*1.02+66, 1142+20*g, 1.15, 1.4)                   # her hand over his mouth
        golu(c, 890, 1760, 1.5, tq, (-1, -.5), .9, sh=1, J=((-130, -270), (-180, -300-80*g), (130, -270), (110, -390))); lx, ly, lr, dk = 520, 950, 1250, .92
    c.restore(); light(c, lx, ly, lr, tq, dk)
    if T["E"] < t < T["G"] and int(tq*12) % 11 == 0: dark(c, .3)
    if t < T["B"]: label(c, t, -.4, ["DADI KI AAKHRI RAAT", "PART 5"], 250, ("PART 5",), 76)
    if T["B"] < t < T["C"]: label(c, t, T["B"]+.1, ["RAAT", "2 BAJE"], 250, ("2 BAJE",), 88)
    if T["E"]+.1 < t < T["F"]: label(c, t, T["E"]+.1, ["KAL"], 250, ("KAL",), 88)
    if T["F"]+.1 < t < T["G"]: label(c, t, T["F"]+.1, ["PARSO RAAT"], 250, ("PARSO RAAT",), 88)
    pc.grain(c, .8); return s
