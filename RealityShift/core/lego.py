"""Lego template: the frame of a Short split into interchangeable pieces.

A story picks one option per slot:

    LEGO = {"header": "radar", "caption": "chip", "transition": "scan", "palette": "amber", "ending": "prompt"}

and draws through lego.compose(story, idx, tl) (or lego.frame_maker(story) for engine.make_frame). The scene
illustrations stay the story's own; only the frame around them comes from here. policy.py reads LEGO and blocks:
  - the same full combination as any of the last COMBO_LOOKBACK Shorts,
  - one option used in the same slot MAX_PIECE_RUN + 1 Shorts in a row,
  - fewer than MIN_SLOTS_CHANGED slots changed from the previous Short.

Options (add one or two a week, see the content calendar):
  header      intel  - red bar + "// INTEL FILE" + FILE n/N (Chicken's Neck)
              radar  - mini radar scope with a live sweep + "TRACKING // TGT n" + segmented progress bar
  caption     typewriter - Hinglish chunk types itself into a dark box with a block cursor (Chicken's Neck)
              chip   - every word pops in as its own pill, hot words filled with their colour
              speech - dialogue bubble with the speaker's name tag; a caption starts with "M|" (Major Saab) or
                       "G|" (Gappu) to pick the speaker, words pop in one by one (Siachen, 12 Nov)
  transition  shutter - two black plates part from the middle (Chicken's Neck)
              scan   - a bright scan line sweeps left to right and uncovers the new scene
  palette     intel  - teal-green HUD on near-black (Chicken's Neck)
              amber  - amber radar phosphor on warm black
              glacier - ice blue on deep night navy, warm yellow highlights (Siachen, 12 Nov)
              khaki  - archival olive-khaki on dark field green, brick-red alerts (HF-24 Marut, 23 Nov)
  (16 Dec, full-frame art: FULL_BLEED = True + header clean, caption plain, transition fade; figures from figures.py)
  (23 Dec, paper cut-out Shorts: core/papercut.py, torn-paper labels carry the text)
              header paper - torn-paper REALITY SHIFT tag + torn scene ticks
              caption none - no subtitles; the scene's torn-paper labels carry the words
              transition tear - a dark paper sheet torn away upward
              palette kraft - brown kraft paper, black ink, brick-red, mustard
              ending paper - torn-paper question card + a paper arrow at the comment button
              ending paperpoll - question + two torn-paper option slips that bob in turn
  ending      poll   - HAAN / NAA poll card + COMMENT KARO bubble (Chicken's Neck)
              prompt - question card with a typing comment field and an arrow at the comment button
"""

import math

import cairo
import numpy as np

from core import engine
from core.engine import (CAPTION_FONT, H, PUNCT, W, circle, clamp, ease_in_out, ease_out_back, ease_out_cubic, hexc,
                    line, rgba, rrect, text, text_width, vignette)

MONO = "Consolas"
CAP_TOP, CAP_BOTTOM = 1150, 1250      # caption band, every caption style stays inside it
UI_CLEAR = H - 400                    # bottom 400px stay dark for the Shorts UI
SLOTS = ("header", "caption", "transition", "palette", "ending")

PALETTES = {
    "kraft": {"ui": hexc("#E8D2A0"), "panel": (0.10, 0.07, 0.04), "alert": hexc("#D8281E"), "hi": hexc("#FFD93B"),
              "ink": (1, 1, 1), "paper": hexc("#F2E2BE")},
    "intel": {"ui": hexc("#7FD6B8"), "panel": (0.01, 0.02, 0.03), "alert": hexc("#FF3B3B"), "hi": hexc("#FFC83D"),
              "ink": (1, 1, 1)},
    "amber": {"ui": hexc("#FFB347"), "panel": (0.035, 0.022, 0.01), "alert": hexc("#FF4D2E"), "hi": hexc("#FFE07A"),
              "ink": hexc("#FFF4E0")},
    "glacier": {"ui": hexc("#9FE3FF"), "panel": (0.01, 0.025, 0.055), "alert": hexc("#FF4D6D"), "hi": hexc("#FFD84D"),
                "ink": (1, 1, 1)},
    "khaki": {"ui": hexc("#CFC58A"), "panel": (0.022, 0.026, 0.016), "alert": hexc("#E2483A"), "hi": hexc("#FFD166"),
              "ink": hexc("#F6F1E1")},
}


# ============================================================ headers

def header_intel(ctx, idx, n, tl, dur, pal):
    rrect(ctx, 60, 70, 14, 50, 4)
    rgba(ctx, pal["alert"])
    ctx.fill()
    text(ctx, "REALITY SHIFT", 92, 95, 36, pal["ink"], a=0.9, anchor="l")
    text(ctx, "// INTEL FILE", 380, 95, 28, pal["ui"], font=MONO, a=0.75, anchor="l")
    if int(tl * 2) % 2 == 0:
        circle(ctx, W - 250, 95, 10, pal["alert"])
    text(ctx, f"FILE {idx + 1:02d}/{n:02d}", W - 70, 95, 30, pal["ink"], font=MONO, a=0.8, anchor="r")
    line(ctx, [(60, 140), (W - 60, 140)], pal["ui"], 1.5, 0.3)


def header_radar(ctx, idx, n, tl, dur, pal):
    cx, cy, r = 104, 104, 40
    circle(ctx, cx, cy, r, pal["panel"], 0.9)
    for k in (1.0, 0.62, 0.28):
        ctx.arc(cx, cy, r * k, 0, math.tau)
        rgba(ctx, pal["ui"], 0.55 if k == 1.0 else 0.3)
        ctx.set_line_width(2)
        ctx.stroke()
    ang = tl * 3.2 + idx * 1.3
    for k in range(12):  # sweep with a fading trail
        a0 = ang - k * 0.07
        ctx.move_to(cx, cy)
        ctx.arc(cx, cy, r, a0 - 0.07, a0)
        ctx.close_path()
        rgba(ctx, pal["ui"], 0.5 * (1 - k / 12))
        ctx.fill()
    bx, by = cx + 0.6 * r * math.cos(1.1 + idx), cy + 0.6 * r * math.sin(1.1 + idx)
    circle(ctx, bx, by, 5, pal["alert"], 0.5 + 0.5 * math.sin(tl * 9))
    text(ctx, "REALITY SHIFT", 166, 88, 36, pal["ink"], a=0.92, anchor="l")
    text(ctx, f"TRACKING // TGT {idx + 1:02d}", 166, 126, 24, pal["ui"], font=MONO, a=0.8, anchor="l")
    seg, gap = 46, 10
    x0 = W - 60 - n * seg - (n - 1) * gap
    for k in range(n):
        x = x0 + k * (seg + gap)
        rrect(ctx, x, 98, seg, 12, 4)
        rgba(ctx, pal["ui"], 0.22)
        ctx.fill()
        fill = 1.0 if k < idx else (clamp(tl / max(dur, 0.1)) if k == idx else 0.0)
        if fill > 0:
            rrect(ctx, x, 98, seg * fill, 12, 4)
            rgba(ctx, pal["hi"] if k == idx else pal["ui"], 0.95)
            ctx.fill()
    line(ctx, [(60, 168), (W - 60, 168)], pal["ui"], 1.5, 0.25)


def header_clean(ctx, idx, n, tl, dur, pal):
    """Only a small channel name, so the painted scene keeps the whole screen (16 Dec)."""
    text(ctx, "REALITY SHIFT", W / 2, 96, 32, (1, 1, 1), a=0.8, stroke=(0, 0, 0), stroke_w=5)


def header_paper(ctx, idx, n, tl, dur, pal):
    """Torn-paper channel tag top-left and one torn tick per scene (23 Dec, paper cut-out Shorts)."""
    from core import papercut as pc
    pc.paper_label(ctx, 250, 104, ["REALITY", "SHIFT"], red=("SHIFT",), size=40, bg=pal.get("paper", (0.95, 0.92, 0.84)), rot=-0.03, seed=3)
    x0 = W - 60 - n * 34
    for k in range(n):
        rrect(ctx, x0 + k * 34, 92 + (6 if k == idx else 0) * 0, 24, 24 if k == idx else 14, 3)
        rgba(ctx, pal["alert"] if k == idx else pal.get("paper", (0.95, 0.92, 0.84)), 0.95 if k <= idx else 0.5)
        ctx.fill()


def header_paper_stamp(ctx, idx, n, tl, dur, pal):
    """Centered torn-paper channel stamp with dot progress."""
    from core import papercut as pc
    pc.paper_label(ctx, 240, 102, ["REALITY", "SHIFT"], red=("SHIFT",), size=38, bg=pal["hi"], rot=0.02, seed=7)
    x0 = W - 60 - n * 30
    for k in range(n):
        circle(ctx, x0 + k * 30 + 10, 102, 9 if k == idx else 6, pal["alert"] if k == idx else pal["ui"], 0.95 if k <= idx else 0.4)


def header_paper_tag(ctx, idx, n, tl, dur, pal):
    """Torn-paper tag with thin progress strip."""
    from core import papercut as pc
    pc.paper_label(ctx, 250, 104, ["REALITY", "SHIFT"], red=("REALITY",), size=40, bg=pal.get("paper", (0.95, 0.92, 0.84)), rot=-0.02, seed=9)
    rrect(ctx, 520, 96, 480, 12, 4)
    rgba(ctx, pal["ui"], 0.25)
    ctx.fill()
    rrect(ctx, 520, 96, 480 * ((idx + clamp(tl / max(dur, 0.1))) / max(1, n)), 12, 4)
    rgba(ctx, pal["alert"], 0.95)
    ctx.fill()


HEADERS = {"intel": header_intel, "radar": header_radar, "clean": header_clean, "paper": header_paper,
           "paper_stamp": header_paper_stamp, "paper_tag": header_paper_tag}


# ============================================================ captions

def _current(sc, tl):
    cur = None
    for i, (start, _) in enumerate(sc["captions"]):
        if tl >= start - 0.03:
            cur = i
    return None if cur is None else sc["captions"][cur]


def caption_typewriter(ctx, sc, tl, accent, pal, hot):
    """The current Hinglish chunk types itself into a dark box with a block cursor."""
    cur = _current(sc, tl)
    if cur is None:
        return
    start, cap = cur
    shown = int(math.ceil(len(cap) * clamp((tl - start + 0.03) / 0.16)))
    size = 78
    words = cap.split(" ")
    ws = [text_width(ctx, w, size, font=CAPTION_FONT, bold=False) for w in words]
    gap = size * 0.28
    fit = min(1.0, 900 / (sum(ws) + gap * (len(ws) - 1)))
    h = CAP_BOTTOM - CAP_TOP
    rrect(ctx, 50, CAP_TOP, W - 100, h, 14)
    rgba(ctx, pal["panel"], 0.86)
    ctx.fill()
    ctx.rectangle(50, CAP_TOP, 12, h)
    rgba(ctx, accent)
    ctx.fill()
    ctx.save()
    ctx.translate(100, CAP_TOP + h / 2)
    ctx.scale(fit, fit)
    x, left = 0.0, shown
    for w, ww in zip(words, ws):
        if left <= 0:
            break
        part = w[:left]
        c = hot.get(w.strip(PUNCT + "."), pal["ink"])
        text(ctx, part, x, 0, size, c, font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=8)
        x += (text_width(ctx, part, size, font=CAPTION_FONT, bold=False) if len(part) < len(w) else ww + gap)
        left -= len(w) + 1
    if shown < len(cap) or int(tl * 3) % 2 == 0:
        ctx.rectangle(x + 6, -size * 0.42, size * 0.38, size * 0.84)
        rgba(ctx, accent, 0.9)
        ctx.fill()
    ctx.restore()


def caption_chip(ctx, sc, tl, accent, pal, hot):
    """Every word of the current chunk pops in as its own pill; hot words are filled with their colour."""
    cur = _current(sc, tl)
    if cur is None:
        return
    start, cap = cur
    size, pad, gap, ch = 72, 20, 14, 100
    words = cap.split(" ")
    ws = [text_width(ctx, w, size, font=CAPTION_FONT, bold=False) + 2 * pad for w in words]
    total = sum(ws) + gap * (len(ws) - 1)
    fit = min(1.0, 980 / total)
    cy = (CAP_TOP + CAP_BOTTOM) / 2
    ctx.save()
    ctx.translate(W / 2, cy)
    ctx.scale(fit, fit)
    x = -total / 2
    for k, (w, ww) in enumerate(zip(words, ws)):
        u = tl - start + 0.03 - 0.06 * k
        if u < 0:
            break
        pop = ease_out_back(u / 0.2)
        c = hot.get(w.strip(PUNCT + "."))
        ctx.save()
        ctx.translate(x + ww / 2, 0)
        ctx.scale(pop, pop)
        rrect(ctx, -ww / 2, -ch / 2, ww, ch, ch / 2)
        rgba(ctx, c if c else pal["panel"], 0.95 if c else 0.88)
        ctx.fill_preserve()
        rgba(ctx, c if c else accent, 1.0 if c else 0.7)
        ctx.set_line_width(4)
        ctx.stroke()
        text(ctx, w, 0, 2, size, (0.04, 0.03, 0.02) if c else pal["ink"], font=CAPTION_FONT, bold=False)
        ctx.restore()
        x += ww + gap
    ctx.restore()


SPEAKERS = {"M": ("MAJOR SAAB", hexc("#9CC65A"), 300), "G": ("GAPPU", hexc("#FFC23D"), 760)}   # name, colour, x


def split_speaker(cap):
    """'G|ARRE BAS?' -> ('G', 'ARRE BAS?'); a caption without a speaker prefix -> (None, cap)."""
    if len(cap) > 2 and cap[1] == "|" and cap[0] in SPEAKERS:
        return cap[0], cap[2:]
    return None, cap


def caption_speech(ctx, sc, tl, accent, pal, hot):
    """Dialogue bubble: the speaker's name tag sits on the bubble's edge on their side, the tail points up at
    them, and the words pop in one by one."""
    cur = _current(sc, tl)
    if cur is None:
        return
    start, cap = cur
    who, cap = split_speaker(cap)
    name, col, sx = SPEAKERS.get(who, ("", accent, W / 2))
    size, gap = 70, 20
    words = cap.split(" ")
    ws = [text_width(ctx, w, size, font=CAPTION_FONT, bold=False) for w in words]
    total = sum(ws) + gap * (len(ws) - 1)
    fit = min(1.0, 880 / total)
    u = tl - start + 0.03
    pop = ease_out_back(clamp(u / 0.18))
    x0, x1, y0, y1 = 50, W - 50, CAP_TOP, CAP_BOTTOM
    ctx.save()
    ctx.translate(sx, y0)
    ctx.scale(1, pop)
    ctx.translate(-sx, -y0)
    ctx.move_to(sx - 34, y0 + 2)          # tail up toward the speaker
    ctx.line_to(sx, y0 - 46)
    ctx.line_to(sx + 34, y0 + 2)
    ctx.close_path()
    rgba(ctx, col)
    ctx.fill()
    rrect(ctx, x0, y0, x1 - x0, y1 - y0, 24)
    rgba(ctx, pal["panel"], 0.92)
    ctx.fill_preserve()
    rgba(ctx, col)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    if name:                               # name tag on the top edge, speaker's side
        nw = text_width(ctx, name, 30, font=MONO) + 34
        nx = clamp(sx - nw / 2, x0 + 20, x1 - 20 - nw)
        rrect(ctx, nx, y0 - 22, nw, 40, 12)
        rgba(ctx, col)
        ctx.fill()
        text(ctx, name, nx + nw / 2, y0 - 2, 30, (0.03, 0.03, 0.05), font=MONO)
    ctx.save()
    ctx.translate(W / 2, (y0 + y1) / 2 + 6)
    ctx.scale(fit, fit)
    x = -total / 2
    for k, (w, ww) in enumerate(zip(words, ws)):
        uk = u - 0.05 * k
        if uk < 0:
            break
        a = clamp(uk / 0.08)
        c = hot.get(w.strip(PUNCT + "."), pal["ink"])
        text(ctx, w, x, -6 * (1 - ease_out_cubic(clamp(uk / 0.15))), size, c, font=CAPTION_FONT, bold=False,
             anchor="l", a=a, stroke=(0, 0, 0), stroke_w=8)
        x += ww + gap
    ctx.restore()


def caption_plain(ctx, sc, tl, accent, pal, hot):
    """Big outlined words straight on the picture, no box (16 Dec)."""
    cur = _current(sc, tl)
    if cur is None:
        return
    start, cap = cur
    size, gap = 92, 24
    words = cap.split(" ")
    ws = [text_width(ctx, w, size, font=CAPTION_FONT, bold=False) for w in words]
    total = sum(ws) + gap * (len(ws) - 1)
    fit = min(1.0, 960 / total)
    u = tl - start + 0.03
    ctx.save()
    ctx.translate(W / 2, CAP_BOTTOM + 30)
    k = fit * (0.86 + 0.14 * ease_out_back(clamp(u / 0.18)))
    ctx.scale(k, k)
    x = -total / 2
    for w, ww in zip(words, ws):
        c = hot.get(w.strip(PUNCT + "."), (1, 1, 1))
        text(ctx, w, x + 3, 6, size, (0, 0, 0), font=CAPTION_FONT, bold=False, anchor="l", a=0.55, stroke=(0, 0, 0), stroke_w=20)
        text(ctx, w, x, 0, size, c, font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=13)
        x += ww + gap
    ctx.restore()


def caption_none(ctx, sc, tl, accent, pal, hot):
    """No subtitles (paper cut-out Shorts): the scene's own torn-paper labels carry the words."""


CAPTIONS = {"typewriter": caption_typewriter, "chip": caption_chip, "speech": caption_speech, "plain": caption_plain,
            "none": caption_none, "paper_none": caption_none, "paper_off": caption_none}


# ============================================================ transitions

def transition_shutter(ctx, tl, accent, pal):
    u = ease_out_cubic(tl / 0.32)
    if u >= 1:
        return
    cover = (1 - u) * H / 2
    ctx.rectangle(0, 0, W, cover)
    ctx.rectangle(0, H - cover, W, cover)
    rgba(ctx, (0.0, 0.0, 0.0))
    ctx.fill()
    for y in (cover, H - cover):
        line(ctx, [(0, y), (W, y)], accent, 18, 0.35 * (1 - u))
        line(ctx, [(0, y), (W, y)], (1, 1, 1), 4, 0.9 * (1 - u))


def transition_scan(ctx, tl, accent, pal):
    u = ease_in_out(tl / 0.38)
    if u >= 1:
        return
    x = -40 + u * (W + 80)
    ctx.rectangle(x, 0, W - x, H)
    rgba(ctx, pal["panel"])
    ctx.fill()
    for gx in range(0, W, 60):  # the uncovered grid ahead of the line
        if gx > x:
            line(ctx, [(gx, 0), (gx, H)], pal["ui"], 1, 0.12)
    for gy in range(0, H, 60):
        line(ctx, [(max(x, 0), gy), (W, gy)], pal["ui"], 1, 0.12)
    g = cairo.LinearGradient(x - 160, 0, x, 0)
    g.add_color_stop_rgba(0, *accent, 0)
    g.add_color_stop_rgba(1, *accent, 0.45)
    ctx.rectangle(x - 160, 0, 160, H)
    ctx.set_source(g)
    ctx.fill()
    line(ctx, [(x, 0), (x, H)], accent, 22, 0.45)
    line(ctx, [(x, 0), (x, H)], (1, 1, 1), 5, 0.95)


def transition_fade(ctx, tl, accent, pal):
    """Short dip from black: a film cut."""
    if tl < 0.16:
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, (0, 0, 0), 0.75 * (1 - tl / 0.16))
        ctx.fill()


def transition_tear(ctx, tl, accent, pal):
    """A dark paper sheet is torn away upward (never a blank first frame)."""
    from core import papercut as pc
    pc.tear_in(ctx, tl)


def transition_paper_rip(ctx, tl, accent, pal):
    from core import papercut as pc
    pc.tear_in(ctx, tl, col="#1A1412", seed=31)


def transition_paper_fold(ctx, tl, accent, pal):
    from core import papercut as pc
    pc.tear_in(ctx, tl, col="#101824", seed=41)


TRANSITIONS = {"shutter": transition_shutter, "scan": transition_scan, "fade": transition_fade, "tear": transition_tear,
               "paper_rip": transition_paper_rip, "paper_fold": transition_paper_fold}


# ============================================================ endings (drawn by the story's last scene)

def ending_poll(ctx, t, u, uc, pal, question=("?",), options=("HAAN", "NAA"), y=560, **_):
    """Poll card: question, two options that pulse, then a COMMENT KARO bubble once uc > 0."""
    pop = ease_out_back(u / 0.35)
    ctx.save()
    ctx.translate(540, y)
    ctx.scale(pop, pop)
    rrect(ctx, -440, -330, 880, 640, 26)
    rgba(ctx, pal["panel"], 0.95)
    ctx.fill_preserve()
    rgba(ctx, pal["hi"])
    ctx.set_line_width(5)
    ctx.stroke()
    text(ctx, "POLL", -380, -270, 34, pal["hi"], font=MONO, anchor="l")
    for k, q in enumerate(question[:2]):
        text(ctx, q, 0, -190 + 90 * k, 84, pal["ink"] if k == 0 else pal["hi"], font=CAPTION_FONT, bold=False)
    for k, (opt, c) in enumerate(zip(options, (hexc("#138808"), pal["alert"]))):
        oy = 20 + k * 130
        hl = 0.5 + 0.5 * math.sin(t * 5 + k * math.pi)
        rrect(ctx, -360, oy - 50, 720, 100, 50)
        rgba(ctx, c, 0.18 + 0.2 * hl * clamp(uc / 0.3))
        ctx.fill_preserve()
        rgba(ctx, c)
        ctx.set_line_width(4)
        ctx.stroke()
        circle(ctx, -300, oy, 22, c)
        text(ctx, opt, -250, oy + 2, 64, pal["ink"], font=CAPTION_FONT, bold=False, anchor="l")
    if uc > 0:
        k = ease_out_back(uc / 0.3)
        ctx.save()
        ctx.translate(250, 290)
        ctx.scale(k, k)
        rrect(ctx, -200, -50, 400, 100, 30)
        ctx.move_to(-120, 50)
        ctx.line_to(-150, 90)
        ctx.line_to(-80, 50)
        rgba(ctx, pal["hi"])
        ctx.fill()
        text(ctx, "COMMENT KARO", 0, 2, 50, (0.05, 0.05, 0.05), font=CAPTION_FONT, bold=False)
        ctx.restore()
    ctx.restore()


def ending_prompt(ctx, t, u, uc, pal, question=("?",), suggestions=("...",), y=600, **_):
    """Question card with a comment field that types suggestions in turn; an arrow points at the comment button."""
    pop = ease_out_back(u / 0.35)
    ctx.save()
    ctx.translate(540, y)
    ctx.scale(pop, pop)
    rrect(ctx, -450, -300, 900, 560, 30)
    rgba(ctx, pal["panel"], 0.95)
    ctx.fill_preserve()
    rgba(ctx, pal["ui"])
    ctx.set_line_width(5)
    ctx.stroke()
    text(ctx, "> AAPKI BAARI", -390, -245, 34, pal["ui"], font=MONO, anchor="l")
    for k, q in enumerate(question[:2]):
        text(ctx, q, 0, -150 + 95 * k, 86, pal["ink"] if k == 0 else pal["hi"], font=CAPTION_FONT, bold=False)
    rrect(ctx, -390, 60, 780, 120, 24)  # the comment field
    rgba(ctx, (0, 0, 0), 0.6)
    ctx.fill_preserve()
    rgba(ctx, pal["hi"] if uc > 0 else pal["ui"], 0.9)
    ctx.set_line_width(4)
    ctx.stroke()
    if uc > 0:
        per = 1.1
        idx = int(uc / per) % len(suggestions)
        s = suggestions[idx]
        shown = s[:int(math.ceil(len(s) * clamp(((uc % per) - 0.05) / 0.45)))]
        tw = text(ctx, shown, -350, 120, 60, pal["ink"], font=CAPTION_FONT, bold=False, anchor="l") if shown else 0
    else:
        tw = text(ctx, "Comment likho...", -350, 120, 52, pal["ui"], font=CAPTION_FONT, bold=False, a=0.45,
                  anchor="l") * 0
    if int(t * 3) % 2 == 0:
        ctx.rectangle(-344 + tw, 92, 6, 56)
        rgba(ctx, pal["hi"])
        ctx.fill()
    ctx.restore()
    if uc > 0:  # arrow toward the Shorts comment button on the right edge
        k = ease_out_cubic(uc / 0.4)
        bob = 10 * math.sin(t * 6)
        x0, y0 = 930, y + 330
        x1, y1 = lerp_pt(x0, 1010, k), lerp_pt(y0, y + 500, k) + bob
        line(ctx, [(x0, y0), (x1, y1)], pal["hi"], 12)
        ang = math.atan2(y1 - y0, x1 - x0)
        ctx.move_to(x1 + 34 * math.cos(ang), y1 + 34 * math.sin(ang))
        for da in (2.4, -2.4):
            ctx.line_to(x1 + 30 * math.cos(ang + da), y1 + 30 * math.sin(ang + da))
        ctx.close_path()
        rgba(ctx, pal["hi"])
        ctx.fill()
        text(ctx, "COMMENT", x0 - 20, y0 - 2, 44, pal["hi"], font=CAPTION_FONT, bold=False, anchor="r",
             stroke=(0, 0, 0), stroke_w=8)


def lerp_pt(a, b, u):
    return a + (b - a) * u


def _paper_card(ctx, w, h, col, seed=5):
    import random
    r = random.Random(seed)
    pts = [(-w / 2 + w * i / 16, -h / 2 + r.uniform(-7, 7)) for i in range(17)]
    pts += [(w / 2 + r.uniform(-7, 7), -h / 2 + h * i / 10) for i in range(1, 10)]
    pts += [(w / 2 - w * i / 16, h / 2 + r.uniform(-7, 7)) for i in range(17)]
    pts += [(-w / 2 + r.uniform(-7, 7), h / 2 - h * i / 10) for i in range(1, 10)]
    for dx, dy, c, a in ((12, 14, (0.04, 0.02, 0.01), 0.5), (-5, -5, (0.98, 0.96, 0.90), 1.0), (0, 0, col, 1.0)):
        ctx.move_to(pts[0][0] + dx, pts[0][1] + dy)
        for x, y in pts[1:]:
            ctx.line_to(x + dx, y + dy)
        ctx.close_path()
        rgba(ctx, c, a)
        ctx.fill()


def _paper_arrow(ctx, t, uc, pal, y):
    if uc <= 0:
        return
    k = ease_out_cubic(clamp(uc / 0.4))
    bob = 10 * math.sin(t * 6)
    x0, y0 = 900, y + 300
    x1, y1 = x0 + (1000 - x0) * k, y0 + 170 * k + bob
    for w, c in ((20, (0.98, 0.96, 0.90)), (12, pal["alert"])):
        line(ctx, [(x0, y0), (x1, y1)], c, w)
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x1 + 40 * math.cos(ang), y1 + 40 * math.sin(ang))
    for da in (2.4, -2.4):
        ctx.line_to(x1 + 34 * math.cos(ang + da), y1 + 34 * math.sin(ang + da))
    ctx.close_path()
    rgba(ctx, pal["alert"])
    ctx.fill()
    from core import papercut as pc
    pc.paper_label(ctx, x0 - 150, y0 - 40, ["COMMENT", "KARO"], red=("KARO",), size=46, bg=pal["hi"], rot=0.04, seed=9)


def ending_paper(ctx, t, u, uc, pal, question=("?",), suggestions=("...",), y=600, **_):
    """Torn-paper question card that drops in; suggestion slips pop in turn; paper arrow to the comment button."""
    from core import papercut as pc
    k = ease_out_cubic(clamp(pc.step(u) / 0.3))
    ctx.save()
    ctx.translate(540, y - (1 - k) * 300)
    ctx.rotate(-0.025 + 0.06 * (1 - k))
    _paper_card(ctx, 900, 520, pal.get("paper", (0.95, 0.92, 0.84)))
    for i, q in enumerate(question[:2]):
        text(ctx, q, 0, -140 + 100 * i, 88, (0.08, 0.06, 0.05) if i == 0 else pal["alert"], font=CAPTION_FONT, bold=False)
    if uc > 0:
        idx = int(uc / 1.1) % len(suggestions)
        pc.paper_label(ctx, 0, 150, suggestions[idx].split(" "), size=58, bg=pal["hi"], rot=0.02 * (1 if idx % 2 else -1),
                       seed=11 + idx)
    ctx.restore()
    _paper_arrow(ctx, t, uc, pal, y)


def ending_paperpoll(ctx, t, u, uc, pal, question=("?",), options=("A", "B"), y=600, **_):
    """Question on a torn card + two torn-paper option slips that bob in turn."""
    from core import papercut as pc
    k = ease_out_cubic(clamp(pc.step(u) / 0.3))
    ctx.save()
    ctx.translate(540, y - (1 - k) * 300)
    ctx.rotate(0.02)
    _paper_card(ctx, 900, 560, pal.get("paper", (0.95, 0.92, 0.84)), seed=7)
    for i, q in enumerate(question[:2]):
        text(ctx, q, 0, -170 + 96 * i, 84, (0.08, 0.06, 0.05) if i == 0 else pal["alert"], font=CAPTION_FONT, bold=False)
    for i, opt in enumerate(options[:2]):
        on = uc > 0 and int(t * 2) % 2 == i
        pc.paper_label(ctx, 0, 70 + 130 * i + (-8 if on else 0), [opt], size=64,
                       bg=pal["hi"] if on else (0.98, 0.96, 0.90), rot=(-0.04 if i == 0 else 0.03), seed=13 + i)
    ctx.restore()
    _paper_arrow(ctx, t, uc, pal, y)


ENDINGS = {"poll": ending_poll, "prompt": ending_prompt, "paper": ending_paper, "paperpoll": ending_paperpoll}
OPTIONS = {"header": HEADERS, "caption": CAPTIONS, "transition": TRANSITIONS, "palette": PALETTES, "ending": ENDINGS}


# ============================================================ assembly

def palette(story):
    return PALETTES[story.LEGO["palette"]]


def ending(story, ctx, t, u, uc, **kw):
    """Draw the story's chosen ending piece; u = time since the card appears, uc = time since the comment ask."""
    if u > 0:
        ENDINGS[story.LEGO["ending"]](ctx, t, u, uc, palette(story), **kw)


def compose(story, idx, tl, drift=14, push=0.04):
    sc = engine.SCENES[idx]
    spec = story.SPEC[idx]
    lego, pal = story.LEGO, palette(story)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    zoom = 1.0 + push * tl / sc["dur"]
    ctx.save()
    ctx.translate(W / 2 + drift * math.sin(tl * 0.5 + idx), H * 0.4)
    ctx.scale(zoom, zoom)
    ctx.translate(-W / 2, -H * 0.4)
    sc["obj"].draw(ctx, tl, sc["dur"])
    ctx.restore()
    vignette(ctx)
    if getattr(story, "FULL_BLEED", False):   # the scene paints its own ground down to the bottom edge
        g = cairo.LinearGradient(0, CAP_BOTTOM, 0, H)
        g.add_color_stop_rgba(0, *pal["panel"], 0)
        g.add_color_stop_rgba(1, *pal["panel"], 0.55)
        ctx.rectangle(0, CAP_BOTTOM, W, H)
        ctx.set_source(g)
        ctx.fill()
    else:
        g = cairo.LinearGradient(0, CAP_BOTTOM + 20, 0, UI_CLEAR)
        g.add_color_stop_rgba(0, *pal["panel"], 0)
        g.add_color_stop_rgba(1, *pal["panel"], 0.95)
        ctx.rectangle(0, CAP_BOTTOM + 20, W, H)
        ctx.set_source(g)
        ctx.fill()
        ctx.rectangle(0, UI_CLEAR, W, H - UI_CLEAR)
        rgba(ctx, pal["panel"], 0.95)
        ctx.fill()
    HEADERS[lego["header"]](ctx, idx, len(story.SPEC), tl, sc["dur"], pal)
    CAPTIONS[lego["caption"]](ctx, sc, tl, spec["accent"], pal, story.HOT)
    if idx:
        TRANSITIONS[lego["transition"]](ctx, tl, spec["accent"], pal)
    return surf


def frame_maker(story):
    def make_frame(t: float) -> np.ndarray:
        scenes = engine.SCENES
        idx = max(i for i, s in enumerate(scenes) if t >= s["start"] or i == 0)
        surf = compose(story, idx, t - scenes[idx]["start"])
        surf.flush()
        buf = np.ndarray((H, W, 4), dtype=np.uint8, buffer=surf.get_data())
        return buf[:, :, 2::-1].copy()
    return make_frame


def combo(lego: dict) -> str:
    return "/".join(lego[s] for s in SLOTS)
