"""Ep28 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.16):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
h = cue("h1", 0.12)
T["flop"] = round(h + 0.84, 2); T["down"] = round(h + 1.36, 2)          # "धम!" / "नीचे!" in h1
cue("h2", END[0] + 0.12)
T["up"] = cue("c1", END[0] + 0.2)
# ---- Hindi verse
T["verse"] = cue("v1", END[0] + 0.3)
cue("v2", END[0] + 0.14)
v3 = cue("v3", END[0] + 0.14)
T["tip"] = round(v3 + 1.25, 2)                       # "गिरा नीचे"
T["save"] = cue("b1", END[0] + 0.12)                  # Bunny: रजाई! जल्दी!
T["dash"] = round(T["save"] + 0.05, 2); T["slide"] = round(T["save"] + 0.3, 2)
T["fall"] = round(END[0] + 0.05, 2); T["land"] = round(T["fall"] + 0.5, 2)
cue("v4", T["land"] + 0.05)
v5 = cue("v5", END[0] + 0.14)
T["bounce"] = round(v5 + 0.05, 2); T["seat"] = round(T["bounce"] + 0.7, 2)
cue("m0", END[0] + 0.12)
# ---- English verse
T["en"] = cue("e1", END[0] + 0.3)
e2 = cue("e2", END[0] + 0.12)
T["fall2"] = round(e2 + 0.95, 2); T["land2"] = round(T["fall2"] + 0.5, 2)
cue("e3", max(END[0] + 0.12, T["land2"] + 0.1))
e4 = cue("e4", END[0] + 0.12)
T["bounce2"] = round(e4 + 0.05, 2); T["seat2"] = round(T["bounce2"] + 0.7, 2)
T["muf"] = round(T["bounce2"] + 0.35, 2); T["hat"] = round(T["muf"] + 0.75, 2)
cue("m1", max(END[0] + 0.14, T["hat"] + 0.1))
# ---- recap
T["again"] = cue("r0", END[0] + 0.3)
r1 = cue("r1", END[0] + 0.55)
T["r1w"] = [round(r1 + x, 2) for x in (0.0, 0.64, 1.26, 1.88)]
r2 = cue("r2", END[0] + 0.14)
T["r2w"] = [round(r2 + D["r2"] * x, 2) for x in (0.0, 0.25, 0.5, 0.75)]
# ---- lesson, viewer, end
T["lesson"] = cue("l1", END[0] + 0.3)
cue("l2", END[0] + 0.12)
y = cue("y1", END[0] + 0.3); T["you"] = y
T["hup"] = round(y + 0.86, 2); T["hdown"] = round(y + 2.0, 2)
y2 = cue("y2", END[0] + 0.12)
T["hup2"] = y2; T["hdown2"] = round(y2 + D["y2"] * 0.5, 2)
T["pause"] = round(END[0] + 0.05, 2)
T["bye"] = cue("g1", END[0] + 1.0)
cue("m2", END[0] + 0.14)
T["loop"] = round(END[0] + 0.1, 2)
T["DUR"] = round(math.ceil((END[0] + 1.0) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
