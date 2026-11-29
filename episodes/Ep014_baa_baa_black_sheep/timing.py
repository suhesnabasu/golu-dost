"""Ep14 timing: places every voice line (real Fish durations) and derives the action times.
usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.12):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = round(t + D[lid], 2); return t
T = {}
cue("h1", 0.2)
T["pop"] = round(END[0] + 0.2, 2)            # Oonie pops up
cue("h2", T["pop"] + 0.15)
cue("v1", END[0] + 0.15)
cue("v2", END[0] + 0.12)
cue("v3", END[0] + 0.12)
T["s1"] = round(CUES[-1][1] + D["v3"] * 0.12, 2)
T["s2"] = round(CUES[-1][1] + D["v3"] * 0.55, 2)
cue("v4", END[0] + 0.12)
T["s3"] = round(CUES[-1][1] + D["v4"] * 0.12, 2)
T["you"] = round(CUES[-1][1] + D["v4"] * 0.6, 2)
cue("m0", END[0] + 0.15)
T["e1"] = cue("e1", END[0] + 0.3)
cue("e2", END[0] + 0.12)
cue("e3", END[0] + 0.12)
cue("e4a", END[0] + 0.1)
cue("e4b", END[0] + 0.05)
T["t1"] = cue("t1", END[0] + 0.35)
T["shake"] = round(END[0] + 0.1, 2)
cue("t2", T["shake"] + 0.05)
T["s4"] = round(CUES[-1][1] + D["t2"] * 0.75, 2)
T["hat"] = round(END[0] + 0.25, 2)
cue("m1", T["hat"] + 0.1)
T["thanks"] = cue("t3", END[0] + 0.15)
cue("t4", END[0] + 0.1)
T["recap"] = cue("d1", END[0] + 0.25)
cue("d2", END[0] + 0.1)
T["bye"] = cue("g1", END[0] + 0.25)
cue("g2", END[0] + 0.1)
T["exit"] = round(CUES[-1][1] + 0.2, 2)
T["DUR"] = round(math.ceil((END[0] + 1.2) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
