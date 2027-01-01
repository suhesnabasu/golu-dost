"""Ep68 timing from real Fish durations. usage: timing.py <lines dir with info.json> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
ALIAS = {"p1b": "p1", "p1c": "p1"}
for a, b in ALIAS.items(): D[a] = D[b]
CUES = []; C = {}; E = [0.0]; T = {}
PAUSE = 1.2
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
cue("g0", .05); T["sw"] = max(.5, E[0] - .3); T["drain"] = T["sw"] + .15     # swish; drain .15 -> .85 after
cue("g1", max(E[0] + .15, T["drain"] + .75)); nx("m1", .1); nx("g2", .12)
# riddle 1 sky
nx("c1", .18); nx("p1", .1); T["pz1"] = E[0]; cue("a1", E[0] + PAUSE); nx("e1", .05); T["paint1"] = C["e1"]
nx("s1", .12); nx("m2", .08)
# riddle 2 sun
nx("c2", .18); nx("p1b", .1); T["pz2"] = E[0]; cue("a2", E[0] + PAUSE); nx("e2", .05); T["paint2"] = C["e2"]
nx("s2", .12); nx("m3", .08)
# riddle 3 leaves + Bunny patience
nx("c3", .18); nx("p1c", .1); T["pz3"] = E[0]; T["taps"] = E[0] + PAUSE - .45
cue("b1", T["taps"] + .5); T["wait"] = E[0]; T["nod1"] = E[0] + .5; T["nod2"] = E[0] + .85
cue("g3", T["nod2"] - .05); nx("b2", .12); nx("e3", .05); T["paint3"] = C["e3"]
nx("s3", .12); nx("m4", .08)
# payoff
nx("g4", .2); T["burst"] = C["g4"] + .05; T["hat"] = E[0] - .55; nx("m5", .15)
# recap + bye
nx("g5", .2); nx("k4", .06); nx("x1", .2); nx("k5", .06)
T["DUR"] = round(math.ceil((E[0] + .8) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; T["ALIAS"] = ALIAS; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
