"""Ep37 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.16):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}; r = lambda x: round(x, 2)
h = cue("h1", 0.1)
T["bop"] = r(h + 0.15); T["hat"] = r(T["bop"] + 0.75)
cue("h2", T["hat"] + 0.1)
c1 = cue("c1", END[0] + 0.12)
T["k0"] = cue("k0", END[0] + 0.1)
# PROBLEM
T["crown"] = r(END[0] + 0.25); T["droop"] = r(T["crown"] + 0.55)
cue("b1", T["droop"] + 0.1)
T["cross"] = r(END[0] + 0.1)
b2 = cue("b2", T["cross"] + 0.2); T["turn"] = r(b2 + 0.15)
# NOTICE + NAME
T["notice"] = cue("s1", END[0] + 0.4)
cue("m1", END[0] + 0.12)
T["admit"] = cue("b3", END[0] + 0.15)
T["okay"] = cue("g0", END[0] + 0.2)
cue("k1", END[0] + 0.1)
T["you"] = cue("v1", END[0] + 0.3)
T["pause"] = r(END[0] + 0.05)
g1 = cue("g1", T["pause"] + 1.05)
T["in"] = r(g1 + D["g1"] * 0.35); T["out"] = r(g1 + D["g1"] * 0.35 + 1.0)
T["kind"] = cue("b4", max(END[0] + 0.2, T["out"] + 0.45))
T["clap"] = r(END[0] + 0.05)
T["idea"] = r(T["clap"] + 0.6)
m2 = cue("m2", T["idea"] + 0.35)
T["dust"] = r(m2 + 0.15); T["glow"] = r(T["dust"] + 0.75)
cue("b5", T["glow"] + 0.15)
T["cheer"] = cue("k2", END[0] + 0.1)
T["lesson"] = cue("l1", END[0] + 0.3)
cue("l2", END[0] + 0.1)
cue("k3", END[0] + 0.1)
T["bye"] = cue("e1", END[0] + 0.25)
cue("e2", END[0] + 0.1)
T["loop"] = r(END[0] + 0.1)
T["DUR"] = round(math.ceil((END[0] + 0.85) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
