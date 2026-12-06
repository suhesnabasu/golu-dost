"""Ep23 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.12):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.15)
T["slip"] = round(END[0] + 0.05, 2)            # trunk slips -> Golu flops on his bottom (THUD)
T["thud"] = round(T["slip"] + 0.28, 2)
cue("h2", T["thud"] + 0.5)
# ---- riddle 1: carrot
T["r1"] = cue("c1", END[0] + 0.25)
cue("c2", END[0] + 0.1)
T["zoomB"] = round(END[0] + 0.1, 2)             # Bunny zooms forward, stops herself
T["paw"] = cue("c3", T["zoomB"] + 0.45)
T["pause1"] = round(END[0] + 0.05, 2)           # 1.0 s viewer pause
T["ans1"] = cue("c4", T["pause1"] + 1.0)
T["pop1"] = round(T["ans1"] + 0.1, 2)
cue("m1", END[0] + 0.12)
cue("k1", END[0] + 0.12)
T["give"] = round(END[0] + 0.05, 2)             # carrot hops to Bunny's paws
cue("g1", T["give"] + 0.35)
# ---- riddle 2: peas
T["r2"] = cue("p1", END[0] + 0.3)
cue("p1b", END[0] + 0.1)
T["pause2"] = round(END[0] + 0.05, 2)
T["ans2"] = cue("p2", T["pause2"] + 1.0)
T["pop2"] = round(T["ans2"] + 0.05, 2)
cue("m2", END[0] + 0.25)
T["count"] = cue("p3", END[0] + 0.12)
cue("k2", END[0] + 0.15)
T["peas_back"] = round(END[0] + 0.1, 2)
# ---- riddle 3: radish
T["r3"] = cue("r1", END[0] + 0.3)
cue("r1b", END[0] + 0.1)
T["pause3"] = round(END[0] + 0.05, 2)
T["ans3"] = cue("r2", T["pause3"] + 1.0)
T["shoot"] = round(T["ans3"] + 0.15, 2)
T["hat"] = round(T["shoot"] + 0.75, 2)
cue("m3", max(END[0] + 0.12, T["hat"] + 0.1))
cue("r3", END[0] + 0.12)
cue("k3", END[0] + 0.12)
# ---- recap + lesson + end
T["recap"] = cue("y1", END[0] + 0.3)
cue("y2", END[0] + 0.12)
T["lesson"] = cue("l1", END[0] + 0.25)
cue("l2", END[0] + 0.12)
T["you"] = cue("e1", END[0] + 0.3)
T["pause4"] = round(END[0], 2)
T["bye"] = cue("e2", END[0] + 1.0)
cue("e3", END[0] + 0.12)
T["loop"] = round(END[0] + 0.15, 2)
T["DUR"] = round(math.ceil((END[0] + 1.1) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
