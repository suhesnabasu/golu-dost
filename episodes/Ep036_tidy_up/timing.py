"""Ep36 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.15):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.12)                                   # frame 1: foot on the car, wobble
T["top"] = 0.55                                   # the top flips up (0.75 s) -> Mithu's hat
T["hat"] = round(T["top"] + 0.75, 2)
cue("m1", max(END[0] + 0.15, T["hat"] + 0.1))
cue("b1", END[0] + 0.2)
cue("g1", END[0] + 0.25)
cue("k1", END[0] + 0.12)
cue("g2", END[0] + 0.3)
T["blk"] = round(CUES[-1][1] + 0.35, 2)          # 3 blocks hop into the box (0.45 s apart)
cue("m2", max(END[0] + 0.15, T["blk"] + 1.4))
cue("b2", END[0] + 0.3)
T["nod"] = round(END[0] + 0.1, 2)
cue("b3", T["nod"] + 0.45)
T["zoom"] = round(CUES[-1][1] + 0.05, 2)          # Bunny zooms off, streak, car pops on shelf, back (1.0 s)
cue("m3", END[0] + 0.15)
T["well"] = round(END[0] + 0.1, 2)               # nod-wave + "शाबाश! / Well done!" card (no voice)
T["wellend"] = round(T["well"] + 0.75, 2)
cue("g4", T["well"] + 0.95)
T["lift"] = round(CUES[-1][1] + 0.15, 2)          # teddy carried to the cubby (1.1 s)
T["ball"] = round(T["lift"] + 0.25, 2)            # ball revealed as the teddy lifts
cue("b4", max(END[0] + 0.15, T["lift"] + 0.9))
cue("m4", END[0] + 0.2)
T["drop"] = round(CUES[-1][1] + 0.2, 2)           # top falls into the box
cue("g5", END[0] + 0.25)
T["sweep"] = round(CUES[-1][1] + 0.3, 2)
cue("m5", END[0] + 0.12)
cue("g6", END[0] + 0.3)
cue("k4", END[0] + 0.12)
cue("r1", END[0] + 0.35)
cue("r2", END[0] + 0.15)
T["you"] = cue("e1", END[0] + 0.35)
T["pause"] = round(END[0], 2)
T["bye"] = cue("e2", END[0] + 1.0)
cue("e3", END[0] + 0.12)
T["bounce"] = round(CUES[-1][1] + 0.1, 2)          # Bunny's ball bounce -> bonk the box
T["reset"] = round(max(END[0] + 0.1, T["bounce"] + 0.9), 2)   # magic boing: toys spring back (0.5 s)
T["DUR"] = round(math.ceil((T["reset"] + 0.75) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
