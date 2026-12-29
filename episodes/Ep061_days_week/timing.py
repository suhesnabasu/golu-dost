"""Ep61 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); E[0] = max(E[0], t + D[l]); return t
def nx(l, g=.1): return cue(l, E[0] + g)
def pairs(ks, hpre="h", g0=.12, gin=.04, gout=.1):
    for k in ks:
        nx(f"{hpre}{k}", g0 if k == ks[0] else gout); nx(f"e{k}", gin)
T["spring"] = .3
cue("g1", .5)
nx("m1", .12)
nx("b0", .15)
nx("g2", .15); T["slots"] = CUES[-1][1] + D["g2"] * .6; nx("k1", .08)
pairs([1, 2, 3, 4], g0=.2)
T["taps"] = E[0] + .15; nx("b1", .35)
nx("g6", .45)                      # 0.6 s wait, then two nods
T["b5"] = E[0] + .1
nx("bh5", .2); nx("e5", .06); nx("m2", .08)
nx("bh6", .2); nx("e6", .06); nx("bh7", .14); nx("e7", .06)
nx("g7", .25); T["star"] = CUES[-1][1] + D["g7"] * .55
nx("k6", .08)
nx("b2a", .2); nx("b2b", .08); T["well"] = E[0]; nx("m3", .1)
nx("r0", .2)
pairs([1, 2, 3, 4, 5, 6, 7], g0=.1, gin=.03, gout=.07)
nx("g9", .25); nx("k7", .06)
T["DUR"] = round(math.ceil((E[0] + .9) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES))
