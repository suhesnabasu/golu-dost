"""Ep52 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.08): return cue(l, E[0] + g)
cue("g1", .3)
nx("m1", .12); T["flap"] = C["m1"]; T["flip"] = C["m1"] + .25; T["hat"] = T["flip"] + .45
nx("m2", max(.08, T["hat"] - E[0] + .05))
nx("g2", .15); nx("g3", .08); T["crayon"] = C["g3"] + D["g3"] * .5
nx("k1", .1); T["draw0"] = C["k1"] + .1; T["draw1"] = max(E[0] + 2.2, T["draw0"] + 3.2)
cue("g4", T["draw1"] + .25); T["bub"] = C["g4"] + .15; T["shrink"] = T["bub"] + .75
nx("m3", max(.1, T["shrink"] + .55 - E[0])); T["wake"] = C["m3"] + D["m3"] + .5
nx("gs", .05)
cue("b1", max(E[0] + .15, T["wake"] + .35))
nx("g5", .12); T["give"] = C["g5"] + .3
nx("b2", max(.12, T["give"] + .75 - E[0])); T["putdown"] = C["b2"] + D["b2"] + .15
T["taps"] = E[0] + .2
cue("b3", E[0] + .7); T["nod"] = E[0] + .1
cue("g6", T["nod"] + .1)
nx("b4", .12); T["star"] = C["b4"] + .1; T["offer"] = C["b4"] + D["b4"] * .55
nx("g7", .12); T["take"] = C["g7"] + .15; T["back"] = T["take"] + .35
cue("g8", E[0] + .15); cue("b5", C["g8"] + .03); E[0] = max(C["g8"] + D["g8"], C["b5"] + D["b5"]); T["lights"] = C["g8"]
nx("k2", .08); nx("g9", .12); nx("k3", .08); nx("m4", .06)
nx("g10", .3); T["p3"] = E[0]; cue("g11", E[0] + 1.0)
nx("k4", .08); T["loop"] = E[0] + .05; T["hang"] = T["loop"] + .1
T["coff"] = T["loop"] + .4
T["DUR"] = round(math.ceil((T["loop"] + 1.55) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
