"""Ep62 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
ZOOM = 1.1                                   # 4 beat-steps of the zoom-out
# ---- round 1: Golu's trunk (photo already up at frame 1)
cue("g1", .3)
T["boing"] = E[0] + .05                      # the curl wiggle-sniffs + Golu double-take
E[0] += .35   # (m1 cut for length — card carries "What is it?")
nx("g2", .12); T["sniff"] = C["g2"] + D["g2"] * .55
nx("m1b", .06)
nx("g3", .12); T["pause1"] = E[0] + .05; T["rev1"] = T["pause1"] + 1.15
cue("g4", T["rev1"] + ZOOM - .1); nx("k1", .06); nx("m2", .06)
nx("g5", .12); T["toot"] = E[0] + .1; T["fly"] = T["toot"] + .15
cue("m3", T["fly"] + .7)
# ---- round 2: Bunny's ears
T["c1"] = E[0] + .2
cue("g6", T["c1"] + .4); nx("m3b", .06)
T["taps"] = E[0] + .12; cue("b1", T["taps"] + .45)
cue("g7", E[0] + .65)                        # visible 0.6 s wait, then two nods
T["twitch"] = E[0] + .1
cue("b2", T["twitch"] + .45)
T["rev2"] = E[0] + .1
cue("b3", T["rev2"] + .45); nx("k2", .08); nx("m4", .06)
nx("g8", .1)
# ---- round 3: Golu's eyes (viewer)
T["c2"] = E[0] + .2
cue("g9", T["c2"] + .4); T["blink3"] = C["g9"] + D["g9"] * .5
nx("m4b", .06)
nx("g10", .12); T["pause3"] = E[0] + .05; T["rev3"] = T["pause3"] + 1.35
cue("g11", T["rev3"] + ZOOM - .15); nx("k3", .06); nx("m5", .06)
T["phout"] = E[0] + .1
# ---- recap pairs + lesson pairs
cue("r1", T["phout"] + .35); nx("e1", .05); nx("r2", .08); nx("e2", .05); nx("r3", .08); nx("e3", .05)
nx("l1", .22); nx("f1", .05); nx("l2", .08); nx("f2", .05); nx("l3", .08); nx("f3", .05)
nx("g14", .22); nx("k6", .08)
T["c3"] = E[0] + .25                          # loop click -> trunk photo returns (= frame 1)
T["DUR"] = round(math.ceil((T["c3"] + .6) * 10) / 10, 2)
T["ZOOM"] = ZOOM; T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES))
