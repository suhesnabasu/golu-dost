"""Ep30 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.16):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.15)
cue("h2", END[0] + 0.12)
T["pop"] = round(END[0] + 0.05, 2)                    # Aloo pops up yawning
cue("c1", T["pop"] + 0.45)
# ---- Hindi verse
v1 = cue("v1", END[0] + 0.3)
v2 = cue("v2", END[0] + 0.14); T["sleep"] = round(v2 + D["v2"] * 0.55, 2)
v3 = cue("v3", END[0] + 0.3); T["wind"] = round(v3 + 0.02, 2); T["shiver"] = round(v3 + D["v3"] * 0.5, 2)
v4 = cue("v4", END[0] + 0.25); T["laugh"] = round(v4 + D["v4"] * 0.6, 2)
v5 = cue("v5", END[0] + 0.25); T["drum"] = round(v5 + 0.05, 2); T["dance"] = round(v5 + D["v5"] * 0.5, 2)
cue("m0", END[0] + 0.1)
# ---- English verse
cue("e1", END[0] + 0.35)
e2 = cue("e2", END[0] + 0.14); T["e_shiver"] = round(e2 + D["e2"] * 0.6, 2)
cue("e3", END[0] + 0.2)
e4 = cue("e4", END[0] + 0.14)
T["cap"] = round(e4 + D["e4"] * 0.82, 2); T["hat"] = round(T["cap"] + 0.75, 2)
cue("m1", max(END[0] + 0.14, T["hat"] + 0.1))
# ---- recap (call & response)
cue("r0", END[0] + 0.3)
for s in "abcd":
    cue("r1" + s, END[0] + (0.3 if s == "a" else 0.2))
    cue("r2" + s, END[0] + 0.1)
# ---- viewer + end
cue("y1", END[0] + 0.35)
cue("y2", END[0] + 0.1)
T["bye"] = cue("g1", END[0] + 1.6)                   # 1.6 s dance-along with the viewer
cue("m2", END[0] + 0.14)
T["loop"] = round(END[0] + 0.1, 2)
T["DUR"] = round(math.ceil((END[0] + 1.0) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
