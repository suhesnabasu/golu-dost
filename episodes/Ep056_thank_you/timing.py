"""Ep56 timing: real Fish durations -> cue sheet + event times.
usage: python3 timing.py   (reads lines/info.json, writes timing.json)"""
import json, math
D = {k: v["dur"] for k, v in json.load(open("lines/info.json")).items()}
CUES = []; E = [0.0]; T = {}
def cue(l, t): t = round(t, 3); CUES.append((l, t)); E[0] = t + D[l]; return t
def nx(l, g=.12): return cue(l, E[0] + g)
def ev(name, t): T[name] = round(t, 3); return T[name]
cue("h1", .3); ev("tug", CUES[-1][1] + D["h1"] * .55); ev("burst", T["tug"] + .25)
cue("m1", max(E[0] + .15, T["burst"] + .75))
nx("g1", .2); ev("dip", E[0] + .05); ev("lift", T["dip"] + .45)
cue("g2", T["lift"] + .5); nx("g2b", .25); nx("m2", .3)
nx("b0", .25); ev("tap", E[0] + .2); cue("b1", T["tap"] + .75)
ev("nod", E[0] + .25); cue("g3", T["nod"] + .2)
ev("zip", E[0] + .2); ev("flip", T["zip"] + .45); cue("b2", T["flip"] + .1)
nx("g4", .3); ev("bubble", CUES[-1][1] + .3)
nx("k1", .25); nx("m4", .12); ev("bubout", E[0] + .1)
nx("g7", .3); ev("heart", CUES[-1][1] + .3); nx("k2", .1)
ev("breeze", E[0] + .25); cue("g5", T["breeze"] + .6)
ev("socks", E[0] + .25); ev("on", T["socks"] + .55); cue("g6", T["on"] + .15)
nx("g8", .35); nx("b3", .2); nx("k3", .1)
nx("m3", .25); nx("h2", .12); nx("g9", .12); nx("k4", .15)
nx("x1", .35); ev("pause", E[0]); cue("x2", E[0] + 1.0); nx("x3", .1)
ev("wipe", E[0] + .15)
T["DUR"] = round(math.ceil((T["wipe"] + 1.05) * 4) / 4, 2); T["CUES"] = CUES; T["D"] = D
json.dump(T, open("timing.json", "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
