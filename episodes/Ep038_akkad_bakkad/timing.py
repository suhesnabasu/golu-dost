"""Ep38 timing: chant lines start on the 120 bpm grid; every other line follows with small gaps. usage: timing.py <lines> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
I = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in I.items()}; ON = {k: v["on"] for k, v in I.items() if "on" in v}
CUES = []; END = [0.0]; C = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; END[0] = t + D[l]; return t
def nx(l, g=.12): return cue(l, END[0] + g)
def grid(l, g=-.06): return cue(l, math.ceil((END[0] + g) * 2 - 1e-6) / 2)
T = {}
cue("h1", .1); nx("h2"); T["headbop"] = 0.55
grid("v1", .1); grid("v2"); grid("v3"); grid("v4")
T["hat"] = C["v4"] + ON["v4"][3]
T["point"] = END[0]                                  # beat of surprise, Golu points to the swing
cue("m1", END[0] + .4); T["mfly"] = C["m1"] + .45
nx("b1", .16); nx("g1"); nx("k1", .1); T["mback"] = C["k1"] + .15; T["ballback"] = C["k1"] + .75
grid("e1", .25); grid("e2"); grid("e3"); grid("e4")
T["bwin"] = C["e4"] + ON["e4"][3]
nx("b2", .14); T["bfly"] = C["b2"] + .1
nx("l1", .35); T["bback"] = C["l1"] - .05; T["con"] = C["l1"] + .2; T["coff"] = C["l1"] + 1.45; T["pon"] = C["l1"] + 1.6
nx("r1", 1.0); T["poff"] = C["r1"] - .44; T["gon"] = C["r1"] - .04
nx("r2", .1); T["goff"] = END[0] + .02
cue("x1", END[0] + .45); T["pause"] = END[0]
cue("x2", END[0] + 1.0); nx("g9", .2)
T["DUR"] = round(math.ceil((END[0] + .42) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; T["ON"] = ON
json.dump(T, open(OUT, "w"), indent=1); print("DUR", T["DUR"], CUES)
