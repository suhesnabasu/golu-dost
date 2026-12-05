"""Ep21 timing: real Fish durations -> cue sheet + story event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.15):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.2)
cue("h2", END[0] + 0.12)
T["boing"] = round(END[0] + 0.1, 2)            # bow pops off the teddy
T["bow_land"] = round(T["boing"] + 0.6, 2)     # lands on Mithu = hat #14
T["topple"] = round(T["boing"] + 0.15, 2)      # teddy topples gently onto the rug
cue("m1", T["bow_land"] + 0.12)
cue("m2", END[0] + 0.12)
T["sad"] = round(END[0] + 0.2, 2)
cue("s1", T["sad"] + 0.2)
cue("s2", END[0] + 0.2)
cue("s3", END[0] + 0.2)
T["paw"] = round(END[0] + 0.2, 2)
cue("s4", T["paw"] + 0.15)
T["think"] = round(END[0] + 0.1, 2)            # 1.0 s thinking pause (music dips)
T["idea"] = round(T["think"] + 1.0, 2)
cue("i1", T["idea"] + 0.1)
cue("w1", END[0] + 0.2)
cue("w2", END[0] + 0.12)
cue("k1", END[0] + 0.12)
T["zoom"] = round(END[0] + 0.2, 2)             # Bunny zooms the carrot in
cue("b1", T["zoom"] + 0.35)
cue("b2", END[0] + 0.15)
T["plate"] = round(END[0] + 0.15, 2)
cue("g1", T["plate"] + 0.1)
T["bow"] = round(END[0] + 0.2, 2)              # Mithu bows, the bow drops back onto the teddy
cue("m3", T["bow"] + 0.05)
T["bow_back"] = round(T["bow"] + 0.65, 2)
T["picnic"] = round(END[0] + 0.15, 2)          # wordless picnic play beat (~2.5 s incl. the chorus line)
cue("k2", T["picnic"] + 0.9)
T["picnic_end"] = round(max(T["picnic"] + 2.5, END[0] + 0.2), 2)
T["moral"] = cue("l1", T["picnic_end"] + 0.1)
cue("l2", END[0] + 0.15)
T["you"] = cue("e1", END[0] + 0.35)
T["pause"] = round(END[0], 2)                  # 1.0 s pause after the question
T["bye"] = cue("e2", END[0] + 1.0)
cue("e3", END[0] + 0.12)
T["loop"] = round(END[0] + 0.15, 2)            # loop pose hold ~1.1 s
T["DUR"] = round(math.ceil((END[0] + 1.25) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
