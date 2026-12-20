"""Ep43 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.12):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", .12); cue("m1", END[0] + .15); cue("g1", END[0] + .2)
V0 = math.ceil((END[0] + .35) * 2) / 2; T["V0"] = V0
for k, lid in enumerate(("v1", "v2", "v3", "v4", "e1", "e2", "e3", "e4")):
    cue(lid, V0 + 2 * k, .06)
T["vend"] = round(END[0], 2)
cue("g2", END[0] + .35)
cue("b1", END[0] + .2); T["nod"] = round(END[0] + .1, 2)
cue("b2", END[0] + .75)
T["hat"] = round(END[0] + .15, 2); cue("m2", T["hat"] + .1)
cue("g4", END[0] + .2); cue("k1", END[0] + .1)
T["arm"] = round(END[0] + .15, 2); cue("g5", T["arm"] + .1); cue("k2", END[0] + .1)
T["grab"] = round(CUES[-1][1], 2); T["inoven"] = round(T["grab"] + 1.0, 2); T["ting"] = round(T["inoven"] + .9, 2)
T["cakes"] = round(T["ting"] + .25, 2); cue("r1", T["cakes"] + .3); cue("r2", END[0] + .12)
cue("x1", END[0] + .3); T["pause"] = round(END[0], 2)
cue("x2", END[0] + 1.0)
T["back"] = round(CUES[-1][1] + .1, 2); T["loop"] = round(END[0] + .25, 2)
T["DUR"] = round(math.ceil((T["loop"] + .5) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1); print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
