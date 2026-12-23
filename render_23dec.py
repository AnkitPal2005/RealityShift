"""Render every 23 Dec 2026 Short from the KikiVoice files in SanatanKatha/voice_inbox/, start to finish.

    python render_23dec.py            # all Shorts not rendered yet
    python render_23dec.py --force    # re-render all of them
    python render_23dec.py pralay_missile walong_1962   # only these

For each Short: copy its voice to output/work/<short>/files/narrator.mp3, split it into scene clips
(make.py --kiki-split), re-cut with fixcut.py where MAPPING.md lists correct cut times, render
(make.py --engine files), and check the mp4. Two renders run at a time. Logs go to render_logs/.
Nothing in the scripts or settings is changed: a Short over 60 s is fine (make.py's LENGTH LOCK line is ignored).
"""
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INBOX = ROOT / "SanatanKatha" / "voice_inbox"
LOGS = ROOT / "render_logs"
PY = sys.executable

# file-name ending -> (project folder, short)
SHORTS = {
    "2063": ("RealityShift", "pralay_missile"),
    "7571": ("RealityShift", "s400_sudarshan"),
    "3287": ("RealityShift", "rudra_helicopter"),
    "2026": ("RealityShift", "ins_nilgiri_p17a"),
    "8937": ("RealityShift", "pinaka_er_rocket"),
    "9140": ("RealityShift", "astra_mk2_missile"),
    "6548": ("RealityShift", "walong_1962"),
    "7454": ("RealityShift", "rezang_la_1962"),
    "1630": ("SanatanKatha", "kumbhakarna_neend"),
    "8423": ("SanatanKatha", "eklavya_drona"),
    "2171": ("SanatanKatha", "geeta_niyam_26_karm"),
    "6674": ("SanatanKatha", "geeta_niyam_25_waqt"),
    "8755": ("SanatanKatha", "geeta_niyam_24_himmat"),
    "4797": ("SanatanKatha", "geeta_niyam_23_akelapan"),
    "6560": ("SanatanKatha", "bhishma_vs_parashuram"),
    "5837": ("SanatanKatha", "parashuram_ram"),
}
NEEDS_FIXCUT = {"rudra_helicopter", "pralay_missile", "s400_sudarshan", "pinaka_er_rocket"}


def run(cmd, cwd, log):
    with open(log, "a", encoding="utf-8") as f:
        f.write(f"\n$ {' '.join(cmd)}  (in {cwd})\n")
        f.flush()
        return subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT,
                              env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"}).returncode


def mp4_of(proj, name):
    return ROOT / proj / "output" / "shorts" / f"{name}_short.mp4"


def duration(mp4):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              str(mp4)], capture_output=True, text=True).stdout.strip()
        return float(out)
    except (ValueError, FileNotFoundError):
        return None


def voice_for(suffix):
    hits = sorted(INBOX.glob(f"*-{suffix}.mp3"))
    return hits[0] if hits else None


def prepare(proj, name, voice, log):
    """Copy the voice in, split it, fix the known bad cuts. Returns an error string or None."""
    files = ROOT / proj / "output" / "work" / name / "files"
    files.mkdir(parents=True, exist_ok=True)
    (files / "narrator.mp3").write_bytes(voice.read_bytes())
    for old in files.glob("scene_*.wav"):
        old.unlink()
    if run([PY, "make.py", name, "--kiki-split"], ROOT / proj, log):
        return "voice split failed"
    if name in NEEDS_FIXCUT and run([PY, "fixcut.py", proj, name], ROOT, log):
        return "fixcut failed"
    return None


def render(proj, name, log):
    t0 = time.time()
    run([PY, "make.py", name, "--engine", "files"], ROOT / proj, log)   # exit 1 from LENGTH LOCK is expected
    d = duration(mp4_of(proj, name))
    mins = (time.time() - t0) / 60
    return (f"OK {d:.1f}s ({mins:.0f} min)" if d else "RENDER FAILED - see log")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    force = "--force" in sys.argv
    only = {a.removesuffix(".py") for a in sys.argv[1:] if not a.startswith("--")}
    LOGS.mkdir(exist_ok=True)
    jobs, result = [], {}
    for suffix, (proj, name) in SHORTS.items():
        if only and name not in only:
            continue
        if not force and not only and duration(mp4_of(proj, name)):
            result[name] = "already rendered (skipped)"
            continue
        voice = voice_for(suffix)
        if not voice:
            result[name] = f"NO VOICE (no *-{suffix}.mp3 in voice_inbox)"
            continue
        jobs.append((proj, name, voice))
    print(f"{len(jobs)} Shorts to render, logs in {LOGS}")

    def one(job):
        proj, name, voice = job
        log = LOGS / f"{name}.log"
        log.write_text("", encoding="utf-8")
        print(f"[start] {name}", flush=True)
        err = prepare(proj, name, voice, log)
        result[name] = err.upper() + " - see log" if err else render(proj, name, log)
        print(f"[done]  {name}: {result[name]}", flush=True)

    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(one, jobs))

    print("\n=== REPORT ===")
    for suffix, (proj, name) in SHORTS.items():
        if name in result:
            print(f"{name:26s} {result[name]}")
            kit = mp4_of(proj, name).with_name(f"{name}_short_upload.md")
            if kit.exists() and result[name].startswith(("OK", "already")):
                print(f"{'':26s} upload kit: {kit.relative_to(ROOT)}")
    failed = [n for n, r in result.items() if not r.startswith(("OK", "already"))]
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
