"""Ep42 timing from real Fish durations. usage: timing.py <lines> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.08): return cue(l, E[0] + g)
T["slam"] = .24; cue("g1", .3); T["hat"] = T["slam"] + .85
nx("m1", .06); nx("g2", .1); nx("k1", .05); nx("g3", .08); nx("k2", .05); nx("g4", .1)
T["poff"] = C["g4"] + 1.25; T["pin1"] = T["poff"] + .5
nx("g5", .16); T["pin1"] = min(T["pin1"], C["g5"] + .0)
T["c1"] = C["g5"] + .42; T["bal"] = C["g5"] + 1.75
nx("b1", .08); nx("g6", .08); T["p1"] = E[0]; T["out1"] = T["p1"] + .98
cue("g7", T["out1"] + .22); nx("b2", .12); nx("m2", .06); nx("g8", .1); nx("k4", .06)
T["boff"] = C["k4"] + .5; T["pin2"] = T["boff"] + .75
nx("g9", .12); T["c2"] = C["g9"] + .55
nx("b3", .06); T["p2"] = E[0]; cue("b4", E[0] + 1.0); T["out2"] = C["b4"] + .75
nx("k5", .12); nx("m3", .12); T["drop"] = C["m3"] + D["m3"] * .62; T["tip"] = T["drop"] + .42
cue("g11", max(E[0] + .06, T["tip"] + .15)); nx("k6", .1)
ON = json.load(open(f"{LD}/info.json"))["k6"]["on"]; T["rec"] = [C["k6"] + ON[i] for i in (0, 2, 4)]
nx("g12", .12); T["p3"] = E[0]; cue("g13", E[0] + .95)
T["coff"] = C["g13"] + .55
T["DUR"] = round(math.ceil((E[0] + .42) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
