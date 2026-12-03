"""Ep19 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.15):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}; PAUSE = 1.0
T["h1"] = cue("h1", 0.2)
T["q1"] = cue("q1", END[0] + 0.12)
T["bun_in"] = round(END[0] + 0.0, 2)
T["b1"] = cue("b1", T["bun_in"] + 0.3)
T["x1"] = round(END[0] + 0.05, 2)
T["c1"] = cue("c1", END[0] + 0.25)
T["r1"] = cue("r1", END[0] + PAUSE)
T["m1"] = cue("m1", END[0] + 0.12)
T["a1"] = cue("a1", END[0] + 0.12)
T["f1"] = cue("f1", END[0] + 0.15)
T["hide1"] = round(END[0] + 0.3, 2)
T["peek2"] = round(T["hide1"] + 0.3, 2)
T["b2a"] = cue("b2a", T["peek2"] + 0.4)
T["c2"] = cue("c2", END[0] + 0.2)
T["b2b"] = cue("b2b", END[0] + PAUSE)
T["s2"] = cue("s2", END[0] + 0.1)
T["r2"] = cue("r2", END[0] + 0.12)
T["m2"] = cue("m2", END[0] + 0.12)
T["a2"] = cue("a2", END[0] + 0.12)
T["f2"] = cue("f2", END[0] + 0.15)
T["hide2"] = round(END[0] + 0.3, 2)
T["peek3"] = round(T["hide2"] + 0.3, 2)
T["m3a"] = cue("m3a", T["peek3"] + 0.55)
T["c3"] = cue("c3", END[0] + 0.15)
T["r3"] = cue("r3", END[0] + PAUSE)
T["m3"] = cue("m3", END[0] + 0.15)
T["a3"] = cue("a3", END[0] + 0.12)
T["f3"] = cue("f3", END[0] + 0.15)
T["feather"] = round(T["f3"] + D["f3"] * 0.55, 2)
T["m4"] = cue("m4", END[0] + 0.12)
T["hide3"] = round(END[0] + 0.2, 2)
T["l1"] = cue("l1", END[0] + 0.2)
T["l2"] = cue("l2", END[0] + 0.12)
T["k1"] = cue("k1", END[0] + 0.2)
T["k2"] = cue("k2", END[0] + 0.12)
T["g2"] = cue("g2", END[0] + 0.2)
T["g3"] = cue("g3", END[0] + 0.12)
T["DUR"] = round(math.ceil((END[0] + 0.8) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
