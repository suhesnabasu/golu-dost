"""Ep55 timing from real Fish durations (tl/). usage: timing.py <lines dir> <out>"""
import json, math, sys, numpy as np, soundfile as sf
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
def word_on(lid, n):
    a, sr = sf.read(f"{LD}/{lid}.wav"); a = a.mean(1) if a.ndim > 1 else a
    h = 220; e = np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0, len(a), h)]); q = e < max(.012, e.max() * .08)
    runs = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        runs.append((bool(q[i]), i, j)); i = j
    v = [r for r in runs if not r[0] and r[2] - r[1] > 4]
    s = v[0][1]; en = v[-1][2]
    gaps = sorted([r for r in runs if r[0] and r[1] > s and r[2] < en], key=lambda r: r[1] - r[2])[:n-1]
    cuts = sorted(g[2] for g in gaps)
    return [round(s * h / sr, 3)] + [round(c * h / sr, 3) for c in cuts]
ON = {}
ON["b2"] = word_on("b2", 2); ON["g7p"] = word_on("g7", 4)[1:]; ON["k4"] = [0.0, 0.9, 1.95]
CUES = []; C = {}; E = [0.0]; T = {"ON": ON}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
cue("g1", .3); nx("k1", .05)
T["zoom"] = C["k1"] + .3; cue("b1", max(E[0] + .1, T["zoom"] + .55))
nx("b2", .12); T["hat"] = C["b2"] + ON["b2"][1] + .1
cue("m1", T["hat"] + .95)
nx("g2", .12); nx("k2", .05)
nx("g3", .15); T["take"] = C["g3"] + .2; T["sip"] = C["g3"] + max(1.3, D["g3"] - .9)
cue("g4", T["sip"] + 1.45); nx("k3", .05); nx("m2", .05)
T["back"] = E[0] + .1; T["taps"] = T["back"] + 1.0
cue("b3", T["taps"] + .45)
cue("g5", E[0] + .65 + .6)   # visible wait + two nods before the line
T["fill"] = C["g5"] + 1.0
nx("m3", .1); T["sit"] = T["fill"] + 1.7
cue("b4", max(E[0] + .1, T["sit"] + .4))
nx("g6", .12)
nx("g7", .2); nx("k4", .1)
nx("g8", .15); nx("k5", .05)
nx("g9", .15); T["pause"] = E[0] + .05
cue("g10", E[0] + 1.1); nx("k6", .05)
T["DUR"] = round(math.ceil((E[0] + .6) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)}, ON)
