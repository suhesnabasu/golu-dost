"""Ep26 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.16):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.15)
T["hop"] = round(END[0] + 0.05, 2)               # fallen bloom hops onto the outside of Golu's trunk tip
T["stick"] = round(T["hop"] + 0.45, 2)
cue("h2", T["stick"] + 0.1)
T["orange"] = cue("o1", END[0] + 0.2)
cue("o1b", END[0] + 0.12)
cue("o2", END[0] + 0.16)
cue("o3", END[0] + 0.16)
# ---- pink (Bunny waits her turn)
T["pink"] = cue("p1", END[0] + 0.3)
T["zoomB"] = round(END[0] + 0.05, 2)
T["paw"] = cue("p2", T["zoomB"] + 0.45)
T["nod"] = round(END[0] + 0.02, 2)
T["pause1"] = round(END[0] + 0.3, 2)             # card "तुम बताओ!" + 1.0 s viewer pause
T["ans1"] = cue("p3", T["pause1"] + 1.0)
cue("p4", END[0] + 0.16)
cue("p5", END[0] + 0.16)
# ---- purple (kids answer, bloom becomes Mithu's hat #19)
T["purple"] = cue("u1", END[0] + 0.3)
T["pause2"] = round(END[0] + 0.05, 2)
T["ans2"] = cue("u2", T["pause2"] + 1.0)
T["shoot"] = round(T["ans2"] + 0.1, 2)
T["hat"] = round(T["shoot"] + 0.7, 2)
cue("u3", max(END[0] + 0.16, T["hat"] + 0.1))
cue("u4", END[0] + 0.16)
cue("u5", END[0] + 0.16)
# ---- brown (the clay pot)
T["brown"] = cue("b1", END[0] + 0.3)
cue("b2", END[0] + 0.16)
cue("b3", END[0] + 0.16)
# ---- recap, lesson, end
T["again"] = cue("y0", END[0] + 0.3)
T["recap"] = cue("y1", END[0] + 0.16)
T["recap2"] = cue("y2", END[0] + 0.2)
T["lesson"] = cue("l1", END[0] + 0.3)
cue("l2", END[0] + 0.16)
T["you"] = cue("e1", END[0] + 0.3)
T["pause3"] = round(END[0], 2)
T["bye"] = cue("e2", END[0] + 1.0)
cue("e3", END[0] + 0.16)
T["loop"] = round(END[0] + 0.15, 2)
T["DUR"] = round(math.ceil((END[0] + 1.0) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
