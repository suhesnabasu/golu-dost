"""Ep31 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.16):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
# ---- HOOK
cue("h1", 0.15)
T["plip"] = 0.75                                   # a print plips by Golu's toe → trunk curls
cue("h2", END[0] + 0.15)
# ---- RIDDLE 1 duck
T["r1"] = round(END[0] + 0.2, 2)
cue("c1", T["r1"] + 0.25)
T["p1"] = round(END[0] + 0.05, 2)                  # "तुम बताओ!" pause (1.0 s)
T["rev1"] = round(END[0] + 1.0, 2)
cue("a1", T["rev1"])
cue("k1", END[0] + 0.12)
# ---- RIDDLE 2 cow
T["r2"] = round(END[0] + 0.3, 2)
cue("c2", T["r2"] + 0.25)
T["p2"] = round(END[0] + 0.05, 2)
T["rev2"] = round(END[0] + 1.0, 2)
cue("k2", T["rev2"])
cue("a2", END[0] + 0.12)
T["bell"] = round(END[0] + 0.1, 2); T["hat"] = round(T["bell"] + 0.75, 2)
cue("m2", T["hat"] + 0.1)
# ---- RIDDLE 3 puppy (Bunny waits = viewer's pause)
T["r3"] = round(END[0] + 0.3, 2)
cue("c3", T["r3"] + 0.25)
cue("b1", END[0] + 0.2)
T["p3"] = round(END[0] + 0.05, 2)
T["rev3"] = round(END[0] + 1.0, 2)
cue("b2", T["rev3"])
cue("k3", END[0] + 0.12)
cue("g2", END[0] + 0.15)
# ---- TWIST: Golu's own prints
T["tw"] = round(END[0] + 0.3, 2)
cue("c4", T["tw"] + 0.35)
cue("k4", END[0] + 0.25)
T["laugh"] = cue("g3", END[0] + 0.12)
# ---- lesson, recap, bye
T["lesson"] = cue("l1", END[0] + 0.35)
cue("l2", END[0] + 0.12)
T["recap"] = cue("r1", END[0] + 0.35)
cue("r2", END[0] + 0.15)
T["bye"] = cue("e1", END[0] + 0.3)
e2 = cue("e2", END[0] + 0.14)
T["bowback"] = round(e2 + 0.3, 2)
T["loop"] = round(END[0] + 0.15, 2)
T["DUR"] = round(math.ceil((T["loop"] + 1.25) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
