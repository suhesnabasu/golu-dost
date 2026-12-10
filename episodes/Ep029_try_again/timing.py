"""Ep29 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.16):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
# ---- HOOK: toss → flop on head
h = cue("h1", 0.12)
T["flop"] = round(h + D["h1"] - 0.05, 2)
cue("h2", T["flop"] + 0.35)
# ---- try 1 over: kite slides off
T["slide"] = cue("g1", END[0] + 0.15)
# ---- try 2: Bunny asks, waits, Golu nods, zoom
T["ask"] = cue("b1", END[0] + 0.35)
T["nod"] = round(END[0] + 0.1, 2)
T["dash"] = round(END[0] + 0.55, 2)
T["back"] = round(T["dash"] + 0.45, 2)
T["flip"] = round(T["back"] + 0.35, 2)
cue("b2", T["flip"] + 0.12)
# ---- feeling
T["sit"] = round(END[0] + 0.2, 2)
cue("g2", T["sit"] + 0.3)
# ---- Oonie
T["oon"] = round(END[0] + 0.25, 2)
cue("o1", T["oon"] + 0.4)
T["try"] = cue("o2", END[0] + 0.2)
cue("k1", END[0] + 0.12)
T["breeze"] = cue("o3", END[0] + 0.25)
# ---- try 3: team launch
T["hold"] = cue("b4", END[0] + 0.2)
T["stand"] = cue("g3", END[0] + 0.15)
T["spool"] = round(T["stand"] + 0.5, 2)
g3b = cue("g3b", END[0] + 0.25)
T["launch"] = round(g3b + 0.15, 2); T["fly"] = round(T["launch"] + 1.1, 2)
cue("g4", T["fly"] - 0.1)
cue("k2", END[0] + 0.12)
# ---- bow → Mithu's hat
T["bow"] = round(END[0] + 0.1, 2); T["hat"] = round(T["bow"] + 0.75, 2)
cue("m2", T["hat"] + 0.1)
cue("b3", END[0] + 0.15)
cue("g5", END[0] + 0.15)
# ---- lesson, viewer, bye
T["lesson"] = cue("l1", END[0] + 0.35)
cue("l2", END[0] + 0.12)
T["you"] = cue("y1", END[0] + 0.35)
T["pause"] = round(END[0] + 0.05, 2)
cue("y2", END[0] + 0.85)
T["bye"] = cue("e1", END[0] + 0.3)
e2 = cue("e2", END[0] + 0.14)
T["bowback"] = round(e2 + 0.35, 2)
T["loop"] = round(END[0] + 0.15, 2)
T["DUR"] = round(math.ceil((T["loop"] + 1.35) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
