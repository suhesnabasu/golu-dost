"""Ep32 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.14):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
T["land"] = 0.32                                   # paper star lands on Golu's trunk tip
cue("h1", 0.4)
cue("h2", END[0] + 0.12)
T["starup"] = round(END[0] + 0.1, 2)               # star floats up big to the showcase
cue("s1", T["starup"] + 0.35)
T["pts"] = [round(CUES[-1][1] + 0.25 + j * (D["s1"] - 0.35) / 5, 2) for j in range(5)]
cue("s1b", END[0] + 0.12)
cue("s2", END[0] + 0.12)
cue("s3", END[0] + 0.12)
T["starback"] = round(END[0] + 0.05, 2)
T["breeze"] = round(END[0] + 0.25, 2)              # breeze flips the heart off the garland
T["hat"] = round(T["breeze"] + 0.85, 2)            # heart lands on Mithu
cue("m1", T["hat"] + 0.05)
T["hshow"] = cue("d1", END[0] + 0.15)              # big heart pops in the showcase
cue("d1b", END[0] + 0.1)
T["p1"] = round(END[0] + 0.05, 2); T["rev1"] = round(T["p1"] + 1.0, 2)
cue("d2", T["rev1"])
cue("d3", END[0] + 0.1)
cue("d4", END[0] + 0.12)
T["beat"] = [round(CUES[-1][1] + 0.5, 2), round(CUES[-1][1] + 1.0, 2)]
T["rect"] = round(END[0] + 0.25, 2)
cue("r1", T["rect"] + 0.2)
cue("b1", END[0] + 0.2)
T["p2"] = round(END[0] + 0.05, 2); T["rev2"] = round(T["p2"] + 0.95, 2)
cue("b2", T["rev2"])
cue("k3", END[0] + 0.1)
T["long"] = round(CUES[-1][1] + 0.1, 2)
cue("m2", END[0] + 0.1)
T["short"] = round(CUES[-1][1] + 0.4, 2)
T["win"] = cue("f1", END[0] + 0.15)
T["rectback"] = round(END[0] + 0.1, 2)
cue("g2", END[0] + 0.12)
T["recap"] = cue("rc", END[0] + 0.3)
cue("rk", END[0] + 0.12)
T["bye"] = cue("e1", END[0] + 0.25)
e2 = cue("e2", END[0] + 0.1)
T["bowback"] = round(e2 + 0.35, 2)
T["loop"] = round(END[0] + 0.1, 2)
T["DUR"] = round(math.ceil((T["loop"] + 0.9) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
