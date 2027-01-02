"""Ep69 timing from real Fish durations. usage: timing.py <lines dir with info.json> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
ALIAS = {}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.1): return cue(l, E[0] + g)
T["zoom"] = .12
cue("b0", .3); T["riffle"] = E[0] - .35; T["hatfly"] = T["riffle"] + .45
cue("m1", T["hatfly"] + .75); nx("g2", .12); nx("k1", .05)
for k in range(1, 13):
    nx(f"h{k}", .16 if k in (1, 4, 7) else .08); nx(f"k{k}x", .04)
    if k == 6: nx("m2", .08)
    if k == 9:
        T["taps"] = E[0] + .15; cue("b1", T["taps"] + .5); T["nod1"] = E[0] + .15; T["nod2"] = E[0] + .45
        cue("g3", T["nod2"] - .05)
nx("g4", .18); T["burst"] = C["g4"] + .05
nx("r0", .15)
for k in range(1, 13): nx(f"r{k}", .2 if k == 1 else .03)
nx("x1", .2); nx("k5", .05)
T["DUR"] = round(math.ceil((E[0] + .85) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; T["ALIAS"] = ALIAS; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
