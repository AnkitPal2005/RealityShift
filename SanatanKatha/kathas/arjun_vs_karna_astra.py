"""Divya Rahasya Cinematic Showdown: Arjun vs Karna - Karna Parva (18.0s, Music + SFX only).

Cinematic vertical framing (close-ups + large-scale action, zero tiny zoomed-out stick figures):
  0.0-2.5s : Diagonal split-screen face-off: Karna (top, fiery gold) vs Arjun + Shri Krishna (bottom, electric blue)
  2.5-6.0s : Wide Divyastra Clash: ornate chariot prows & blazing energy beams collide dead-center
  6.0-10.0s: Ground-level close-up: giant ornate wheel sunk in mud, Karna kneeling & straining to lift it
 10.0-13.5s: Shri Krishna with Sudarshan Chakra commands -> Arjun releases blazing golden Anjalika Astra
 13.5-15.8s: Close-up impact: Anjalika strikes Karna's neck in a golden divine burst; Karna drops to knees
 15.8-18.0s: Radiant Shri Krishna Abhaya darshan + 1 = DHARMA | 2 = UNFAIR poll + seamless loop
"""

import math
from pathlib import Path
import subprocess
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo
import numpy as np

from core.katha import *  # noqa: F401,F403
from core.engine import (  # noqa: E402
    FPS,
    H,
    OUT_DIR,
    SR,
    W,
    circle,
    clamp,
    ease_in_out,
    ease_out_back,
    glow,
    hexc,
    lerp,
    line,
    march_music,
    rrect,
    sfx_bank,
    text,
    write_wav,
)
from core.devta import bow, divine_arrow, gem, hill, sky, stars  # noqa: E402
from kathas.daadi_morpankh import kanha_light  # noqa: E402
from kathas.eklavya_krishna import sparkle_burst as _sparkle  # noqa: E402
from longform.mahabharat_3_shrap import (  # noqa: E402
    _adult_head,
    _anat_arm,
    _anat_leg,
    _grad_poly,
    adult_krishna,
)

TOPIC = "ARJUN VS KARNA CINEMATIC KARNA PARVA"
DUR = 18.0
BPM = 114
GROUND_Y = 1280

SAFF = hexc("#FF9933")
CYAN = hexc("#38BDF8")
GREEN = hexc("#22C55E")
RED = hexc("#EF4444")
WHITE = (1.0, 1.0, 1.0)
SILVER = hexc("#CBD5E1")

_FIRST = []


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def warrior_archer(ctx, x, y, s, t, who="arjun", pose="bow", flip=False, mood="angry"):
    """7-head realistic Arjun / Karna rig with flowing cape, sculpted armor, and bow/lift poses."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)

    is_arjun = who == "arjun"
    skin = hexc("#D89E72")
    armor_t = hexc("#1E3A8A") if is_arjun else hexc("#FFD54F")
    armor_b = hexc("#0F172A") if is_arjun else hexc("#B8860B")
    dhoti_t = hexc("#F8FAFC") if is_arjun else hexc("#991B1B")
    dhoti_b = hexc("#CBD5E1") if is_arjun else hexc("#450A0A")
    cape_c = hexc("#0284C7") if is_arjun else hexc("#DC2626")

    # Flowing war cape behind shoulders
    wave = math.sin(t * 7.0) * 18
    ctx.move_to(-65, -700)
    ctx.line_to(-155, -260 + wave)
    ctx.line_to(-75, -240 + wave * 0.5)
    ctx.line_to(20, -680)
    ctx.close_path()
    ctx.set_source_rgba(*cape_c, 0.88)
    ctx.fill()

    if pose == "kneel":
        # Kneeling pose beside sunken wheel
        _anat_leg(ctx, -35, -310, -85, -160, -110, -14, skin)
        _anat_leg(ctx, 35, -310, 75, -180, 35, -14, skin)
        _grad_poly(ctx, [(-64, -330), (64, -330), (84, -120), (-84, -120)], dhoti_t, dhoti_b, 0, -330, 0, -120, k=0.1)
        ty_off = 115
    else:
        for sx in (-34, 34):
            _anat_leg(ctx, sx, -430, sx + (6 if sx > 0 else -6), -230, sx + (8 if sx > 0 else -8), -14, skin)
        _grad_poly(ctx, [(-64, -445), (64, -445), (72, -135), (-72, -135)], dhoti_t, dhoti_b, 0, -445, 0, -135, k=0.1)
        ty_off = 0

    ctx.save()
    ctx.translate(0, ty_off)
    if not is_arjun:
        glow(ctx, 0, -580, 175, GOLD, 0.32)

    _grad_poly(ctx, [(-90, -700), (-38, -726), (38, -726), (90, -700), (62, -445), (-62, -445)],
               armor_t, armor_b, -50, -720, 60, -445, k=0.1)
    line(ctx, [(-62, -445), (62, -445)], GOLD, 10)

    Ls, Rs = (-90, -685), (90, -685)
    if pose == "bow":
        _anat_arm(ctx, *Rs, 150, -670, 215, -660, skin)
        _anat_arm(ctx, *Ls, -40, -640, 82, -660, skin)
        bow(ctx, 215, -830, -490, 56, string_x=82, string_y=-660)
        divine_arrow(ctx, 82, -660, 0.0, 200, t)
    elif pose == "shot":
        _anat_arm(ctx, *Rs, 155, -670, 220, -660, skin)
        _anat_arm(ctx, *Ls, -55, -620, -10, -640, skin)
        bow(ctx, 215, -830, -490, 56, string_x=215, string_y=-660)
    elif pose == "lift":
        # Both arms straining forward/down gripping the sunken chariot wheel
        _anat_arm(ctx, *Rs, 145, -595, 205, -510, skin)
        _anat_arm(ctx, *Ls, 95, -575, 195, -495, skin)
    else:
        _anat_arm(ctx, *Ls, -110, -565, -90, -455, skin)
        _anat_arm(ctx, *Rs, 110, -565, 90, -455, skin)

    _adult_head(ctx, t, skin, hexc("#1B1412"), mood=mood, tilak=True, beard=False)
    _grad_poly(ctx, [(-44, -858), (-34, -924), (0, -965), (34, -924), (44, -858)], GOLD, hexc("#B8860B"), 0, -965, 0, -858, k=0.08)
    gem(ctx, 0, -908, 8, CYAN if is_arjun else RED)
    ctx.restore()
    ctx.restore()


def ornate_wheel(ctx, x, y, r, rot=0.0):
    """Large detailed 12-spoke golden chariot wheel."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    circle(ctx, 0, 0, r, hexc("#4A2511"))
    ctx.arc(0, 0, r, 0, math.tau)
    ctx.set_source_rgb(*GOLD)
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.arc(0, 0, r * 0.78, 0, math.tau)
    ctx.set_source_rgb(*hexc("#92400E"))
    ctx.set_line_width(6)
    ctx.stroke()
    for i in range(12):
        a = i * math.pi / 6
        line(ctx, [(0, 0), (math.cos(a) * r, math.sin(a) * r)], GOLD, 6)
    circle(ctx, 0, 0, r * 0.18, GOLD)
    ctx.restore()


def chariot_prow(ctx, x, y, s, t, is_arjun=True, flip=False):
    """Carved golden chariot prow entering from screen edge."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    body_c = "#7F1D1D" if is_arjun else "#4C1D95"
    # Flag pole
    wave = math.sin(t * 10) * 14
    line(ctx, [(-130, -140), (-130, -520)], GOLD, 7)
    ctx.move_to(-130, -515)
    ctx.line_to(-270, -485 + wave)
    ctx.line_to(-240, -440 + wave * 0.7)
    ctx.line_to(-130, -430)
    ctx.close_path()
    ctx.set_source_rgb(*(SAFF if is_arjun else RED))
    ctx.fill()
    # Ornate chariot body
    ctx.move_to(-240, -40)
    ctx.line_to(-220, -210)
    ctx.line_to(130, -185)
    ctx.line_to(165, -40)
    ctx.close_path()
    ctx.set_source_rgb(*hexc(body_c))
    ctx.fill_preserve()
    ctx.set_line_width(7)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()
    ctx.restore()
    ornate_wheel(ctx, x - (30 if not flip else -30) * s, y - 55 * s, 72 * s, t * (5 if not flip else -5))


def battlefield_bg(ctx, t):
    sky(ctx, hexc("#120920"), hexc("#4A1B2E"), hexc("#9A3D20"), mid_at=0.55)
    stars(ctx, t, n=50, a=0.55)
    hill(ctx, -80, 1080, W + 160, 240, hexc("#2A1322"))
    hill(ctx, -80, 1140, W + 160, 190, hexc("#1A0B15"))
    g = cairo.LinearGradient(0, GROUND_Y - 20, 0, H + 80)
    for at, c in ((0.0, "#4A2515"), (1.0, "#1A0D08")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, GROUND_Y - 20, W + 160, H - GROUND_Y + 100)
    ctx.fill()


def banner(ctx, title, sub, col=GOLD):
    rrect(ctx, 75, 85, 930, 145, 24)
    ctx.set_source_rgba(0.06, 0.03, 0.05, 0.90)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*col)
    ctx.stroke()
    text(ctx, title, W / 2, 140, 50, col, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=6)
    text(ctx, sub, W / 2, 196, 32, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=4)


def draw_frame_raw(ctx, t):
    sx = math.sin(t * 60) * 18 * math.exp(-(t - 4.2) * 4.5) if 4.2 <= t <= 5.4 else 0.0
    sy = math.cos(t * 50) * 14 * math.exp(-(t - 4.2) * 4.5) if 4.2 <= t <= 5.4 else 0.0
    ctx.save()
    ctx.translate(sx, sy)

    if t < 2.5:
        # Scene 1: Dramatic Split-Screen Face-Off (large 0.88 scale!)
        u = ease_out_back(clamp(t / 0.8))
        # Top half: Fiery crimson/gold for Karna
        sky(ctx, hexc("#2B0A10"), hexc("#6E1818"), hexc("#B45309"), mid_at=0.4)
        glow(ctx, 540, 540, 320, GOLD, 0.30)
        warrior_archer(ctx, lerp(W + 220, 580, u), 1040, 0.86, t, who="karna", pose="bow", flip=True)
        # Bottom half: Deep electric blue for Arjun + Shri Krishna
        ctx.save()
        ctx.move_to(0, 960)
        ctx.line_to(W, 860)
        ctx.line_to(W, H)
        ctx.line_to(0, H)
        ctx.close_path()
        ctx.clip()
        sky(ctx, hexc("#08142B"), hexc("#1E3A8A"), hexc("#0F172A"), mid_at=0.72)
        kanha_light(ctx, 290, 1280, t, a=0.75)
        adult_krishna(ctx, 280, 1780, 0.82, t, pose="bless")
        warrior_archer(ctx, lerp(-220, 620, u), 1820, 0.86, t, who="arjun", pose="bow", flip=False)
        ctx.restore()
        # Glowing diagonal slash
        line(ctx, [(0, 960), (W, 860)], GOLD, 10, 0.95)
        banner(ctx, "ARJUN VS KARNA", "MAHABHARAT FINAL BATTLE!", GOLD)

    elif t < 6.0:
        # Scene 2: Wide Chariot Divyastra Clash
        battlefield_bg(ctx, t)
        chariot_prow(ctx, 180, GROUND_Y, 0.95, t, is_arjun=True)
        chariot_prow(ctx, 900, GROUND_Y, 0.95, t, is_arjun=False, flip=True)
        adult_krishna(ctx, 110, GROUND_Y - 125, 0.54, t, pose="bless")
        warrior_archer(ctx, 250, GROUND_Y - 125, 0.56, t, who="arjun", pose="shot" if t > 3.1 else "bow")
        warrior_archer(ctx, 830, GROUND_Y - 125, 0.56, t, who="karna", pose="shot" if t > 3.1 else "bow", flip=True)
        mu = clamp((t - 3.1) / 1.1)
        if 0 < mu < 1:
            divine_arrow(ctx, lerp(360, 520, mu), 830, 0.0, 230, t, trail=1.0)
            divine_arrow(ctx, lerp(720, 560, mu), 830, math.pi, 230, t, trail=1.0)
        if t >= 4.2:
            eu = clamp((t - 4.2) / 1.2)
            glow(ctx, 540, 830, 320 * eu + 80, GOLD, (1.0 - eu * 0.55) * 0.95)
            sparkle_burst(ctx, 540, 830, eu, n=20, r=320)
        banner(ctx, "DIVYASTRA CLASH!", "BRAHMANDA VS BHARGAVASTRA!", RED)

    elif t < 10.0:
        # Scene 3: Ground-level CLOSE-UP of Karna kneeling & straining to lift giant sunken wheel!
        battlefield_bg(ctx, t)
        sink = ease_in_out(clamp((t - 6.0) / 0.9)) * 48
        # Tilted chariot rear corner on right
        ctx.save()
        ctx.translate(880, GROUND_Y + sink)
        ctx.rotate(-0.16)
        rrect(ctx, -180, -240, 360, 180, 12)
        ctx.set_source_rgb(*hexc("#4C1D95"))
        ctx.fill_preserve()
        ctx.set_line_width(7)
        ctx.set_source_rgb(*GOLD)
        ctx.stroke()
        ctx.restore()
        # Giant 175px ornate wheel sunk in mud!
        ornate_wheel(ctx, 730, GROUND_Y - 30 + sink * 0.5, 175, rot=-0.35 + math.sin(t * 14) * 0.03)
        # Mud mound covering bottom of wheel
        ctx.move_to(500, GROUND_Y + 20)
        ctx.line_to(610, GROUND_Y - 48)
        ctx.line_to(840, GROUND_Y - 42)
        ctx.line_to(960, GROUND_Y + 20)
        ctx.close_path()
        ctx.set_source_rgb(*hexc("#3B1E0E"))
        ctx.fill()
        # Large Karna (0.82 scale) kneeling on left, leaning toward wheel and gripping it!
        warrior_archer(ctx, 410, GROUND_Y + 10, 0.82, t, who="karna", pose="lift", flip=False, mood="sad")
        banner(ctx, "KARNA'S WHEEL SINKS!", "HE TRIES TO LIFT IT FROM MUD!", SAFF)

    elif t < 13.5:
        # Scene 4: Close-up Shri Krishna commands -> Arjun fires blazing golden Anjalika Astra!
        battlefield_bg(ctx, t)
        kanha_light(ctx, 320, 660, t, a=0.85)
        adult_krishna(ctx, 290, GROUND_Y, 0.84, t, pose="bless")
        warrior_archer(ctx, 640, GROUND_Y, 0.84, t, who="arjun", pose="shot" if t > 11.1 else "bow")
        mu = clamp((t - 11.1) / 1.5)
        if mu > 0:
            divine_arrow(ctx, lerp(760, 1180, mu), 740, 0.0, 260, t, trail=1.0)
        banner(ctx, "SHRI KRISHNA SIGNALS!", "ARJUN FIRES ANJALIKA ASTRA!", GOLD)

    elif t < 15.8:
        # Scene 5: Close-up Impact — Anjalika strikes Karna's neck; Karna collapses onto the ground!
        battlefield_bg(ctx, t)
        u = clamp((t - 13.5) / 1.1)
        ornate_wheel(ctx, 820, GROUND_Y - 10, 165, rot=-0.35)
        ctx.move_to(600, GROUND_Y + 20); ctx.line_to(710, GROUND_Y - 44); ctx.line_to(930, GROUND_Y - 40); ctx.line_to(1040, GROUND_Y + 20)
        ctx.close_path(); ctx.set_source_rgb(*hexc("#3B1E0E")); ctx.fill()
        # Karna collapsing onto Kurukshetra soil (pivoting at knees/feet so full body stays in frame)
        fall_ang = lerp(0.0, -1.38, ease_in_out(clamp((u - 0.15) / 0.75)))
        ctx.save()
        ctx.translate(650, GROUND_Y + 20)
        ctx.rotate(fall_ang)
        warrior_archer(ctx, 0, 0, 0.78, t, who="karna", pose="kneel", flip=True, mood="sad")
        ctx.restore()
        if u < 0.35:
            divine_arrow(ctx, lerp(120, 620, u / 0.35), 860, 0.0, 240, t, trail=1.0)
        # Stylized crimson & gold strike flash + sparks at neck (non-graphic, YPP-safe)
        glow(ctx, 640, 860, 170 * u + 40, RED, (1.0 - u * 0.55) * 0.90)
        glow(ctx, 640, 860, 110 * u + 25, GOLD, (1.0 - u * 0.75) * 0.85)
        for i in range(10):
            ang = -0.8 + i * 0.36
            dist = u * (95 + (i % 3) * 35)
            circle(ctx, 640 + math.cos(ang) * dist, 860 + math.sin(ang) * dist + u * u * 60,
                   7 * (1.0 - u * 0.4), RED, a=(1.0 - u) * 0.95)
        banner(ctx, "STRUCK IN THE NECK!", "KARNA FALLS ON KURUKSHETRA!", RED)

    else:
        # Scene 6: Radiant Shri Krishna Darshan + Poll
        battlefield_bg(ctx, t)
        kanha_light(ctx, 540, 560, t, a=0.92)
        adult_krishna(ctx, 540, GROUND_Y - 20, 0.86, t, pose="bless")
        rrect(ctx, 90, 1270, 900, 230, 28)
        ctx.set_source_rgba(0.06, 0.03, 0.05, 0.95)
        ctx.fill_preserve()
        ctx.set_line_width(6)
        ctx.set_source_rgb(*GOLD)
        ctx.stroke()
        text(ctx, "FAIR OR UNFAIR?", W / 2, 1345, 58, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=7)
        text(ctx, "1 = DHARMA  |  2 = UNFAIR", W / 2, 1435, 52, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=6)
        banner(ctx, "COMMENT 1 OR 2!", "DIVYA RAHASYA", SAFF)

    text(ctx, "DIVYA RAHASYA", W / 2, 1780, 32, GOLD, a=0.75, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=3)
    ctx.restore()


def draw_frame(ctx, t):
    draw_frame_raw(ctx, t)
    if t >= 17.2:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_frame_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease_in_out((t - 17.2) / 0.75))


def build_audio(path: Path):
    n = int(SR * DUR)
    mix = march_music(DUR, bpm=BPM, seed=309) * 0.48
    bank = sfx_bank()

    def put(name, at, vol=0.60):
        sig = bank.get(name)
        if sig is None:
            return
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    put("whoosh", 0.10, 0.65)
    put("arrow", 3.10, 0.75)
    put("boom", 4.20, 0.90)
    put("thud", 6.20, 0.75)
    put("ghanti", 10.20, 0.70)
    put("arrow", 11.10, 0.80)
    put("boom", 13.75, 0.90)
    put("ghanti", 16.00, 0.65)

    peak = np.max(np.abs(mix))
    if peak > 0.92:
        mix *= 0.92 / peak
    write_wav(path, mix)


def thumbnail(ctx):
    draw_frame_raw(ctx, 1.2)
    rrect(ctx, 100, 770, 880, 210, 28)
    ctx.set_source_rgb(0.06, 0.03, 0.05)
    ctx.fill_preserve()
    ctx.set_line_width(7)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()
    text(ctx, "ARJUN VS KARNA", W / 2, 845, 64, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=8)
    text(ctx, "FAIR OR UNFAIR?", W / 2, 925, 48, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=6)


def main():
    out_shorts = OUT_DIR / "shorts"
    out_prev = OUT_DIR / "preview"
    work = OUT_DIR / "work" / "arjun_vs_karna_astra"
    out_shorts.mkdir(parents=True, exist_ok=True)
    out_prev.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)

    raw = work / "raw.mp4"
    aud = work / "audio.wav"
    final = out_shorts / "arjun_vs_karna_astra_short.mp4"
    thumb_path = out_prev / "arjun_vs_karna_astra_thumb.png"

    build_audio(aud)

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", str(raw),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(FPS * DUR)):
        draw_frame(ctx, f / FPS)
        proc.stdin.write(surf.get_data())
    proc.stdin.close()
    proc.wait()

    subprocess.run([
        "ffmpeg", "-y", "-i", str(raw), "-i", str(aud),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final),
    ], check=True)

    tsurf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    thumbnail(cairo.Context(tsurf))
    tsurf.write_to_png(str(thumb_path))
    print(f"DONE: {final}")
    print(f"THUMB: {thumb_path}")


if __name__ == "__main__":
    main()
