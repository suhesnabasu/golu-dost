"""Ep50 timing from real Fish durations. usage: timing.py <lines dir> <out>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
INFO = json.load(open(f"{LD}/info.json")); D = {k: v["dur"] for k, v in INFO.items()}
OVL = {"k1", "b3", "m3"}            # laughter may overlap (different roles)
CUES = []; C = {}; T = {}
def cue(l, t): t = round(t, 3); CUES.append((l, t)); C[l] = t; return t
E = lambda l: C[l] + D[l]
T["g1"] = cue("g1", .5)
T["look"] = 1.25                      # Golu looks up at the empty nail; ghost balloon
T["tap"] = 2.0                        # head-bump + trunk flick: balloon up
T["hang"] = 2.65; T["drift"] = 3.25; T["land1"] = 4.45
cue("g2", T["land1"] + .12)
T["ft"] = max(E("g2") + .05, 5.45)    # Bunny foot taps
cue("b1", T["ft"] + .55)
T["nod"] = E("b1") + .2
T["zoom"] = T["nod"] + .85; T["swat"] = T["zoom"] + .22
# pinball contacts (balloon)
T["c1"] = T["swat"] + .32; T["c2"] = T["c1"] + .42; T["c3"] = T["c2"] + .55; T["land2"] = T["c3"] + .48
cue("m1", T["c1"] - .05)
cue("b2", max(E("m1") + .1, T["land2"] + .2))
T["oknod"] = E("b2") + .15
cue("g3", T["oknod"] + .45)
T["blow"] = C["g3"] + 1.8             # onset of "फूँ" in the take
T["hatoff"] = T["blow"] + .15; T["hatland"] = T["hatoff"] + 1.0
cue("m2", T["hatland"] + .12)
T["up"] = E("m2") + .1                # slow burn: everyone looks up
T["fall"] = T["up"] + 1.3; T["land3"] = T["fall"] + .6
cue("g7", T["land3"] + .1)
T["roll"] = E("g7") + .15; T["rub"] = T["roll"] + .45; T["stick"] = T["rub"] + 1.05
T["tuft"] = T["stick"] + .38
T["shake"] = T["tuft"] + .45
cue("g4", T["shake"] + .5)
cue("g8", E("g4") + .25)              # Golu giggles FIRST
cue("k1", C["g8"] + .45)              # then the kids join
cue("b3", E("g8") + .1)
cue("m3", E("b3") - .45)
cue("g5", max(E("m3") - .6, E("b3") + .1))
cue("g6", E("g5") + .12)
T["pu"] = [C["g6"] + .05, C["g6"] + INFO["g6"]["on2"]]
T["hatback"] = C["g5"] + .2
T["calm"] = E("g6") + .15              # tuft flat, sparkles out
T["unstick"] = T["calm"] + .3; T["top"] = T["unstick"] + .55
T["DUR"] = round(T["top"] + .45 + .55, 2)   # hang .45, drop .55 -> lands exactly at DUR (= frame 1)
end = -1
for l, t in sorted(CUES, key=lambda c: c[1]):
    if l not in OVL: assert t >= end - .06, (l, t, end); end = max(end, t + D[l])
assert max(E(l) for l in C) <= T["DUR"], "voice past DUR"
T["CUES"] = sorted(CUES, key=lambda c: c[1]); T["D"] = D; T["OVL"] = sorted(OVL)
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(" ".join(f"{k}@{v:.2f}-{v+D[k]:.2f}" for k, v in T["CUES"]))
print({k: round(v, 2) for k, v in T.items() if isinstance(v, float)})
