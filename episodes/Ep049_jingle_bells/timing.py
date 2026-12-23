"""Ep49 timing: real Fish durations -> cue sheet + event times (rhyme lines on the 2 s bar grid, 120 bpm).
usage: python3 timing.py   (reads lines/info.json, writes timing.json)"""
import json, math
D = {k: v["dur"] for k, v in json.load(open("lines/info.json")).items()}
CUES = []; E = [0.0]; T = {}
def cue(l, t): t = round(t, 3); CUES.append((l, t)); E[0] = t + D[l]; return t
def nx(l, g=.12): return cue(l, E[0] + g)
def grid(t): return math.ceil(t * 2 - 1e-6) / 2
# hook: plop at .3, Golu's line, head shake throws the snow to Mithu
T["plop"] = .3; cue("h1", .62)
T["shake"] = round(E[0] + .12, 3); T["hat"] = round(T["shake"] + .62, 3)
cue("m1", T["hat"] + .1); nx("g1", .15); nx("k1", .1); T["go"] = CUES[-1][1]
V0 = grid(E[0] + .35); T["V0"] = V0
for k, l in enumerate(("v1", "v2", "v3", "v4")): cue(l, V0 + 2 * k + (.0 if l[1] in "13" else .1))
T["tap"] = round(E[0] + .25, 3); cue("b1", T["tap"] + .35)
T["nod"] = round(E[0] + .1, 3); cue("g2", T["nod"] + .55); T["ring"] = round(E[0] + .1, 3)
E0 = grid(T["ring"] + .75); T["E0"] = E0
for k, l in enumerate(("e1", "e2", "e3", "e4")): cue(l, E0 + 2 * k + .05)
T["fast0"] = round(E0 - .4, 3); T["fast1"] = round(E[0], 3)
nx("m2", .35); T["look"] = CUES[-1][1] + .3; nx("g3", .15)
nx("r1", .35)
for l in ("r2", "r3", "r4", "r5", "r6"): nx(l, .08)
nx("r7", .12)
nx("x1", .3); T["pause"] = round(E[0], 3); cue("x2", E[0] + 1.0); nx("x3", .05)
T["wipe"] = round(E[0] + .1, 3); T["loop"] = round(T["wipe"] + 1.0, 3)
T["DUR"] = round(math.ceil((T["loop"] + .35) * 4) / 4, 2); T["CUES"] = CUES; T["D"] = D
json.dump(T, open("timing.json", "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
