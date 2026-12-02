"""Ep17 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir|EST> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
if LD == "EST":
    L = json.load(open("/home/claude/work/lines.json"))
    D = {l[0]: round(0.35 + 0.075 * len(l[3]), 2) for l in L}
else:
    D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.15):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
T["gust"] = 0.15                                    # gust lifts mitten A into the tree (lands 0.95)
T["h1"] = cue("h1", 0.55)
T["m1"] = cue("m1", END[0] + 0.15)
T["bun_in"] = round(END[0] + 0.1, 2)               # Bunny zooms in from the left
T["b1"] = cue("b1", T["bun_in"] + 0.35)
T["jump1"] = round(END[0] + 0.1, 2); T["jump2"] = round(T["jump1"] + 0.6, 2)
T["b2"] = cue("b2", T["jump2"] + 0.55)
T["sad"] = round(END[0] + 0.15, 2)                  # push-in on Oonie, ears droop, music dips (1.1 s)
T["g1"] = cue("g1", T["sad"] + 1.1)
T["g2"] = cue("g2", END[0] + 0.3)
T["k1"] = cue("k1", END[0] + 0.2)
T["n2"] = cue("n2", END[0] + 0.25)
T["tug"] = round(END[0] + 0.15, 2)                  # Mithu tugs, mitten flops on his head
T["m2"] = cue("m2", T["tug"] + 0.45)
T["reach"] = round(END[0] + 0.15, 2)               # Golu's trunk goes up
T["g3"] = cue("g3", T["reach"] + 0.15)
T["drop"] = round(CUES[-1][1] + D["g3"] * 0.45, 2) # mitten slides off Mithu's head onto the trunk
T["swing"] = round(END[0] + 0.1, 2)                # trunk swings, mitten flies to the bush
T["n3"] = cue("n3", T["swing"] + 0.6)
T["k2"] = cue("k2", END[0] + 0.15)
T["m3"] = cue("m3", END[0] + 0.15)
T["gust2"] = round(END[0] + 0.15, 2)
T["g4"] = cue("g4", T["gust2"] + 0.35)
T["n4"] = cue("n4", END[0] + 0.25)
T["n5"] = cue("n5", END[0] + 0.15)
T["puff"] = round(CUES[-1][1] + 0.2, 2)            # wool puff flies to the trunk tip
T["g5"] = cue("g5", T["puff"] + 0.7)
T["g6"] = cue("g6", END[0] + 0.35)
T["pause"] = round(END[0] + 0.05, 2)               # 1.1 s answer pause
T["k3"] = cue("k3", T["pause"] + 1.1)
T["m4"] = cue("m4", END[0] + 0.15)
T["g7"] = cue("g7", END[0] + 0.25)
T["k4"] = cue("k4", END[0] + 0.15)
T["DUR"] = round(math.ceil((END[0] + 1.0) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
