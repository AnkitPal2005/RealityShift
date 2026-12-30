"""render_ep.py NN sheet [t...] | render_ep.py NN | render_ep.py NN cover t [y]"""
import sys, math, subprocess, importlib.util, pathlib, time
from concurrent.futures import ProcessPoolExecutor
A = pathlib.Path(__file__).resolve().parent; EP = sys.argv[1]; FPS = 24
sys.path.insert(0, str(A)); sp = importlib.util.spec_from_file_location("sc", A/f"ep{EP}/scenes.py"); sc = importlib.util.module_from_spec(sp); sp.loader.exec_module(sc); T, R = sc.T, sc.R
def job(i): return bytes(sc.frame(i/FPS).get_data())
def small(t):
    import cairo
    a = sc.frame(t); s = cairo.ImageSurface(cairo.FORMAT_RGB24, 300, 533); c = cairo.Context(s); c.scale(300/1080, 300/1080); c.set_source_surface(a); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); return bytes(s.get_data()), s.get_stride()
if __name__ == "__main__":
    import cairo
    if "sheet" in sys.argv:
        ts = [float(x) for x in sys.argv[3:]] or sc.STILLS; n = 7; s = cairo.ImageSurface(cairo.FORMAT_RGB24, n*304, math.ceil(len(ts)/n)*537); c = cairo.Context(s)
        with ProcessPoolExecutor(7) as ex: im = list(ex.map(small, ts))
        for k, (b, st) in enumerate(im): c.set_source_surface(cairo.ImageSurface.create_for_data(bytearray(b), cairo.FORMAT_RGB24, 300, 533, st), k % n*304, k//n*537); c.paint()
        s.write_to_png(str(R/"sheet.png")); sys.exit()
    if "cover" in sys.argv:
        s = sc.frame(float(sys.argv[3])); c = cairo.Context(s); y = int(sys.argv[4]) if len(sys.argv) > 4 else 1420
        sc.pc.label(c, 540, y, ["DADI KI", "AAKHRI RAAT"], 1, red=("AAKHRI RAAT",), size=104); sc.pc.label(c, 540, y+160, [f"PART {int(EP)}"], 1, red=(), size=110); s.write_to_png(str(R/f"cover_part{int(EP)}.png")); sys.exit()
    n = math.ceil(T["end"]*FPS); out = R/f"ep{EP}_dadi_ki_aakhri_raat.mp4"; t0 = time.time()
    p = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr0","-s","1080x1920","-r",str(FPS),"-i","-","-i",str(R/"mix.wav"),"-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","44100","-af","loudnorm=I=-14:TP=-1.5","-movflags","+faststart","-shortest",str(out)], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(11) as ex:
        for k in range(0, n, 48):
            for b in ex.map(job, range(k, min(n, k+48))): p.stdin.write(b)
            print(f"{min(n, k+48)*100//n}% {time.time()-t0:.0f}s", flush=True)
    p.stdin.close(); sys.exit(p.wait())
