# Story + picture study of style references (STORY_GUIDE.md): word-timed transcript, sentence rates, cuts, contact sheets.
# usage: python scripts/ref_story_study.py <folder with mp4s> <out dir>   (edit `names` to match the file names)
import sys, os, json, subprocess, re, numpy as np
from PIL import Image, ImageDraw
SRC = sys.argv[1]; OUT = sys.argv[2]
names = {"Grave":"What the Grave","Coaster":"This Shape","Sea":"DEADLIEST Sea","Paraguay":"Paraguay","Balkans":"BALKANS"}
files = {k: os.path.join(SRC, f) for f in os.listdir(SRC) for k, v in names.items() if v in f}
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
def frames(p, fps, w, h):
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"fps={fps},scale={w}:{h}:flags=area","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
def sheet(p, times, out, cols=6, lab=None):
    w, h = 180, 320
    S = Image.new("RGB", (w*cols, h*((len(times)+cols-1)//cols)), "black")
    for i, t in enumerate(times):
        raw = subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.2f}","-i",p,"-frames:v","1","-vf",f"scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
        if len(raw) < w*h*3: continue
        im = Image.frombytes("RGB", (w, h), raw[:w*h*3]); d = ImageDraw.Draw(im)
        d.rectangle((0,0,60,14), fill="black"); d.text((3,2), f"{t:.1f}s", fill="yellow")
        S.paste(im, ((i%cols)*w, (i//cols)*h))
    S.save(out, quality=80)
for k, p in sorted(files.items()):
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
    aud = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32).copy()
    segs, _ = m.transcribe(aud, word_timestamps=True, language="en")
    W = [{"w": w.word.strip(), "s": round(w.start,2), "e": round(w.end,2)} for s in segs for w in s.words if w.word.strip()]
    json.dump(W, open(f"{OUT}/{k}_words.json","w"))
    # sentences
    sents, cur = [], []
    for w in W:
        cur.append(w)
        if re.search(r"[.!?]$", w["w"]): sents.append(cur); cur = []
    if cur: sents.append(cur)
    lines = []
    for s in sents:
        n = len(s); d = max(.01, s[-1]["e"]-s[0]["s"])
        lines.append(f"[{s[0]['s']:6.2f}-{s[-1]['e']:6.2f}] {n:2d}w {n/d:4.1f}w/s  " + " ".join(x["w"] for x in s))
    # picture: frame change at 90x160, 10 fps
    F = frames(p, 10, 90, 160).astype(np.float32)
    diff = np.abs(np.diff(F, axis=0)).mean(axis=(1,2,3))
    med = np.median(diff); cuts = [round((i+1)/10,1) for i in np.where((diff > max(25, 4*med)))[0]]
    # merge cuts closer than 0.3 s
    mc = []
    for c in cuts:
        if not mc or c - mc[-1] > .3: mc.append(c)
    def wordat(t):
        near = [w for w in W if abs(w["s"]-t) < .5]
        return near[0]["w"] if near else "-"
    lum = F.mean(axis=(1,2,3))
    sp = [x for x in W]; last = W[-1]["e"] if W else 0
    n = len(W); speech = sum(w["e"]-w["s"] for w in W)
    f5 = [w for w in W if w["s"] < 3.0]
    summ = {"dur": round(dur,2), "words": n, "wps_overall": round(n/max(1,(W[-1]["e"]-W[0]["s"])),2) if W else 0,
            "first_word_s": W[0]["s"] if W else None, "words_first_3s": len(f5), "first3s": " ".join(w["w"] for w in f5),
            "tail_after_last_word": round(dur-last,2), "sentences": len(sents),
            "mean_words_per_sentence": round(np.mean([len(s) for s in sents]),1), "median_wps": round(float(np.median([len(s) for s in sents])),1),
            "cuts": len(mc), "cuts_per_min": round(len(mc)/dur*60,1), "cut_times": [f"{c}:{wordat(c)}" for c in mc],
            "median_frame_change": round(float(med),2), "moving_frames_pct(>3)": round(float((diff>3).mean()*100),1),
            "first_frame_lum": round(float(lum[0]),1), "biggest_change_at_pct": round(float((np.argmax(diff)+1)/10/dur*100),1)}
    with open(f"{OUT}/{k}_story.txt","w") as fh:
        fh.write(json.dumps(summ, indent=1)+"\n\n"+"\n".join(lines)+"\n")
    # contact sheets: whole video every 2 s; first 3 s every 0.25 s; around each cut
    sheet(p, list(np.arange(0, dur, 2.0)), f"{OUT}/{k}_sheet_all.jpg", cols=8)
    sheet(p, list(np.arange(0, 3.01, .25)), f"{OUT}/{k}_sheet_hook.jpg", cols=7)
    print(k, "done", summ["cuts"], "cuts", flush=True)
