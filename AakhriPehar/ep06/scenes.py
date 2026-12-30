"""Part 6, 3 baje: Golu hides under the cot. Her feet walk past. Then she is lying beside him."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from kit import *
R, T = start("06")
STILLS = [.8, 3, T["B"]+.6, T["B"]+1.8, T["C"]+.6, T["03e"]-.2, T["s2"]+.1, T["04e"], T["E"]+1.2, T["F"]+.3, T["F"]+1, T["06e"]-.4, T["G"]+1.2, T["07e"], T["H"]+.06, T["08"]+1, T["I"]+.25, T["end"]-.1]
LX, LY, LS = 60, 1640, 1.62          # Golu lying on his side: feet, scale (head to the right)
def lete_golu(c, tq, look, mouth, sh=0., dx=0., J=None):
    def d(): lait(c, lambda: P.golu(c, 0, 0, LS, tq, "dar", look, mouth, shiver=sh, J=J or ((-98, -236), (-80, -330), (92, -240), (40, -330))), LX+dx, LY)
    pc.cutout(c, d, edge=6)
def neeche(c, tq): yard(c, tq); dark(c, .35)
def khadi(c, x, y, tq, k=0., s=1.36, turn=0., smile=.5, lean=0.):
    """All of her, standing at the cot. Golu can see only the feet."""
    c.save(); c.translate(x, y-abs(math.sin(k))*22); c.rotate(.04*math.sin(k)+lean); P.dadi(c, 0, 0, s, tq, turn, smile); c.restore()
def frame(t):
    s, c, tq = new(t); pr = lambda a, b: cl((t-T[a])/(T[b]-T[a])); lx, ly, lr, dk = 640, 1300, 1300, .88
    if t < T["B"]:
        u = t/T["B"]; pc.cam(c, 640, 1400, 1.12+.16*u, .5); neeche(c, tq); lete_golu(c, tq, (0, -.7), .4, .4); khaat_neeche(c, tq, 1000)
        c.save(); c.translate(0, 0); veil(c, 340, 1100, 330, .8); c.restore()
        for q in (330, 378): ell(c, q, 1190, 9, 7); fill(c, "#F3EFD8") if (tq % 1.9) > .15 else c.new_path()      # two eyes far behind him
    elif t < T["C"]:                                          # Dada is dragged away
        u = pr("B", "C"); g = cl((t-T["B"]-.7)/2.3)**2; pc.cam(c, 540, 1100, 1+.08*u, 0); yard(c, tq); dark(c, .45); pc.torn_layer(c, 1560, "#4A3022", 12, amp=14); X = 290-720*g
        dadi(c, X-60, 1480, 1.05, tq, .5, .5, edge=4, J=((-150, -520), (-150, -330), (120, -430), (110, -150)), lean=-.1)
        def d(): lait(c, lambda: P.aadmi(c, 0, 0, .82, tq, "dada_ap", "shock", look=(.3, .3), J=((-150, -600), (-170, -760), (150, -600), (170, -760+30*math.sin(tq*9)))), X, 1600, 1)
        pc.cutout(c, d, edge=6)
        claw(c, X+40, 1570, 1.1, -.4); veil(c, 90, 1100, 760, .4+.5*g); lx, ly, lr = 620, 1200, 1250
    elif t < T["F"]:                                          # her feet, from under the cot
        k = "C" if t < T["D"] else "D" if t < T["E"] else "E"; u = pr("C", "F"); z = pr("E", "F"); pc.cam(c, 560, 1250, 1+.1*ease(z)+.03*u, -.12); neeche(c, tq)
        if k == "C": x = -260+420*pr("C", "D"); ph = math.pi*(t-T["C"]-.25)/.62; y = 1395
        elif k == "D":
            a, b = ease((t-T["s1"]+.15)/.4), ease((t-T["s2"]+.15)/.4); x = 160+190*a+190*b; y = 1395; ph = math.pi*(a+b)
        else: x, y, ph = 540, 1395, 0
        pc.cutout(c, lambda: khadi(c, x, y, tq, ph, turn=.5*math.sin(tq*2.2) if k != "E" else 0, smile=.35+.45*ease(z), lean=.05*ease(z)), edge=6); khaat_neeche(c, tq, 1000)
        c.save(); lete_golu(c, tq, (-.2, -1), .5 if k != "E" else 0, .4+.6*(k == "E"), J=None if k != "E" else ((-120, -250), (-14, -350), (110, -260), (20, -345))); c.restore(); lx, ly, lr = 560, 1330, 1250
    elif t < T["H"]:                                          # feet go; something still breathes
        u = pr("F", "H"); v = pr("G", "H"); b = .5+.5*math.sin(2*math.pi*(tq-T["F"]-1.4)/1.5); pc.cam(c, 720, 1440, 1.03+.45*ease((u-.2)/.8), .75*ease((u-.2)/.5)); neeche(c, tq)
        w = cl((t-T["F"])/1.3)
        if w < 1: pc.cutout(c, lambda: khadi(c, 540+950*w, 1395, tq, math.pi*w*3.2, turn=-.8), edge=6)
        if w >= 1:                                            # her shape in the dark behind him
            c.save(); c.translate(0, -5*b)
            def d(): lait(c, lambda: P.dadi(c, 0, 0, 1.32, tq, -.2, .15), -330, 1370)
            pc.cutout(c, d, edge=0); c.restore(); veil(c, 700, 1330, 900, .985-.3*ease(u*.9)*(t > T["06"]+2)-.12*v)
        khaat_neeche(c, tq, 1000)
        for i in range(3):                                    # cold breath over his ear
            if w >= 1 and b > .1: ell(c, 850-60*i-50*b, 1400-20*i-30*b, 46+12*i, 24+6*i); c.set_source_rgba(.8, .88, 1, .1*b); c.fill()
        lete_golu(c, tq, (0, 0) if t < T["G"] else (-.9 if v < .75 else -.2, -.2 if v < .75 else -1), .3 if t < T["G"] else .15, .3+.7*v); lx, ly, lr = 600, 1200, 1250
    else:
        q = tq-T["H"]; u = pr("H", "end"); g = cl((tq-T["I"])/.85)**2; v = ease(q/.18); x, y = pc.shake(tq, T["H"], 34, 4); x2, y2 = pc.shake(tq, T["I"], 24, 3); c.translate(x+x2, y+y2); pc.cam(c, 700, 1440, 1.48+.2*u, .8, 540, 960); neeche(c, tq); dx = -1500*g
        def d(): lait(c, lambda: P.dadi(c, 0, 0, 1.36+.1*v, tq, -.1, .5+.45*u+.05*math.sin(tq*9), J=((-150, -540), (-130, -420), (150, -540), (120, -420)), claws=(0, 0)), -360+dx, 1350-30*v)
        pc.cutout(c, d, edge=5); khaat_neeche(c, tq, 1000 if g < .02 else 1000)
        lete_golu(c, tq, (-.3, -.8), 1, 1, dx, J=((-100, -236), (-70, -318), (110, -270), (150-30*g, -430))); claw(c, 470+dx, 1540, 1.35, .25); lx, ly, lr, dk = 600, 1000, 1200, .92
    c.restore(); light(c, lx, ly, lr, tq, dk)
    if t < T["B"]: label(c, t, -.4, ["DADI KI AAKHRI RAAT", "PART 6"], 250, ("PART 6",), 76); label(c, t, 1.2, ["RAAT", "3 BAJE"], 400, ("3 BAJE",), 80)
    pc.grain(c, .8); return s
