"""Ep63 timing from real Fish durations. usage: timing.py <lines dir with info.json> <out>   (info may be an estimate)"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {"ON": {k: v["on"] for k, v in INFO.items() if "on" in v}}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
def beat(t): return math.ceil(t * 2 - 1e-6) / 2
cue("h1", .2); nx("g1", .12); nx("g2", .15)
T["song"] = beat(E[0] + .1)
cue("v1", T["song"]); nx("v2", .12); nx("m2", .06); nx("v3", .15)
T["taps"] = E[0] + .25; cue("b1", T["taps"] + .45)
cue("g3", E[0] + .6 + .5)                       # visible wait + two nods
T["zip"] = E[0] - .25; T["back"] = T["zip"] + 1.55   # Bunny zips to the sticks, gathers, returns
cue("v4", max(E[0] + .15, T["back"] + .15))
T["shab"] = E[0] + .05                          # "शाबाश, बनी!" card (no voice)
cue("v5", E[0] + .85)
cue("e1", beat(E[0] + .25)); T["eng"] = C["e1"]
nx("e2", .1); nx("e3", .1); nx("e4", .1); nx("e5", .1)
cue("g4", E[0] + .35)
T["nods"] = E[0] + .05; T["str"] = T["nods"] + .6; T["hat"] = T["str"] + .75
cue("m4", T["hat"] + .1)
nx("x1", .2); T["pause"] = E[0] + .1          # numerals 1..10, one per beat
cue("x2", T["pause"] + 10 * .5 + .2); nx("x3", .06)
T["DUR"] = round(math.ceil((E[0] + .6) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
