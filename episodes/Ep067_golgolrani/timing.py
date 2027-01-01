"""Ep67 timing from real Fish durations. usage: timing.py <lines dir with info.json> <out>"""
import json, math, sys, numpy as np, soundfile as sf
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json"))
for k in (2, 3, 4, 5): INFO[f"q{k}"] = dict(INFO["q1"])
json.dump(INFO, open(f"{LD}/info.json", "w"), indent=1)
D = {k: v["dur"] for k, v in INFO.items()}
def onsets(lid):
    a, sr = sf.read(f"{LD}/{lid}.wav"); a = a.mean(1) if a.ndim > 1 else a; h = int(sr * .01)
    e = np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0, len(a) - h, h)]); v = e > max(.01, e.max() * .12)
    out = []; i = 0
    while i < len(v):
        if v[i]:
            j = i
            while j < len(v) and (v[j] or v[j:j+7].any()): j += 1
            if j - i > 4: out.append(round(i * .01, 2))
            i = j
        else: i += 1
    return out
T = {"ON0": {k: onsets(k) for k in ("e2", "e3", "x1")}}
CUES = []; C = {}; E = [0.0]
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
def beat(t): return math.ceil(t * 2 - 1e-6) / 2
cue("h1", .1); nx("m1", .08); nx("g1", .1)
T["song"] = beat(E[0] + .05)
cue("v1", T["song"])
for k in range(1, 6):
    nx(f"q{k}", .12); nx(f"a{k}", .08)
T["dip"] = E[0] + .1
cue("g3", T["dip"] + .45)
T["spray"] = C["g3"] + D["g3"] * .55
T["hat"] = T["spray"] + .75
cue("m2", max(T["hat"] + .1, E[0] + .1)); nx("g4", .12)
cue("e1", beat(E[0] + .35)); T["eng"] = C["e1"]
nx("e2", .08); nx("e3", .08); nx("e4", .08)
nx("g5", .2); nx("k1", .05)
nx("x1", .2); nx("x2", .5); nx("x3", .05)
T["DUR"] = round(math.ceil((E[0] + .8) * 4) / 4, 2)
T["ON"] = {"e2": [0.87, 1.92], "e3": [0.6, 1.75], "e4": [0.5], "x1": [1.14, 1.56, 2.2, 2.73, 3.36]}
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print(T["ON"])
