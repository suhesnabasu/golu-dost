"""Ep15 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.15):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
T["h1"] = cue("h1", 0.1)
T["swing"] = round(max(0.35, END[0] - 0.35), 2)       # trunk swing on "गाजर!"
T["hit"] = round(T["swing"] + 0.2, 2)                  # carrots scatter
T["hat"] = round(T["hit"] + 0.5, 2)                    # one carrot lands on Mithu
T["m1"] = cue("m1", T["hat"] + 0.1)
T["bun_in"] = round(END[0] + 0.1, 2)
T["b1"] = cue("b1", T["bun_in"] + 0.45)
T["b2"] = cue("b2", END[0] + 0.2)
T["push"] = round(END[0] + 0.15, 2)                    # camera pushes in on Golu
T["g1"] = cue("g1", T["push"] + 0.2)
T["g1b"] = cue("g1b", END[0] + 0.25)
T["g2"] = cue("g2", END[0] + 0.25)
T["g3"] = cue("g3", END[0] + 0.3)
T["breath"] = round(END[0] + 0.05, 2)                  # big breath in (0.7) + out (0.7)
T["g4"] = cue("g4", T["breath"] + 1.5)
T["k1"] = cue("k1", END[0] + 0.2)
T["m2"] = cue("m2", END[0] + 0.15)
T["b3"] = cue("b3", END[0] + 0.3)
T["k2"] = cue("k2", END[0] + 0.15)
T["g5"] = cue("g5", END[0] + 0.3)
T["m2b"] = cue("m2b", END[0] + 0.15)
T["mont"] = round(END[0] + 0.25, 2)                    # rebuild montage: 6 carrots, one every 0.55 s
T["m3"] = cue("m3", T["mont"] + 6 * 0.55 + 0.1)
T["toss"] = round(T["m3"] + 0.25, 2)
T["smile"] = round(END[0] + 0.3, 2)
T["g6"] = cue("g6", T["smile"] + 0.25)
T["g7"] = cue("g7", END[0] + 0.4)
T["a1"] = cue("a1", END[0] + 0.9)                      # thinking pause: the child answers
T["a2"] = cue("a2", END[0] + 0.3)
T["g8"] = cue("g8", END[0] + 0.35)
T["k3"] = cue("k3", END[0] + 0.15)
T["DUR"] = round(math.ceil((END[0] + 1.1) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
