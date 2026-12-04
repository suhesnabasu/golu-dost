"""Ep20 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.12):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}; FLY = 0.55
T["h1"] = cue("h1", 0.25)
T["oon_up"] = round(END[0] + 0.02, 2)
T["n1"] = cue("n1", T["oon_up"] + 0.2)
for i, (c, m, k) in enumerate([("c1", "m1", "k1"), ("c2", "m3", "k2"), ("c3", "m4", "k3"), ("c4", "m5", "k4")], 1):
    T[f"toss{i}"] = round(END[0] + (-0.35 if i > 1 else -0.25), 2)
    T[f"land{i}"] = round(T[f"toss{i}"] + FLY, 2)
    T[c] = cue(c, T[f"land{i}"] + 0.02)
    T[m] = cue(m, END[0] + 0.08)
    T[k] = cue(k, END[0] + 0.08)
    if i == 1:
        T["flake"] = round(T[k] - 0.2, 2)          # snowflake drifts down onto Mithu while the kids sing
        T["flake_land"] = round(END[0] + 0.05, 2)
        T["m2"] = cue("m2", T["flake_land"] + 0.05)
T["warm"] = round(END[0] + 0.05, 2)
T["w1"] = cue("w1", T["warm"] + 0.1)
T["w2"] = cue("w2", END[0] + 0.12)
T["l1"] = cue("l1", END[0] + 0.2)
T["l2"] = cue("l2", END[0] + 0.1)
T["r1a"] = cue("r1a", END[0] + 0.2)
T["r1b"] = cue("r1b", END[0] + 0.08)
T["r2"] = cue("r2", END[0] + 0.12)
T["g1"] = cue("g1", END[0] + 0.2)
T["g2"] = cue("g2", END[0] + 0.1)
T["DUR"] = round(math.ceil((END[0] + 0.75) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
