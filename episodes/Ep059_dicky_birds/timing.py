"""Ep59 timing from real Fish durations. usage: timing.py <lines dir with info.json> <out>   (info may be a fake estimate)"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {"ON": {k: v["on"] for k, v in INFO.items() if "on" in v}}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
def beat(t): return math.ceil(t * 2 - 1e-6) / 2
cue("h1", .2); nx("g1", .12); nx("k0", .08)
T["song"] = beat(E[0] + .15)
cue("v1", T["song"]); nx("v2", .08); nx("m2", .05); nx("v3", .08)
cue("e1", beat(E[0] + .2)); T["eng"] = C["e1"]
nx("e2", .1); nx("e3", .12); nx("e4", .12)
T["tank"] = C["e4"] + D["e4"] * .78 + .6          # Paul lands on the tank top
cue("g3", max(E[0] + .35, T["tank"] + .1)); nx("m3", .08)
nx("g4", .15); T["shy"] = C["g4"] + D["g4"] * .6
T["taps"] = E[0] + .35; cue("b1", T["taps"] + .45)
cue("g5", E[0] + .6 + .5)                          # visible wait + two nods
nx("b2", .15)
T["perk"] = C["b2"] + D["b2"] * .55
T["grab"] = T["perk"] + .55; T["hat"] = T["grab"] + .9; T["home"] = T["hat"] + .8
cue("m5", max(E[0] + .1, T["hat"] + .1))
nx("g6", .15); nx("m6", .08)
nx("g7", .2); nx("k3", .1)
nx("x1", .25); T["pause"] = E[0] + .05
cue("x2", E[0] + .85); nx("x3", .06)
T["DUR"] = round(math.ceil((E[0] + .6) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
