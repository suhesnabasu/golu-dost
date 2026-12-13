"""Ep34 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.14):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.15)
h2 = cue("h2", END[0] + 0.1)
T["pop"] = round(h2 - 0.05, 2)                       # cow pops up as Mithu says "Moo! Moo!"
c1 = cue("c1", END[0] + 0.2)
T["cowdown"] = round(END[0] + 0.05, 2)
# ---- Hindi verse (our own words)
v1 = cue("v1", END[0] + 0.3)
v2 = cue("v2", END[0] + 0.12); T["cow"] = round(v2 + D["v2"] * 0.38, 2)
v3 = cue("v3", END[0] + 0.12)
v4 = cue("v4", END[0] + 0.2); T["duck"] = round(v4 + 0.05, 2)
v5 = cue("v5", END[0] + 0.2); T["pup"] = round(v5 + 0.05, 2)
T["straw"] = round(v5 + D["v5"] * 0.55, 2); T["hat"] = round(T["straw"] + 0.7, 2)
cue("m1", max(END[0] + 0.12, T["hat"] + 0.05))
T["oonie"] = round(END[0] + 0.1, 2)                    # shy peek, then "मैं-मैं! मैं भी!"
o1 = cue("o1", T["oonie"] + 0.35); T["perk"] = round(o1 + D["o1"] * 0.55, 2)
# ---- English verse (traditional text)
e1 = cue("e1", END[0] + 0.35)
e2 = cue("e2", END[0] + 0.12); T["e_cow"] = round(e2 + D["e2"] * 0.45, 2)
e3 = cue("e3", END[0] + 0.12)
e4 = cue("e4", END[0] + 0.12)
# ---- learning twist
t1 = cue("t1", END[0] + 0.35)
# ---- recap (call & response), card "किसकी क्या आवाज़?"
T["recap"] = round(END[0] + 0.25, 2)
for s in "abcd":
    cue("r1" + s, END[0] + (1.05 if s == "a" else 0.16))
    cue("r2" + s, END[0] + 0.1)
# ---- viewer pause + elephant twist
x1 = cue("x1", END[0] + 0.35); T["pause"] = round(END[0] + 0.05, 2)
x2 = cue("x2", END[0] + 1.0)                            # 1.0 s viewer pause (music dips)
T["laugh"] = round(END[0] + 0.05, 2)
T["bye"] = cue("g1", END[0] + 0.6)
cue("m2", END[0] + 0.12)
T["bowback"] = round(END[0] - 0.3, 2)
T["loop"] = round(END[0] + 0.25, 2)
T["DUR"] = round(math.ceil((END[0] + 1.0) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
