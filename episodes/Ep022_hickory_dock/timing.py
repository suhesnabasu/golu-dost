"""Ep22 timing: places every voice line (real Fish durations) and derives the action times.
usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.1):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = round(t + D[lid], 2); return t
T = {}
c = cue("h1", 0.25); T["ch0"] = round(c + D["h1"] * .72, 2)            # "टन!" -> chime, mouse zooms up
cue("h2", END[0] + .2)
cue("m0", END[0] + .1)
cue("c1", END[0] + .15)
cue("m1", END[0] + .1)
cue("v1", END[0] + .3)
c = cue("v2", END[0] + .1); T["sway"] = c
c = cue("v3", END[0] + .1); T["ch1"] = round(c + .08, 2)
c = cue("v4", END[0] + .1); T["down1"] = round(c + .15, 2)
cue("v5", END[0] + .1)
cue("e1", END[0] + .3)
c = cue("e2", END[0] + .1); T["up2"] = round(c + .2, 2)
c = cue("e3", END[0] + .1); T["ch2"] = round(c + D["e3"] * .62, 2)
c = cue("e4", END[0] + .1); T["down2"] = round(c + .15, 2)
c = cue("e5", END[0] + .1); T["half"] = round(c + .3, 2)
c = cue("d1", END[0] + .3); T["ch3"] = round(c + .04, 2); T["ch4"] = round(c + D["d1"] * .34, 2)
cue("d2", END[0] + .1)
cue("m3", END[0] + .1)
T["hop"] = round(END[0] + .1, 2); T["slide"] = round(T["hop"] + .45, 2)
c = cue("t1", T["hop"] + .35)
T["pop"] = round(T["slide"] + 1.1, 2); T["land"] = round(T["pop"] + .6, 2)
cue("m2", T["land"] + .05)
T["back"] = round(END[0] + .15, 2); T["dome2"] = round(T["back"] + .45 + .7, 2)
c = cue("r1", T["dome2"] + .05); T["down3"] = round(c + D["r1"] * .5, 2)
cue("r2", END[0] + .1)
cue("g1", END[0] + .25)
c = cue("g2", END[0] + .1); T["home"] = round(c + .3, 2)
T["loop"] = round(END[0] + .1, 2)
T["DUR"] = round(math.ceil((END[0] + .8) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print({k: v for k, v in T.items() if k not in ("CUES", "D")})
