"""Ep53 timing: real Fish durations -> cue sheet + event times (rhyme lines on the 2 s bar grid, 120 bpm).
usage: python3 timing.py   (reads lines/info.json, writes timing.json)"""
import json, math
D = {k: v["dur"] for k, v in json.load(open("lines/info.json")).items()}
CUES = []; E = [0.0]; T = {}
def cue(l, t): t = round(t, 3); CUES.append((l, t)); E[0] = t + D[l]; return t
def nx(l, g=.12): return cue(l, E[0] + g)
def grid(t, g=2.0): return math.ceil(t / g - 1e-6) * g
cue("h1", .35); T["spring"] = round(CUES[-1][1] + .3, 3)
cue("m1", T["spring"] + .8); nx("g1", .15); T["shaft"] = round(CUES[-1][1] + D["g1"] * .8, 3)
V0 = grid(E[0] + .3); T["V0"] = V0
for k, l in enumerate(("v1", "v2", "v3", "v4")): cue(l, V0 + 2 * k + .05)
T["tap"] = round(E[0] + .2, 3); cue("b1", T["tap"] + .4)
T["nod"] = round(E[0] + .2, 3); cue("g2", T["nod"] + .75)
T["hang"] = round(E[0] + .55, 3); T["lights"] = round(T["hang"] + .45, 3); cue("g5", T["lights"] + .15)
E0 = grid(E[0] + .35, .5); T["E0"] = E0
for k, l in enumerate(("e1", "e2", "e3", "e4")): cue(l, E0 + 2 * k + .05)
nx("m2", .3); nx("g3", .15)
nx("r1", .35); nx("r2", .08); nx("r3", .14); nx("r4", .08); nx("r5", .14); nx("r6", .08)
nx("g4", .3); nx("k1", .06)
nx("x1", .3); T["pause"] = round(E[0], 3); cue("x2", E[0] + 1.0); nx("x3", .08)
T["wipe"] = round(E[0] + .15, 3)
T["DUR"] = round(math.ceil((T["wipe"] + 1.05) * 4) / 4, 2); T["CUES"] = CUES; T["D"] = D
json.dump(T, open("timing.json", "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
