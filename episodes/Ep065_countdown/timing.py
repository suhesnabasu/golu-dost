"""Ep65 timing from real Fish durations. usage: timing.py <lines dir with info.json> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
cue("b0", .05); T["pw"] = max(.35, E[0] - .15)
cue("m1", max(E[0] + .08, T["pw"] + .6)); nx("g1", .12); nx("g2", .12); nx("k1", .06)
nx("g3", .15); nx("k2", .06)
T["go"] = E[0] + .1
t = E[0] + .45
for n in range(10, 3, -1):           # Hindi then English pairs, steady rhythm
    cue(f"h{n}", t); cue(f"e{n}", max(E[0] + .05, t + .5)); t = max(E[0] + .1, t + 1.0)
T["taps"] = E[0] + .2; cue("b1", T["taps"] + .5)
cue("g5", E[0] + .45 + .45)            # visible wait + two nods
t = E[0] + .25
for n in (3, 2, 1):
    cue(f"bh{n}", t); cue(f"e{n}", max(E[0] + .05, t + .5)); t = max(E[0] + .12, t + 1.05)
cue("g6", E[0] + .45); nx("k3", .06)
nx("g7", .2); nx("x1", .25); nx("k5", .06)
T["sink"] = C["x1"] + .2
T["DUR"] = round(math.ceil((E[0] + .8) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
