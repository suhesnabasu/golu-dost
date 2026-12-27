"""Ep58 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {"ON": {k: v["on"] for k, v in INFO.items() if "on" in v}}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
cue("g1", .35); nx("m1", .08)
T["peek1"] = E[0] + .1; cue("g2", T["peek1"] + .35); nx("m5", .08)
nx("g3", .15); T["pause1"] = E[0] + .05; T["rev1"] = T["pause1"] + 1.5
cue("g4", T["rev1"] + .35); nx("k1", .08); nx("m2", .08)
T["ex1"] = C["m2"] + .2
T["horn1"] = E[0] + .25; cue("g5", T["horn1"] + .35)
T["taps"] = E[0] + .15; cue("b1", T["taps"] + .5)
cue("g6", E[0] + .6 + .5)
T["horn2"] = E[0] + .15; cue("b2", T["horn2"] + .6)
T["rev2"] = E[0] + .2; cue("b3", T["rev2"] + .3); nx("k2", .08); nx("m3", .08)
nx("g7", .12); T["ex2"] = C["g7"] + .3
T["whirr"] = E[0] + .25; cue("g8", T["whirr"] + .45)
nx("g13", .12); nx("m6", .08)
nx("g9", .15); T["pause3"] = E[0] + .05; T["rev3"] = T["pause3"] + 1.5
cue("g10", T["rev3"] + .5); nx("k3", .08)
T["out3"] = C["k3"] + D["k3"] + .1
cue("g14", E[0] + .2); T["fan"] = C["g14"] + D["g14"] * .55
cue("m4", T["fan"] + 1.1)
nx("g11", .2); nx("k4", .12)
nx("g12", .25); nx("k5", .1)
cue("x1", E[0] + .4); T["pause"] = E[0] + .05
cue("x2", E[0] + .7); nx("x3", .06)
T["DUR"] = round(math.ceil((E[0] + .65) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES))
