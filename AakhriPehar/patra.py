"""Aakhri Pehar cast in the Divya Rahasya shaded rig (user, 29 Dec 2026): full bodies, head to toe.
Feet at (x, y). Adults are 960 units tall at s = 1, Golu 500."""
import sys, math, pathlib
A = pathlib.Path(__file__).resolve().parent
for q in (A/"ep01", A.parent/"SanatanKatha"): sys.path.insert(0, str(q)) if str(q) not in sys.path else None
import cairo
from core import murti as m, parivar as p, papercut as pc
from core.engine import circle, hexc, line, rgba
from core.murti import form, mix, stroke, tube, soft

TEAL = (hexc("#6FA9BC"), hexc("#3A6B7C"), hexc("#152F3A")); CREAM = (hexc("#FFF9E8"), hexc("#D9CFB8"), hexc("#80755E"))
DHOTI = (hexc("#FFFDF2"), hexc("#E4DAC2"), hexc("#8C8068")); MAROON = (hexc("#C8485C"), hexc("#8E2336"), hexc("#3A0814")); BL = (hexc("#D9A84A"), hexc("#94661A"), hexc("#3E2606"))
KAFAN = (hexc("#F4F2EC"), hexc("#B9B8BC"), hexc("#55566A")); DEAD = (hexc("#B9AFA4"), hexc("#857A74"), hexc("#3A3138"))
MUST = (hexc("#FFC860"), hexc("#D9912B"), hexc("#7A440E")); KID = (hexc("#F6C79A"), hexc("#CB8C58"), hexc("#7A4526"))
PAPA_SKIN = (hexc("#E8B488"), hexc("#B97A4C"), hexc("#643A20")); PALE = (hexc("#F1EAE0"), hexc("#CDC2B6"), hexc("#83786F")); DADA_SKIN = (hexc("#DFA77C"), hexc("#A86C40"), hexc("#5A341C"))
HAIR = (hexc("#3A2C2A"), hexc("#120C0E"))
p.MOODS["sleep"] = (-.72, 0, 0, 0, 0, -.4); p.MOODS["dar"] = (1.15, 4, 7, 0, 4.0, 2.2)

def _papa_head(c, t):
    for d in (-1, 1): form(c, [(0, 25), (d*14, 23), (d*29, 30), (d*31, 35), (d*14, 34), (0, 31)], *HAIR, (0, 20), (0, 36), k=.12, w=.8)
    p.ankit_hair(c)
def _dada_head(c, t):
    w1, w2 = hexc("#FFFFFF"), hexc("#A6A8B4")
    for d in (-1, 1):
        form(c, [(d*40, -30), (d*52, -16), (d*52, 10), (d*44, 14)], w1, w2, (0, -30), (0, 14), w=.7)
        form(c, [(0, 24), (d*14, 22), (d*32, 30), (d*38, 25), (d*34, 40), (d*14, 36), (0, 32)], w1, w2, (0, 20), (0, 40), k=.12, w=.8)
        form(c, [(d*5, -16), (d*20, -26), (d*37, -15), (d*21, -18)], w1, w2, (0, -26), (0, -12), w=.7)
    for j in range(2): c.move_to(-22, -30+5*j); c.curve_to(-8, -34+5*j, 8, -34+5*j, 22, -30+5*j); stroke(c, DADA_SKIN[2], 1.2, .4)
    form(c, [(-56, -24), (-64, -62), (-40, -100), (0, -112), (40, -100), (64, -62), (56, -24), (30, -38), (0, -42), (-30, -38)], hexc("#EE6A4C"), hexc("#7E1E12"), (-50, -100), (50, -20), k=.15, w=1.4)
    for k in range(4): c.move_to(-56, -34-17*k); c.curve_to(-20, -54-15*k, 20, -58-13*k, 56, -38-17*k); stroke(c, hexc("#6E1A10"), 2.4, .6)
def _maa_head(c, t):
    keep = p.SARI; p.SARI = MAROON
    try: p.maa_hair(c)
    finally: p.SARI = keep
p.CAST.update({"papa_ap": (PAPA_SKIN, p.SARI, p.BLOUSE), "dada_ap": (DADA_SKIN, p.SARI, p.BLOUSE), "maa_ap": (p.MAA_SKIN, MAROON, BL)})
p.WOMEN.add("maa_ap"); p.HEADS.update({"papa_ap": _papa_head, "dada_ap": _dada_head, "maa_ap": _maa_head})
def papa_pale(u): p.CAST["papa_ap"] = (tuple(mix(a, b, u) for a, b in zip(PAPA_SKIN, PALE)), p.SARI, p.BLOUSE)

REST = ((-126, -570), (-112, -450), (126, -570), (112, -450))
def aadmi(c, x, y, s, t, who, mood="calm", J=REST, kinds=("relaxed", "relaxed"), down=False, nod=0., **face):
    """Village man in kurta and dhoti."""
    cloth = TEAL if who == "papa_ap" else CREAM; bord = hexc("#C8963A" if who == "papa_ap" else "#A8321E"); skin = p.CAST[who][0]
    c.save(); c.translate(x, y+(226*s if down else 0)); c.scale(s, s); hem = -400 if down else -318
    if down:
        for d in (1, -1):
            form(c, [(d*4, -462), (d*60, -464), (d*104, -356), (d*120, -270), (d*104, -222), (d*20, -218), (d*6, -316)], DHOTI[0] if d < 0 else DHOTI[1], DHOTI[2], (-100, -430), (110, -230), k=.15)
            line(c, [(d*18, -223), (d*60, -221), (d*104, -225)], bord, 7)
    else:
        for d in (-1, 1): m.leg(c, d*34, skin, d)
        m.dhoti(c, t, *DHOTI, border=bord)
    def folds():
        for k in range(-3, 4): c.move_to(k*16, -560); c.curve_to(k*19, -480, k*24, -400, k*27, hem); stroke(c, cloth[2], 4, .32)
        soft(c, -46, -650, 40, 54, cloth[0], .6); soft(c, 76, -540, 34, 160, cloth[2], .8); soft(c, 0, -704, 60, 22, cloth[2], .4)
        line(c, [(0, -712), (0, -590)], cloth[2], 9); line(c, [(0, -712), (0, -592)], bord, 5)
        for k in range(3): circle(c, 0, -685+36*k, 4, hexc("#FFF3D0"))
    def body(): form(c, [(-32, -728), (-84, -714), (-100, -684), (-84, -600), (-76, -500), (-94, hem), (94, hem), (76, -500), (84, -600), (100, -684), (84, -714), (32, -728)], mix(cloth[1], cloth[0], .45), mix(cloth[1], cloth[2], .55), (-80, -700), (80, -400), k=.12, w=1.8, inside=folds)
    body()
    p.sleeves(c, [((-88, -684), J[0], J[1]), ((88, -684), J[2], J[3])], cloth, body, full=.55)
    c.save(); c.translate(0, -800+10*nod); c.rotate(.018*math.sin(t*1.5)+.24*nod); p.face(c, t, who, mood, **face); c.restore()
    p.fore(c, J[0], J[1], cloth, skin, kinds[0], -1, .55); p.fore(c, J[2], J[3], cloth, skin, kinds[1], 1, .55); c.restore()

def _golu_face(c, t, mood, look, mouth):
    li, ba, da = KID
    for d in (-1, 1): form(c, [(d*50, -14), (d*68, -18), (d*72, -2), (d*66, 16), (d*50, 16)], li, da, (0, -20), (0, 20), k=.2, w=1.3)
    dr = 7*mouth
    form(c, [(-56, -30), (-59, 2), (-51, 31), (-27, 52+dr), (0, 58+dr), (27, 52+dr), (51, 31), (59, 2), (56, -30), (32, -60), (-32, -60)], mix(li, (1, 1, 1), .08), ba, (-40, -50), (46, 60), w=1.7, blobs=[(48, 22, 24, 42, da, .45), (0, 60, 40, 12, da, .35), (-22, -20, 34, 24, li, .5)])
    ry = {"dar": 19, "calm": 13}.get(mood, 16)
    for d in (-1, 1):
        ex, ey = d*25, -2; soft(c, d*36, 24, 14, 9, hexc("#E8705A"), .35)
        if (t*.31) % 1 > .965 and mood != "dar": c.move_to(ex-14, ey); c.curve_to(ex-6, ey+7, ex+6, ey+7, ex+14, ey); stroke(c, HAIR[1], 3.4)
        else:
            c.save(); c.translate(ex, ey); c.scale(15.5, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); rgba(c, (1, 1, .98)); c.fill_preserve(); c.save(); c.clip()
            r = 8.5 if mood == "dar" else 11; X, Y = ex+6*look[0], ey+5*look[1]
            circle(c, X, Y, r, hexc("#5A2E12")); circle(c, X, Y, r*.6, hexc("#0E0604")); circle(c, X-3, Y-4, 3, (1, 1, 1)); c.restore()
            c.move_to(ex-16, ey-ry*.35); c.curve_to(ex-9, ey-ry*1.3, ex+9, ey-ry*1.3, ex+16, ey-ry*.35); stroke(c, HAIR[1], 3.4)
        c.move_to(ex-d*13, -36-(4 if mood == "dar" else 0)); c.curve_to(ex-d*4, -36, ex+d*6, -32, ex+d*15, -25); stroke(c, HAIR[1], 4.2)
    c.move_to(-6, 16); c.curve_to(-3, 20, 3, 20, 6, 16); stroke(c, da, 2.6)
    if mouth > .05:
        c.save(); c.translate(0, 34+dr*.6); c.scale(8+7*mouth, 3+13*mouth); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); rgba(c, hexc("#4A0E12")); c.fill_preserve(); stroke(c, da, 2)
    else: c.move_to(-12, 36); c.curve_to(-6, 31, 6, 31, 12, 36); stroke(c, hexc("#8A2A1A"), 3)
    form(c, [(-58, -10), (-64, -44), (-46, -78), (-8, -92), (34, -84), (62, -50), (58, -10), (50, -34), (34, -48), (16, -38), (2, -52), (-14, -38), (-32, -50), (-48, -32)], *HAIR, (-40, -86), (44, -20), k=.15, w=1.2)
    for k in range(9): a = -44+11*k; c.move_to(a*.7, -84+abs(a)*.25); c.curve_to(a*.9, -72, a-4, -60, a, -48); stroke(c, hexc("#5E4A44"), 1.4, .5)
GR = ((-98, -236), (-88, -150), (98, -236), (88, -150))
def golu(c, x, y, s, t, mood="dar", look=(0, 0), mouth=.4, J=GR, kinds=("relaxed", "relaxed"), shiver=0., tilt=0.):
    c.save(); c.translate(x+shiver*3*math.sin(t*44), y); c.scale(s, s)
    for d in (-1, 1):
        tube(c, [(d*27, -140), (d*29, -70), (d*29, -18)], [23, 18, 13], KID, 12, 1.4)
        form(c, [(d*29-14, -22), (d*29+14, -22), (d*36+17, -2), (d*34+10, 5), (d*29-15, 5), (d*29-17, -6)], KID[0], KID[1], (0, -22), (0, 6), w=1.3)
    form(c, [(-52, -168), (52, -168), (62, -84), (6, -80), (0, -116), (-6, -80), (-62, -84)], hexc("#7A5A3E"), hexc("#2E1C10"), (-50, -160), (60, -80), k=.06, w=1.5)
    def f():
        for k in (-2, -1, 1, 2): c.move_to(k*15, -240); c.curve_to(k*17, -200, k*22, -160, k*24, -118); stroke(c, MUST[2], 3, .3)
        soft(c, -26, -280, 28, 36, MUST[0], .7); soft(c, 56, -200, 22, 90, MUST[2], .7)
    c.rectangle(-18, -352, 36, 34); rgba(c, KID[2]); c.fill()
    form(c, [(-20, -338), (-58, -328), (-70, -300), (-58, -220), (-70, -116), (70, -116), (58, -220), (70, -300), (58, -328), (20, -338), (0, -326)], mix(MUST[1], MUST[0], .4), mix(MUST[1], MUST[2], .5), (-60, -330), (66, -130), k=.12, w=1.7, inside=f)
    line(c, [(0, -322), (0, -262)], MUST[2], 4)
    for (sx, el, wr, kd, d) in ((-56, J[0], J[1], kinds[0], -1), (56, J[2], J[3], kinds[1], 1)):
        tube(c, [el, ((el[0]+wr[0])/2, (el[1]+wr[1])/2), wr], [15, 13, 10], KID, 10, 1.4); m.hand(c, *wr, math.atan2(wr[1]-el[1], wr[0]-el[0])+math.pi/2, KID, kd, .85, d)
        tube(c, [(sx, -306), ((sx+el[0])/2, (-306+el[1])/2), el], [21, 20, 18], MUST, 12, 1.5)
    c.translate(0, -396); c.scale(1.1, 1.1); c.rotate(tilt+.02*math.sin(t*2)); _golu_face(c, t, mood, look, mouth); c.restore()

def maa(c, x, y, s, t, mood="calm", sit=False, **k): p.maa(c, x, y+(m.SIT*s if sit else 0), s, t, pose="stand", mood=mood, who="maa_ap", sit=sit, **k)
def claw(c, x, y, s, rot=0.):
    """Her long-nailed hand, draped over something from behind."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for fx, L in ((-39, 62), (-13, 84), (14, 88), (39, 68)):
        tube(c, [(fx*.8, 4), (fx, L*.5), (fx*1.04, L)], [13, 11.5, 9], DEAD, 9, 1.4)
        form(c, [(fx-7, L-2), (fx+1, L-9), (fx+9, L-2), (fx+4, L+40)], hexc("#4A3A44"), hexc("#0A0508"), (0, L), (0, L+40), k=.12, w=1)
    form(c, [(-48, -14), (-20, -34), (22, -34), (50, -12), (48, 18), (0, 26), (-46, 18)], DEAD[0], DEAD[2], (-40, -30), (50, 26), w=1.5)
    for fx in (-22, 2, 25): c.move_to(fx*.7, -22); c.curve_to(fx*.7+4, -10, fx-3, 0, fx, 12); stroke(c, hexc("#4A4A66"), 2.4, .6)
    c.restore()
def _dadi_face(c, t, turn, smile):
    """New corpse face: sunken black sockets, pin-point pupils, a mouth that opens too wide."""
    li, ba, da = hexc("#C4BCAE"), hexc("#8C8480"), hexc("#3C3440"); dx = -13*turn; j = 26*smile
    P0 = [(-46, -34), (-50, -4), (-38, 18), (-36, 40+j*.5), (-18, 66+j), (0, 72+j), (18, 66+j), (36, 40+j*.5), (38, 18), (50, -4), (46, -34), (26, -66), (-26, -66)]
    form(c, P0, li, da, (-40, -60), (46, 80), w=1.6, blobs=[(-16, -44, 34, 18, li, .7), (-34, 26, 14, 20, da, .75), (34, 26, 14, 20, da, .85), (-33, 4, 14, 8, li, .7), (33, 4, 14, 8, li, .4)])
    c.save(); m.smooth(c, P0); c.clip(); c.translate(dx, 0)
    for k in range(4): c.move_to(-26+2*k, -46+7*k); c.curve_to(-8, -51+7*k, 8, -49+7*k, 26-2*k, -46+7*k); stroke(c, da, 1.5, .6)
    for a, b in (((-40, -40), (-30, -14)), ((38, -44), (30, -20)), ((40, 8), (28, 30))): c.move_to(*a); c.curve_to(a[0]+6, a[1]+8, b[0]-6, b[1]-6, *b); stroke(c, hexc("#5A5A80"), 1.6, .55)
    for d in (-1, 1):
        ex = d*20; soft(c, ex, -4, 22, 21, hexc("#0A0408"), 1); soft(c, ex, -3, 17, 16, hexc("#0A0408"), 1)
        c.save(); c.translate(ex, -3); c.scale(11.5, 9.5); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); rgba(c, hexc("#F3EFD8")); c.fill()
        for a in (-9, 9): line(c, [(ex+a, -4), (ex+a*.6, -2), (ex+a*.35, -5)], hexc("#B02020"), 1)
        circle(c, ex-5*turn, -3, 2.7, hexc("#050204")); c.move_to(ex-13, -9); c.curve_to(ex-6, -15, ex+6, -15, ex+13, -9); stroke(c, hexc("#1A0E14"), 2.6)
        for k in range(2): c.move_to(ex-12, 13+5*k); c.curve_to(ex-4, 18+5*k, ex+4, 18+5*k, ex+12, 12+5*k); stroke(c, da, 1.5, .7)
        form(c, [(d*7, -21), (d*18, -27), (d*36, -31), (d*20, -22)], hexc("#EDEDF0"), hexc("#8C8E9C"), (0, -30), (0, -18), w=.6); circle(c, d*4, 23, 2.6, hexc("#120808"))
    soft(c, 5, 10, 6, 16, da, .7); soft(c, -2, 8, 3.5, 16, li, .8)
    w, y = 20+15*smile, 38; q = 9*smile
    M = [(-w, y-q), (-w*.5, y-1), (0, y+1), (w*.5, y-1), (w, y-q), (w*.72, y+12+j*.7), (0, y+18+j*1.05), (-w*.72, y+12+j*.7)]
    m.smooth(c, M); rgba(c, hexc("#0C0306")); c.fill_preserve(); c.save(); c.clip(); soft(c, 0, y+20+j, 18, 12, hexc("#6A1420"), .9)
    for x, h in ((-24, 9), (-13, 15), (-3, 10), (9, 17), (21, 9)): form(c, [(x-4.5, y-12), (x+4.5, y-12), (x+3.6, y+h*.75), (x, y+h), (x-3.6, y+h*.7)], hexc("#EADFB4"), hexc("#8A7440"), (0, y-6), (0, y+h), k=.05, w=.8)
    for x, h in ((-15, 11), (1, 14), (14, 10)): form(c, [(x-4, y+24+j), (x+4, y+24+j), (x+3, y+16+j-h*.5), (x-3, y+17+j-h*.5)], hexc("#D8CB9A"), hexc("#7A6638"), (0, y+10+j), (0, y+24+j), k=.05, w=.8)
    c.restore(); m.smooth(c, M); stroke(c, hexc("#4A2430"), 2.4)
    for d in (-1, 1): c.move_to(d*11, 22); c.curve_to(d*28, 24, d*(w+7), 34, d*(w+5), 56+j*.6); stroke(c, da, 2, .75)
    c.restore()
def _hair(c, t, back):
    w1, w2 = hexc("#F0F0F4"), hexc("#7E8294"); sw = 7*math.sin(t*1.7)
    if back:
        form(c, [(0, -88), (46, -74), (66, -20), (76, 70), (92+sw, 190), (60+sw, 300), (30, 250), (0, 270), (-34, 248), (-66+sw, 310), (-94+sw, 180), (-76, 70), (-66, -20), (-46, -74)], w2, hexc("#34364A"), (0, -80), (0, 300), w=1.2)
        for k in range(-9, 10): c.move_to(k*4, -80); c.curve_to(k*9, -20, k*9.5, 90, k*9+sw+6*math.sin(k*2.1), 235+40*math.sin(k*1.7)); stroke(c, w1 if k % 2 else hexc("#5A5E72"), 2.2, .6)
    else:
        for d in (-1, 1):
            form(c, [(0, -76), (d*22, -80), (d*50, -58), (d*62, -10), (d*58, 60), (d*66+sw, 150), (d*50+sw, 215), (d*46, 120), (d*47, 40), (d*46, -14), (d*32, -44), (d*8, -62)], w1, w2, (0, -80), (0, 200), w=1.1)
            for k in range(5): c.move_to(d*(4+3*k), -74); c.curve_to(d*(30+4*k), -66, d*(48+3*k), -20, d*(48+2.4*k)+sw*.6, 90+22*k); stroke(c, hexc("#6E7286") if k % 2 else (1, 1, 1), 1.4, .6)
        for a, b, e in ((-10, -26, -14), (12, 8, 26), (24, 34, 30)): c.move_to(a*.4, -74); c.curve_to(a, -40, b, 0, e+sw*.5, 62); stroke(c, w1, 2, .85)   # strands across her face
def dadi(c, x, y, s, t, turn=0., smile=.6, J=((-150, -520), (-158, -318), (150, -520), (158, -318)), claws=(1, 1), lean=0.):
    """Her corpse in the torn funeral sheet. Arms hang down to the knees."""
    L, B, Dk = KAFAN; sw = 8*math.sin(t*1.6)
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(s, s); c.save(); c.translate(0, -790); c.scale(1.12, 1.12); _hair(c, t, True); c.restore()
    for d in (-1, 1):                                      # bare grey feet, the snapped red thread on the toes
        tube(c, [(d*36, -130), (d*38, -20)], [17, 14], DEAD, 9, 1.3); form(c, [(d*38-15, -24), (d*38+15, -24), (d*46+20, 0), (d*42+12, 9), (d*38-16, 9), (d*38-18, -4)], DEAD[0], DEAD[2], (0, -24), (0, 10), w=1.3)
        line(c, [(d*47-12, -3), (d*47+13, -2)], hexc("#D81E1E"), 5); c.move_to(d*55, 0); c.curve_to(d*80, -12, d*74, 26, d*112, 14+4*math.sin(t*3)); stroke(c, hexc("#D81E1E"), 5)
    hem = [(112+sw, -66), (92+sw, -34), (74, -78), (52, -26), (30, -70), (8, -22), (-16, -74), (-40, -30), (-62, -80), (-86+sw, -36), (-112+sw, -72)]
    def f():
        for k in range(-5, 6): c.move_to(k*9, -640); c.curve_to(k*13, -460, k*17, -250, k*20+sw*.6, -40); stroke(c, Dk, 5, .4); c.move_to(k*9-6, -640); c.curve_to(k*13-6, -460, k*17-6, -250, k*20-6+sw*.6, -40); stroke(c, (1, 1, 1), 2.4, .3)
        soft(c, 84, -380, 40, 340, Dk, .9); soft(c, 0, -60, 130, 70, hexc("#4A3A30"), .8); soft(c, -34, -560, 34, 80, (1, 1, 1), .4); soft(c, 26, -330, 34, 44, hexc("#6A5A48"), .45)
    G = [(-30, -716), (-76, -704), (-92, -668), (-74, -560), (-66, -450), (-88, -270)]
    def body(): form(c, G+hem[::-1]+[(88, -270), (66, -450), (74, -560), (92, -668), (76, -704), (30, -716)], mix(B, L, .7), mix(B, Dk, .6), (-90, -600), (110, -200), k=.1, w=1.8, inside=f)
    body(); form(c, [(-30, -720), (0, -664), (30, -720), (17, -760), (-17, -760)], DEAD[1], DEAD[2], (0, -760), (0, -670), w=1)
    for d in (-1, 1): line(c, [(d*7, -752), (d*9, -700)], DEAD[2], 3, .7); c.move_to(d*4, -686); c.curve_to(d*16, -700, d*30, -704, d*46, -702); stroke(c, DEAD[2], 3, .7)
    for d, e, w, on in ((-1, J[0], J[1], claws[0]), (1, J[2], J[3], claws[1])):
        tube(c, [(d*80, -676), ((d*80+e[0])/2+d*4, (-676+e[1])/2), e, ((e[0]+w[0])/2, (e[1]+w[1])/2), w], [21, 17, 14, 13, 10], DEAD, 13, 1.5); soft(c, e[0], e[1], 13, 13, DEAD[2], .5)
        form(c, [(d*52, -712), (d*88, -704), (d*112, -650), (d*128, -590), (d*112, -606), (d*106, -574), (d*92, -604), (d*74, -580), (d*66, -650)], L, Dk, (-90, -700), (120, -580), k=.08, w=1.5)
        if on: claw(c, w[0], w[1]+6, .74, math.atan2(w[1]-e[1], w[0]-e[0])-math.pi/2)
    c.save(); c.translate(0, -790); c.rotate(-.16*turn+.05*math.sin(t*1.3)); c.scale(1.18, 1.18); _dadi_face(c, t, turn, smile); _hair(c, t, False); c.restore(); c.restore()
def cut(c, fn, x, y, tq, seed=0, h=1000, w=330, s=1., edge=6): pc.piece(c, fn, x, y, tq, seed=seed, sway=.006, edge=edge, bbox=(x-w*s, y-h*s, 2*w*s, (h+60)*s))
