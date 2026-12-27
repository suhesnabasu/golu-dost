"""Ep57 timing from real Fish durations (tl/). usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {"ON": {k: v["on"] for k, v in INFO.items() if "on" in v}}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
def beat(t): return math.ceil(t * 2 - 1e-6) / 2      # next 0.5 s beat
cue("h1", .25); nx("m1", .08); nx("g1", .1)
T["song"] = beat(E[0] + .15)
cue("v1", T["song"]); nx("m2", .05); nx("v2", .08); nx("v3", .08); nx("v4", .05)
cue("e1", beat(E[0] + .2)); T["eng"] = C["e1"]
nx("e2", .1); nx("e3", .25); nx("e4", .1)
#m3 cut for length
T["stop"] = E[0] + .05; cue("g2", T["stop"] + .15)
T["fog"] = E[0] + .1; cue("g3", T["fog"] + .6); nx("m4", .08)
nx("g4", .1); T["flap"] = C["g4"]
T["taps"] = E[0] + .2; cue("b1", T["taps"] + .45)
cue("g5", E[0] + .6 + .5)                      # visible wait + two nods
nx("b2", .15); nx("k1", .08)
T["fogout"] = C["k1"]
nx("m5", .1); T["hat"] = C["m5"] - .45
T["sun"] = C["b2"] + .4
nx("g6", .15); nx("m6", .08)
nx("g7", .2); nx("k3", .1)
nx("b3", .2); T["roll"] = C["b3"] + .1
cue("x1", E[0] + .9); T["pause"] = E[0] + .05
cue("x2", E[0] + 1.0); nx("x3", .06)
T["DUR"] = round(math.ceil((E[0] + .6) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
