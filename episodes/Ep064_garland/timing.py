"""Ep64 timing from real Fish durations (tl/info.json). usage: python3 timing.py tl timing.json"""
import json, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
OVL = {"k1", "b3", "m3"}
CUES = []; C = {}; T = {}
def cue(l, t): t = round(t, 3); CUES.append((l, t)); C[l] = t; return t
E = lambda l: C[l] + D[l]
# HOOK: left end mid-FLOP (flop began at -0.25 s), Golu on tiptoe at the right hook
T["flop0"] = -0.25; T["flop1"] = 0.35
cue("g1", .45)
T["hookR"] = 1.3; T["down"] = 1.45
T["walk1"] = (1.55, 2.35)                 # right -> left post
T["grab1"] = 2.6; T["rise1"] = (2.7, 3.15); T["hookL"] = 3.15
T["slip"] = 3.3; T["slip1"] = 3.75
cue("g2", 3.8)
T["cam"] = E("g2") + .05                  # take: look to camera
T["ghost2"] = 4.45
T["taps"] = 5.05
cue("b1", 5.55)
T["nods"] = (6.05, 6.4)
T["zip"] = 6.9; T["zipend"] = 7.15; T["bgrab"] = 7.3; T["braise"] = 7.5
T["hops"] = [7.75, 8.2, 8.6, 8.95, 9.25, 9.55]
T["pop"] = 9.7; T["bslip"] = 9.8; T["land"] = 10.15
cue("m1", 10.2)
cue("b2", E("m1") + .1)
T["oknod"] = E("b2") + .1
T["bback"] = E("b2") + .25
T["walk2"] = (C["b2"] + .2, C["b2"] + .8)
T["grabM"] = T["walk2"][1] + .35
T["riseM"] = (T["grabM"] + .15, T["grabM"] + .55)
cue("g3", T["riseM"][1] + .05)
T["sling"] = E("g3") + .05; T["drape"] = T["sling"] + .45
cue("g4", T["drape"] + .6)
cue("g7", E("g4") + .25)
T["mfly"] = E("g7") + .05; T["mgrab"] = T["mfly"] + .55; T["mnail"] = T["mgrab"] + .6
T["ends"] = T["mnail"] + .1; T["endsin"] = T["ends"] + .35
T["tassel"] = T["endsin"] + .15; T["mback"] = T["tassel"] + .25; T["mhome"] = T["mback"] + .6
T["gwalk"] = (T["mgrab"] + .05, T["mgrab"] + .6)
cue("m2", T["mhome"] + .1)
cue("g5", E("m2") + .15)                   # Golu laughs FIRST
cue("k1", C["g5"] + .35)
cue("b3", C["g5"] + .5)
cue("m3", E("b3") - .3)
cue("g6", max(E("g5"), E("m3") - .5) + .15)
T["lp"] = E("g6") + .2
T["DUR"] = round(T["lp"] + .85, 2)
end = -1
for l, t in sorted(CUES, key=lambda c: c[1]):
    if l not in OVL: assert t >= end - .06, (l, t, end); end = max(end, t + D[l])
assert max(E(l) for l in C) <= T["DUR"] - .3, "voice past DUR"
T["CUES"] = sorted(CUES, key=lambda c: c[1]); T["D"] = D; T["OVL"] = sorted(OVL)
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}-{v+D[k]:.2f}" for k, v in T["CUES"]))
