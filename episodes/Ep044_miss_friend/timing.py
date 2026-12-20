"""Ep44 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.08): return cue(l, E[0] + g)
cue("g1", .25)
nx("m1", .06); T["grab"] = C["m1"] - .4; T["flip"] = C["m1"] + .35; T["hat"] = T["flip"] + .38
nx("b1", max(.08, T["hat"] - E[0] + .05)); T["cupdown"] = C["b1"] + D["b1"] * .6
nx("g2", .12); nx("k1", .1); nx("m2", .08)
nx("b2", .1); T["zoom"] = C["b2"] + .3
nx("g3", .06); T["skid"] = C["g3"] + .45
nx("b3", .1); nx("g4", .1); T["paper"] = C["g4"] + .5; T["draw0"] = C["g4"] + .7
nx("k2", .08); T["draw1"] = E[0] + .1
nx("b4", .15); T["nod"] = E[0] + .1
cue("b5", E[0] + .55); T["star"] = C["b5"] + .2
T["ring"] = E[0] + .25; T["arm"] = T["ring"] + .1
cue("g5", T["ring"] + .55); T["call"] = C["g5"] + .3
nx("k3", .08); nx("g6", .1); T["lift"] = C["g6"] + .3
nx("b6", .1); T["cdraw"] = C["b6"] + .15
nx("g6b", .1); nx("g7", .12); T["bye"] = C["g7"] + .1; T["armout"] = T["bye"] + 1.25
nx("k4", .1)
ON = INFO["k4"].get("on", [0, D["k4"] * .38, D["k4"] * .75]); T["rec"] = [C["k4"] + o for o in ON[:3]]
nx("g8", .85); T["p3"] = E[0]; cue("g9", E[0] + 1.0)
T["coff"] = E[0] - .55
T["DUR"] = round(math.ceil((E[0] + .45) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
