"""Ep51 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
CUES = []; E = [0.0]; T = {}
def cue(l, t):
    t = round(t, 3); CUES.append((l, t)); E[0] = max(E[0], t + D[l]); return t
def nx(l, g=.1): return cue(l, E[0] + g)
def grid(ids, g0=.12, step=.56, gap=.04):
    """numbers on a steady pulse: each starts on the grid, never before the previous one ends (+gap)"""
    t = E[0] + g0; out = []
    for l in ids:
        t = max(t, E[0] + gap) if out else t
        out.append(cue(l, t)); t = t + step
    return out
cue("g1", .35)
T["spring"] = .3                    # tinsel springs out of the box just before "अरे!"
nx("m1", .12)
nx("g2", .15); nx("g3", .1)
T["row"] = CUES[-1][1] + D["g3"] * .7
grid(["h1", "h2", "h3"]); grid(["e1", "e2", "e3"], .1, .5)
grid(["h4", "h5", "h6"], .25); grid(["e4", "e5", "e6"], .1, .5)
T["taps"] = E[0] + .15; nx("b1", .55)
nx("g6", .15)
T["bzoom"] = E[0] + .1
grid(["bh7", "bh8", "bh9"], .4, .8, .22); grid(["e7", "e8", "e9"], .1, .5)
nx("g7", .25)
T["star"] = CUES[-1][1] + D["g7"] * .62          # star floats up on "ये तारा"
cue("e10", T["star"] + .85); T["lights"] = CUES[-1][1]
nx("m2", .1)
nx("g8", .15); nx("k6", .06)
nx("r0", .3)
grid(["h1", "h2", "h3", "h4", "h5", "h6", "h7", "h8", "h9", "h10"], .1, .5, .03)
grid(["e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8", "e9", "e10"], .15, .48, .03)
nx("g9", .25); nx("k7", .06)
T["DUR"] = round(math.ceil((E[0] + 1.0) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}" for k, v in CUES))
