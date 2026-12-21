"""Ep46 timing from real Fish durations (tl/). usage: timing.py <lines dir> <out>"""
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
ON = {k: INFO[k]["on"] for k in INFO if "on" in INFO[k]}
# word onsets read from the energy gaps of the tightened takes (checked by hand against the silence runs)
ON["g2i"] = [.81, 1.51, 2.38, 3.03]; ON["g3n"] = [1.01, 1.53, 2.11]; ON["g6a"] = [1.15]; ON["g6n"] = [2.22, 2.78, 3.43]; ON["r1i"] = [1.51, 2.1, 3.4, 4.46]
CUES = []; C = {}; E = [0.0]; T = {"ON": ON}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
T["tap"] = .2
cue("g1", .3)
nx("g2", .15); nx("k2", .1); T["pillsout"] = E[0] + .05
nx("g3", .25)
nx("g4", .2)
T["p1"] = E[0] + .05; cue("k3", E[0] + 1.05); nx("k3e", .05)
T["hat1"] = E[0] + .05; nx("m1", .15)
nx("g5", .1); T["capback"] = E[0] + .05
nx("b1", .85)
nx("g6", .15); T["zoom"] = C["g6"] + ON["g6n"][1] + .05
nx("g7", .3)
T["p2"] = E[0] + .05; cue("k4", E[0] + 1.05); nx("k4e", .05)
nx("b2", .2); nx("g8", .1); T["mitback"] = E[0] - .6
nx("r1", .45); nx("r2", .1)
nx("m2", .1); nx("g9", .1); nx("g10", .15); nx("k5", .08)
T["DUR"] = round(math.ceil((E[0] + .6) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
