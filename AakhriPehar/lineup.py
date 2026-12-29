"""All the characters side by side: python lineup.py"""
import patra as P, cairo, pathlib
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1900, 1160); c = cairo.Context(s); c.set_source_rgb(.13, .16, .27); c.paint(); y = 1080
for x, f in ((190, lambda: P.aadmi(c, 190, y, 1, 1, "dada_ap")), (520, lambda: P.maa(c, 520, y, 1, 1, "sad")), (860, lambda: P.aadmi(c, 860, y, 1, 1, "papa_ap", "dar")), (1190, lambda: P.golu(c, 1190, y, 1.25, 1)), (1600, lambda: P.dadi(c, 1600, y, 1.05, 1, 0, .8))):
    P.pc.cutout(c, f, edge=6)
s.write_to_png(str(pathlib.Path(__file__).with_name("lineup.png")))
