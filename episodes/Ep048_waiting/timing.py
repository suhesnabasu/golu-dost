"""Ep48 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys, numpy as np, soundfile as sf
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
def word_on(lid, n):
    """onsets (s, relative to line start) of the n loudest word starts, found from silence gaps"""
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
    on = [round(s * h / sr, 3)] + [round(c * h / sr, 3) for c in cuts]
    if len(on) < n:   # fallback: even spacing
        d = D[lid]; on = [round(.08 + k * (d - .3) / n, 3) for k in range(n)]
    return on
ON = {"g4": [0.0, 0.61, 1.40, 1.97, 2.52], "k2": INFO["k2"].get("on") or word_on("k2", 5)}
CUES = []; C = {}; E = [0.0]; T = {"ON": ON}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.12): return cue(l, E[0] + g)
cue("b1", .35); nx("m1", .15); nx("g1", .2)
T["zc1"] = E[0] - .1                      # Bunny zooms back to her crate
nx("b2", .45); T["zg2"] = E[0] + .05; T["leaf2"] = E[0] + .1   # zoom to the gate again: only a breeze
nx("m2", .55); T["zc2"] = E[0] + .05; T["slump"] = E[0] + .45
nx("g2", .7); nx("k1", .1); nx("b3", .2)
T["idea"] = E[0] + .2; nx("g3", .35)
nx("g4", .25); nx("k2", .15)
T["cardup"] = E[0] + .2; nx("g5", .3)
nx("b4", .25); T["nod"] = E[0] + .25; nx("g6", .45)
T["help"] = C["g6"] + .55; T["cardgate"] = T["help"] + .25; T["helpback"] = T["help"] + 1.35
T["sq"] = E[0] + 1.0; T["arm"] = T["sq"] + .15; T["down"] = T["arm"] + .75; T["armout"] = T["down"] + .3
cue("m3", T["sq"] + .7); T["pop"] = max(E[0] + .05, T["armout"] + .55); nx("b5", .12)
nx("g7", .12); nx("k5", .1)
T["pull"] = E[0] + .1; T["hat"] = T["pull"] + .7; cue("m4", T["hat"] + .05)
nx("b6", .15); T["hug"] = E[0] + .25; nx("g8a", .2); nx("g8b", .2); nx("k3", .1)
nx("g9", .3); cue("g10", E[0] + 1.05)
T["dip"] = C["g10"] + .1; T["hatin"] = C["g10"] + .55; nx("k4", .1)
T["armin2"] = C["k4"] - .1; T["lift"] = T["armin2"] + .55
T["zg_end"] = max(E[0] - .2, T["lift"] + .3)
T["DUR"] = round(math.ceil((T["zg_end"] + .95) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)}); print(ON)
