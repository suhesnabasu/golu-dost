"""Ep47 timing from real Fish durations (tl/). usage: timing.py <lines dir> <out>"""
import json, math, sys, numpy as np, soundfile as sf, os
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
def chunks(lid, n):
    """onsets (s, from the line start) of n speech chunks split at the n-1 longest inner pauses"""
    p = f"{LD}/{lid}.wav"
    if not os.path.exists(p): return [round(D[lid] * i / n, 3) for i in range(n)]
    a, sr = sf.read(p); a = a.mean(1) if a.ndim > 1 else a
    h = 220; e = np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0, len(a), h)]); q = e < max(.012, e.max() * .08)
    runs = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        runs.append((bool(q[i]), i, j)); i = j
    v = [r for r in runs if not r[0] and r[2] - r[1] > 4]
    s = v[0][1]; en = v[-1][2]
    gaps = sorted([r for r in runs if r[0] and r[1] > s and r[2] < en], key=lambda r: r[1] - r[2])[:n-1]
    if len(gaps) < n - 1: return [round(D[lid] * i / n, 3) for i in range(n)]
    return [round(s * h / sr, 3)] + [round(g[2] * h / sr, 3) for g in sorted(gaps, key=lambda g: g[1])]
ON = {k: INFO[k]["on"] for k in INFO if "on" in INFO[k]}
for lid, n in (("g1", 3), ("g3", 2), ("g4", 3), ("g5", 3), ("b1", 3), ("g6", 3), ("g8", 3), ("r1", 3), ("r3", 2), ("r5", 2), ("b2", 2)):
    ON[lid] = chunks(lid, n)
# hand-checked against the silence runs of the tightened takes
ON.update({"g3":[0,.27,1.05],"g4":[0,.92,1.45],"g5":[0,.52,1.17,2.05],"b1":[0,.38,.88,1.37],"g6":[0,.5,.85,1.37],"g8":[0,.8,1.33,1.97],"r1":[0,1.0,1.52],"r3":[0,.74],"r5":[0,.9]})
CUES = []; C = {}; E = [0.0]; T = {"ON": ON}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
cue("g1", .15)
T["snap"] = round(C["g1"] + ON["g1"][1] - .12, 3)          # lid snaps shut just before "अरे!"
nx("g2", .2); nx("k1", .08)
nx("g3", .2); T["open1"] = C["g3"] + ON["g3"][1] - .05
nx("g4", .12); T["close1"] = C["g4"] + ON["g4"][1] - .05
nx("k2", .1); nx("m1", .08)
nx("g5", .3); nx("b1", .12); nx("k3", .1)
nx("g6", .3)
T["taps"] = E[0] + .1; nx("b2", .55)
nx("g7", .15); T["zoom"] = E[0] + .05
cue("k4", T["zoom"] + .85); T["float"] = E[0] + .05
cue("m2", T["float"] + .9); nx("g8", .1); nx("k5", .1); nx("g9", .12)
nx("r1", .35); nx("r2", .08); nx("r3", .12); nx("r4", .08); nx("r5", .12); nx("r6", .08)
nx("g10", .3); nx("k6", .08)
T["DUR"] = round(math.ceil((E[0] + .75) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
