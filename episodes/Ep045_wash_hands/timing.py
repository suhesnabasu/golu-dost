"""Ep45 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.12):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", .5); cue("m1", END[0] + .12); cue("g1", END[0] + .15)
V0 = math.ceil((END[0] + .45) * 2) / 2; T["V0"] = V0
slots = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18.5]
for k, lid in enumerate(("v1", "v2", "v3", "v4", "v5", "v6", "e1", "e2", "e3", "e4")):
    cue(lid, V0 + slots[k], .06)
C = dict(CUES)
T["mistd"] = round(END[0] - C["v1"], 2)
T["zoom"] = round(END[0] + .35, 2); cue("b1", T["zoom"] + .45); T["zback"] = round(END[0] + .1, 2)
cue("g2", END[0] + .45)
cue("b2", END[0] + .25); T["nod"] = round(END[0] + .1, 2)
T["wash"] = round(T["nod"] + .6, 2); T["rinse"] = round(T["wash"] + 2.0, 2)
T["hat"] = round(T["rinse"] + 1.0, 2); cue("m2", T["hat"] + .12)
cue("g3", END[0] + .15); T["zret"] = round(END[0] + .3, 2)
cue("r1", T["zret"] + .35); cue("r2", END[0] + .12)
cue("x1", END[0] + .3); T["pause"] = round(END[0], 2)
cue("x2", END[0] + 1.0)
T["back"] = round(CUES[-1][1] + .1, 2); T["loop"] = round(END[0] + .25, 2)
T["DUR"] = round(math.ceil((T["loop"] + .5) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1); print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
