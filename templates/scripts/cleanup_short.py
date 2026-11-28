"""Delete the junk a finished short leaves in the studio (user rule 2026-11-28: run after EVERY delivery, no asking).
usage: python scripts/cleanup_short.py <name>
Deletes: studio/.cache/remotion-tmp/* (Remotion's throw-away bundle copies), studio/.cache/tmp/*, studio/out/<name>/
(stills, sheets, proxies, the pre-mux render). Keeps: node_modules, .venv, model caches, studio/<name>/ (voice, audio)
and src/videos/<name>/ (the code), so a fix round can re-render. Refuses while a render runs, or when the library
folder is missing a deliverable (then the short is not delivered yet)."""
import os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skillpaths as P

name = sys.argv[1]
need = ["final.mp4", "captions.srt", "SCRIPT.md", "POST.md", "POST.txt", "thumb_9x16.jpg"]
missing = [f for f in need if not (P.LIBRARY / name / f).exists()]
if missing:
    sys.exit(f"not cleaning: {P.LIBRARY / name} is missing {', '.join(missing)}")
busy = subprocess.run(["pgrep", "-f", "remotion|chrome-headless-shell"], capture_output=True, text=True).stdout.strip()
if busy:
    sys.exit("not cleaning: a Remotion render or browser is still running")


def size(p):
    return sum(f.stat().st_size for f in p.rglob("*") if f.is_file()) if p.exists() else 0


targets = [*(P.CACHE / "remotion-tmp").glob("*"), *(P.CACHE / "tmp").glob("*"), P.STUDIO / "out" / name]
freed = 0
for t in targets:
    if not t.exists(): continue
    freed += size(t) if t.is_dir() else t.stat().st_size
    shutil.rmtree(t) if t.is_dir() else t.unlink()
print(f"cleaned {name}: freed {freed / 1e9:.1f} GB")
