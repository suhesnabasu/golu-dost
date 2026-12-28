"""Ep60 timing: real Fish durations -> cue sheet + event times.  usage: python3 timing.py (reads lines/info.json, writes timing.json)"""
import json, math
D = {k: v["dur"] for k, v in json.load(open("lines/info.json")).items()}
CUES = []; E = [0.0]; T = {}
def cue(l, t): t = round(t, 3); CUES.append((l, t)); E[0] = t + D[l]; return t
def nx(l, g=.12): return cue(l, E[0] + g)
def ev(name, t): T[name] = round(t, 3); return T[name]
cue("h1", .05); ev("snap", 1.8); ev("land", T["snap"] + .5)
cue("m1", max(E[0] + .05, T["land"] + .02))
nx("g1", .15); nx("g2", .3); ev("sad", CUES[-1][1] + .1)
ev("tilt", E[0] + .15); cue("b0", T["tilt"] + .75)
nx("g3", .2); nx("k1", .25); nx("m2", .15)
ev("tap", E[0] + .25); cue("b1", T["tap"] + .55)
ev("nod", E[0] + .6); cue("g4", T["nod"] + .75)
ev("zip", E[0] + .15); ev("hug", T["zip"] + .3); cue("m5", T["zip"] + .12)
nx("b2", .3); ev("breath", CUES[-1][1]); nx("k2", .2)
nx("g5", .3); ev("better", CUES[-1][1])
ev("bow", E[0] + .25); ev("catch", T["bow"] + .6); cue("b3", T["catch"] + .1)
nx("g6", .2); ev("colour", E[0] + .1); cue("h2", T["colour"] + 1.0)
nx("m3", .15)
nx("g7", .35); nx("k3", .2); nx("m4", .15)
nx("x1", .35); ev("pause", E[0]); cue("x2", E[0] + 1.6); nx("x3", .1)
ev("wipe", E[0] + .15)
T["DUR"] = round(math.ceil((T["wipe"] + 1.05) * 4) / 4, 2); T["CUES"] = CUES; T["D"] = D
json.dump(T, open("timing.json", "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
