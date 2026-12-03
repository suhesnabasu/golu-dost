"""Ep18 timing: places every voice line (real Fish durations) and derives the action times.
usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.08):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = round(t + D[lid], 2); return t
T = {"splash": 0.1}
cue("h1", 0.45)
T["bow"] = round(END[0] + 0.15, 2)
cue("h2", T["bow"] + 0.05)
cue("m0", END[0] + .1)
cue("c1", END[0] + .12); T["sweep"] = round(CUES[-1][1] + D["c1"] * .55, 2)
cue("m1", END[0] + .1)
cue("v1", END[0] + .3)
cue("v2", END[0] + .08)
cue("v3", END[0] + .08); T["reach"] = round(CUES[-1][1] + .3, 2); T["duck"] = round(CUES[-1][1] + D["v3"] * .62, 2)
cue("v4", END[0] + .1); T["smile"] = round(CUES[-1][1] + D["v4"] * .55, 2)
for i, lid in enumerate(("e1", "e2", "e3", "e4")): cue(lid, END[0] + (.3 if i == 0 else .06))
cue("t1", END[0] + .3)
T["leap1"] = round(END[0] + .1, 2)
cue("t2", T["leap1"] + .05); T["leap2"] = round(CUES[-1][1] + D["t2"] * .55, 2)
T["fall"] = round(T["leap2"] + .5, 2); T["hat"] = round(T["fall"] + 1.1, 2)
cue("m2", T["hat"] + .1)
cue("r1", END[0] + .25); cue("r2", END[0] + .08)
cue("d1", END[0] + .25); cue("d2", END[0] + .08)
cue("g1", END[0] + .25); cue("g2", END[0] + .08)
T["exit"] = round(CUES[-1][1] + .2, 2)
T["DUR"] = round(math.ceil((END[0] + 1.1) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
