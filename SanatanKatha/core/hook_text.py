"""Big Roman hook line for the first ~3 s of a Short (AGENTS.md #23). After that only subtitles stay on screen."""

from core.engine import CAPTION_FONT, clamp, hexc, text, text_width

WHITE = (1.0, 1.0, 1.0)
GOLD = hexc("#FFD54F")


def hook_text(ctx, t, top, bottom, hold=2.8, fade=0.3, y=268, max_w=940):
    """Two short lines at the top (fully visible at t = 0 so the cover frame and the loop carry it)."""
    a = 1.0 - clamp((t - hold) / fade)
    if a <= 0:
        return
    ctx.push_group()
    for s, yy, size, c in ((top, y, 100, WHITE), (bottom, y + 112, 116, GOLD)):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, yy, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
