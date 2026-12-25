"""Ep54 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]; T = {}
def cue(lid, want, gap=0.1):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
def e(): return round(END[0], 2)
PAUSE = 1.15
T["tickle"] = .15
cue("g1", .35); cue("g2", e() + .15)
cue("g3", e() + .2); cue("m0", e() + .1); cue("g3b", e() + .1)
T["p1"] = e() + .05; cue("k2", e() + PAUSE); cue("k2e", e() + .05)
T["sw1"] = e() + .15; cue("g4", T["sw1"] + .3)
T["p2"] = e() + .05; cue("k3", e() + PAUSE); cue("k3e", e() + .05)
cue("g5", e() + .1); T["hat"] = e() + .05; cue("m2e", T["hat"] + .5)
T["sw2"] = e() + .15; T["reach"] = T["sw2"] + .5; cue("b1", T["sw2"] + .95)
cue("g6", e() + .15); T["look"] = e() + .1; cue("b2", e() + .45)
cue("g7", e() + .1); cue("k7", e() + .05)
T["sw3"] = e() + .15; cue("g8", T["sw3"] + .3); cue("m4", e() + .1); cue("g8b", e() + .1)
T["p3"] = e() + .05; cue("k4", e() + PAUSE); cue("k4e", e() + .05)
T["rec"] = e() + .2; cue("r1", T["rec"] + .2); cue("r1b", e() + .1); cue("r2", e() + .1)
T["milk"] = e() + .15; cue("g9", T["milk"] + .25); cue("k5", e() + .1)
T["back"] = e() + .1; cue("g10", e() + .25); cue("k6", e() + .08)
T["loop"] = e() + .15
T["DUR"] = round(math.ceil((T["loop"] + .55) * 4) / 4, 2)
T = {k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items()}
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1); print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
