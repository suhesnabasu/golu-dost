"""Ep27 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.15):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.12)                                   # frame 1: giant mouse shadow, Golu jumps back
cue("m1", END[0] + 0.15)                          # Mithu: "बड़ा! बड़ा!"
T["shrink"] = round(END[0] + 0.1, 2)              # Chunmun walks away from the torch: shadow shrinks (0.8 s)
T["peek"] = round(T["shrink"] + 0.75, 2)          # real Chunmun peeks from the sheet's right edge + waves
cue("g1", T["peek"] + 0.25)
cue("g2", END[0] + 0.2)
cue("k1", END[0] + 0.12)
T["grow"] = round(END[0] + 0.05, 2)               # Chunmun back to the torch: shadow grows big again (demo)
cue("f1", T["grow"] + 0.1)
T["hide"] = round(END[0] + 0.1, 2)                # shadow gone, Chunmun busy behind the sheet
cue("g3", T["hide"] + 0.1)
# riddle 1 — kite
T["s1"] = round(END[0] + 0.25, 2)
cue("g4", T["s1"] + 0.35)
T["ask1"] = round(END[0] + 0.1, 2)                # तुम बताओ! + 1.0 s pause (ticks)
cue("b1a", T["ask1"] + 1.1)
T["nod"] = round(END[0] + 0.05, 2)                # Golu nods
cue("b1b", T["nod"] + 0.45)
T["rev1"] = round(CUES[-1][1] + 0.12, 2)          # kite pops out in colour
T["fly1"] = round(END[0] + 0.3, 2)               # kite glides to Mithu's head (0.8 s)
T["hat"] = round(T["fly1"] + 0.8, 2)
cue("m2", T["fly1"] + 0.2)
cue("m3", max(T["hat"] + 0.1, END[0] + 0.15))
# riddle 2 — bell
T["s2"] = round(END[0] + 0.2, 2)
cue("g5", T["s2"] + 0.4)
T["ask2"] = round(END[0] + 0.1, 2)
cue("o1", T["ask2"] + 1.1)
T["rev2"] = round(CUES[-1][1] + 0.1, 2)
cue("m4", END[0] + 0.3)
cue("g8", END[0] + 0.15)
T["out2"] = round(END[0] + 0.05, 2)
# riddle 3 — umbrella
T["s3"] = round(END[0] + 0.2, 2)
cue("g6", T["s3"] + 0.4)
T["ask3"] = round(END[0] + 0.1, 2)
cue("k2", T["ask3"] + 1.1)
T["rev3"] = round(CUES[-1][1] + 0.1, 2)
T["open"] = round(T["rev3"] + 0.45, 2)
cue("m5", T["open"] + 0.35)
T["out3"] = round(END[0] + 0.1, 2)
# twist — Chunmun pushes the torch out in front of Golu: Golu's own big shadow on the sheet
T["torch"] = round(T["out3"] + 0.15, 2)           # torch slides out (0.8 s)
T["beam"] = round(T["torch"] + 0.8, 2)
cue("b2", T["beam"] + 0.25)
cue("g7", END[0] + 0.2)
# recap + end
cue("r1", END[0] + 0.3)
cue("r2", END[0] + 0.15)
T["you"] = cue("e1", END[0] + 0.35)
T["pause"] = round(END[0], 2)
T["bye"] = cue("e2", END[0] + 0.9)
cue("e3", END[0] + 0.12)
T["back"] = round(CUES[-1][1] + 0.1, 2)           # torch + Chunmun slide back behind the sheet (0.6 s)
T["loop"] = round(max(END[0] + 0.15, T["back"] + 0.75), 2)   # giant mouse shadow rises again = frame 1
T["DUR"] = round(math.ceil((T["loop"] + 0.6) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
