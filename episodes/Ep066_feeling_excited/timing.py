"""Ep66 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; C = {}; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); C[l] = t; E[0] = t + D[l]; return t
def nx(l, g=.08): return cue(l, E[0] + g)
cue("b0", .12)
T["hops0"] = [0.0, .55, 1.1]                  # frame 1 = mid-hop (rising); lands .25, hops at .55 / 1.1
T["pop"] = 1.38                                # pennant shakes loose at the 3rd landing
T["hat"] = T["pop"] + 1.0                      # lands on Mithu
cue("m1", max(E[0] + .08, T["hat"] + .05))
nx("g1", .15)
nx("b1", .12); T["hops1"] = [C["b1"] + .1, C["b1"] + D["b1"] * .55, E[0] + .05]
nx("g2", .3)
nx("b1b", .1); T["hop2"] = C["b1b"]
nx("k1", .1); nx("m2", .06)
nx("g3", .15); nx("k2", .06)
nx("b2", .25)
nx("g4", .2); nx("k3", .06)
nx("g7", .12)
cue("g5", E[0] + .25); T["inhale"] = C["g5"]; T["inhale_d"] = max(1.9, D["g5"] + .2)
cue("g6", T["inhale"] + T["inhale_d"] + .15); T["exhale"] = C["g6"]; T["exhale_d"] = max(2.3, D["g6"] + .3)
cue("b3", T["exhale"] + T["exhale_d"] + .15)
T["taps"] = E[0] + .25
cue("b4", T["taps"] + .75)
T["nod"] = E[0] + .65
cue("g8", T["nod"] + .8)
T["lamp"] = E[0] + .3
cue("g9", T["lamp"] + .55)
nx("k4", .08)
nx("g10", .25); T["sleep"] = C["g10"] + D["g10"] * .6
nx("k5", .12); T["mbow"] = C["k5"] + .1
T["tag"] = E[0] + 1.1
T["DUR"] = round(math.ceil((T["tag"] + .7) * 10) / 10, 2)
T["CUES"] = CUES; T["D"] = D; json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES)); print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items() if k not in ("CUES", "D")})
