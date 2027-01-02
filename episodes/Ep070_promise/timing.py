"""Ep70 timing from real Fish durations. usage: timing.py <lines dir with info.json> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
ALIAS = {}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
def mark(k, t): T[k] = round(t, 3)
# HOOK: Chunmun wobbles under the laddoo, plops it on the plate during m1, points + "please?" after
cue("g0", .12); nx("m1", .12); mark("plop", C["m1"] + .15); mark("please", E[0] - .35)
nx("g1", .35); mark("nods", E[0] + .1)                      # Chunmun: two nods + squeak
cue("g2", E[0] + .85); nx("k1", .08)
nx("g3", .12); mark("zip", C["g3"] + .25)                   # Chunmun zips off right
mark("glance", E[0] + .15); mark("sniff", E[0] + .75)       # empty doorway glance, then two sniffs
cue("g4", T["sniff"] + .55); mark("creep", C["g4"] + .2)     # trunk creeps during/after g4
cue("g5", E[0] + .55); mark("catch", C["g5"] - .12)
mark("bzoom", E[0] + .2); cue("b1", T["bzoom"] + .55)       # Bunny zooms in, reaches, stops mid-reach
mark("bstop", C["b1"] + D["b1"] * .45)
nx("g6", .15); nx("b2", .15); mark("nod1", E[0] + .3); mark("nod2", E[0] + .62)
cue("g7", T["nod2"] + .25); nx("k4", .06); mark("guard", C["k4"])
cue("m2", E[0] + .75); nx("g8", .1); nx("b3", .08); nx("m3", .1)
mark("back", E[0] + .15); cue("g9", T["back"] + .8)          # Chunmun zips back in
mark("slide", C["g9"] + .3); mark("joy", E[0] + .05)
cue("g11", T["joy"] + .85); nx("k2", .08)
mark("brk", E[0] + .15); cue("g10", T["brk"] + .7); mark("hat", E[0] - .25)
nx("m4", .12); nx("g12", .2); mark("pz", E[0])
cue("x1", E[0] + 1.25); nx("k3", .06); mark("bye", C["x1"])
T["DUR"] = round(math.ceil((E[0] + .85) * 4) / 4, 2)
T["reset"] = round(T["DUR"] - .62, 3)
T["CUES"] = CUES; T["D"] = D; T["ALIAS"] = ALIAS; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: v for k, v in T.items() if isinstance(v, float)})
