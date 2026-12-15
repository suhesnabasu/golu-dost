"""Ep26: trim inner pauses (>0.2 s -> 0.14 s) and gently speed lines (atempo) so the Short stays ~45 s. usage: fit_lines.py lines"""
import json, sys, subprocess, numpy as np, soundfile as sf
LD = sys.argv[1]; info = json.load(open(f"{LD}/info.json")); SR = 44100
TEMPO = {}
for k, v in info.items():
    d = v["dur"]
    TEMPO[k] = 1.3 if d > 3.5 else 1.22 if d > 2.0 else 1.15 if d > 1.2 else 1.06
for k, v in info.items():
    p = f"{LD}/{k}.wav"; a, sr = sf.read(p)
    hop = int(.01 * sr); e = np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0, len(a)-hop, hop)])
    thr = max(e.max() * 0.06, 1e-4); quiet = e < thr
    keep = np.ones(len(a), bool); i = 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]: j += 1
            if (j - i) * .01 > 0.2 and i > 0 and j < len(quiet): keep[(i*hop + int(.07*sr)):(j*hop - int(.07*sr))] = False
            i = j
        else: i += 1
    sf.write("/tmp/fit_in.wav", a[keep], sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/fit_in.wav", "-af", f"atempo={TEMPO[k]}", "-ar", "44100", p], check=True)
    b, _ = sf.read(p); v["dur"] = round(len(b) / 44100, 3); v["tempo"] = TEMPO[k]
json.dump(info, open(f"{LD}/info.json", "w"), indent=1)
print(round(sum(v["dur"] for v in info.values()), 2), {k: v["dur"] for k, v in info.items()})
