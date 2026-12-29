import sys, math, subprocess, os
from concurrent.futures import ProcessPoolExecutor
from scenes import R, T, frame
FPS = 24
def job(i): return bytes(frame(i/FPS).get_data())
if __name__ == "__main__":
    if sys.argv[1:] == ["sheet"]:
        import cairo
        ts = [1, T["B"]+1, T["B2"]+1, T["C"]+1.6, T["D"]+2, T["pull"]-.2, T["pull"]+.25, T["06"]+1, T["F"]+1.5, T["hand"]+.1, T["hand"]+2.5, T["H"]+1, T["10"]+.2, T["end"]-.1]
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 7*290, 2*515); c = cairo.Context(s)
        with ProcessPoolExecutor(7) as ex: im = list(ex.map(job, [int(t*FPS) for t in ts]))
        for k, b in enumerate(im):
            a = cairo.ImageSurface.create_for_data(bytearray(b), cairo.FORMAT_RGB24, 1080, 1920); c.save(); c.translate(k % 7*290, k//7*515); c.scale(286/1080, 286/1080); c.set_source_surface(a); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
        s.write_to_png(sys.argv[0].replace("render.py", "")+"sheet.png"); sys.exit()
    n = math.ceil(T["end"]*FPS); out = R/"ep02_dadi_ki_aakhri_raat.mp4"
    p = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr0","-s","1080x1920","-r",str(FPS),"-i","-","-i",str(R/"mix.wav"),"-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","44100","-af","loudnorm=I=-14:TP=-1.5","-movflags","+faststart","-shortest",str(out)], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(11) as ex:
        for k in range(0, n, 48):
            for b in ex.map(job, range(k, min(n, k+48))): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
