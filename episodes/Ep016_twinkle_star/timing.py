"""Ep16 timing: places every voice line (real Fish durations) and derives the action times.
usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items() if k not in ("g3", "e5", "e6")}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.08):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = round(t + D[lid], 2); return t
T = {"ting": 0.1}
cue("h1", 0.35)
T["pop"] = round(END[0] + 0.12, 2)
cue("h2", T["pop"] + 0.1)
cue("m0", END[0] + .1)
cue("c1", END[0] + .12); T["moon"] = round(CUES[-1][1] + D["c1"] * .62, 2)
cue("m1", END[0] + .1)
cue("c2", END[0] + .12); T["sky"] = round(CUES[-1][1] + D["c2"] * .6, 2)
cue("m3", END[0] + .1)
for i, lid in enumerate(("v1", "v2", "v3", "v4")): cue(lid, END[0] + (.25 if i == 0 else .08))
for i, lid in enumerate(("e1", "e2", "e3", "e4")): cue(lid, END[0] + (.25 if i == 0 else .06))
cue("t1", END[0] + .25)
T["wink"] = round(END[0] + .1, 2); T["fall"] = round(T["wink"] + .35, 2)
cue("t2", T["wink"] + .15)
T["hat"] = round(END[0] + .45, 2)
cue("m2", T["hat"] + .1)
for i, lid in enumerate(("r1", "r2", "d1", "d2", "g1", "g2")): cue(lid, END[0] + (.2 if i % 2 == 0 else .08))
T["exit"] = round(END[0] + .1, 2)
T["DUR"] = round(math.ceil((END[0] + 1.5) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
