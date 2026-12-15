"""Ep39 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.12):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}; W = .95
cue("g1", .12); cue("m1", END[0] + .12)
T["t1"] = round(END[0] + .1, 2)
cue("g2", T["t1"] + .3); cue("k1", 0); cue("g2b", 0)
T["p1"] = round(END[0] + .05, 2); cue("o1", T["p1"] + W); T["r1"] = round(END[0], 2)
cue("g3", T["r1"] + .15); cue("k2", 0)
T["t2"] = round(END[0] + .2, 2); cue("g4", T["t2"] + .3); cue("k3", 0)
T["p2"] = round(END[0] + .05, 2); cue("m2", T["p2"] + W); T["r2"] = round(END[0], 2)
cue("g5", T["r2"] + .15); cue("k4", 0)
T["t3"] = round(END[0] + .2, 2); cue("g6", T["t3"] + .3); cue("k5", 0); cue("b1", 0)
T["p3"] = round(END[0] + .05, 2); cue("b2", T["p3"] + W); T["r3"] = round(END[0], 2)
cue("g7", T["r3"] + .15); cue("k6", 0)
T["tuft"] = round(END[0] + .05, 2); T["hat"] = round(T["tuft"] + .6, 2)
cue("m3", T["hat"] + .05); cue("h1", 0)
cue("g8", END[0] + .2); T["pop"] = round(END[0] + .35, 2)
cue("g9", T["pop"] + .25)
T["rec"] = round(END[0] + .45, 2); cue("r1", T["rec"] + .05)
T["rw"] = [round(CUES[-1][1] + D["r1"] * k, 2) for k in (0, .36, .68)]
cue("k7", 0)
T["you"] = cue("g10", END[0] + .25); T["pause"] = round(END[0], 2)
T["bye"] = cue("e1", END[0] + 1.0); cue("k8", 0)
T["back"] = round(CUES[-1][1] + .25, 2); T["dive"] = round(max(END[0] - .1, T["back"] + .85), 2)
T["loop"] = round(T["dive"] + .45, 2); T["DUR"] = round(math.ceil((T["loop"] + .4) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1); print("DUR", T["DUR"]); print(CUES)
