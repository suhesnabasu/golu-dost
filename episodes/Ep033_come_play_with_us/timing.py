"""Ep33 timing: real Fish durations -> cue sheet + event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.16):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
r = lambda x: round(x, 2)
# ---- HOOK: bop -> ball clips Bunny's crown -> crown flies to Mithu; ball plops into Humpty's lap
h = cue("h1", 0.1)
T["bop"] = r(h + 0.12); T["clip"] = r(T["bop"] + 0.38); T["lap"] = r(T["clip"] + 0.5)
T["hat"] = r(T["clip"] + 0.75)
cue("h2", T["hat"] + 0.12)
# ---- PLAY: Humpty drops the ball back to Golu; catch between Golu and Bunny
T["back"] = r(END[0] + 0.1); T["back_in"] = r(T["back"] + 0.6)
c1 = cue("c1", T["back_in"] + 0.05)
T["toss1"] = r(c1 + D["c1"] * 0.55); T["catch1"] = r(T["toss1"] + 0.55)
b1 = cue("b1", T["catch1"] + 0.02)
T["toss2"] = r(END[0] - 0.15); T["catch2"] = r(T["toss2"] + 0.55)
# ---- PROBLEM: Humpty droops
T["sad"] = r(T["catch2"] + 0.25)
s1 = cue("s1", T["sad"] + 0.9)
cue("m1", END[0] + 0.12)
# ---- VIEWER
T["you"] = cue("v1", END[0] + 0.25)
T["pause"] = r(END[0] + 0.05)
# ---- INVITE
T["inv"] = cue("i1", T["pause"] + 1.05)
cue("k1", END[0] + 0.1)
T["joy"] = r(CUE_T := T["inv"] + D["i1"] * 0.6)
T["down"] = cue("b2", END[0] + 0.2)
i2 = cue("i2", END[0] + 0.15)
T["idea"] = i2
T["up1"] = r(i2 + D["i2"] * 0.55); T["up1_in"] = r(T["up1"] + 0.6)
# ---- PAYOFF: Humpty throws to Golu (g0 catch), Golu tosses back, Bunny's turn
T["th1"] = r(max(END[0] + 0.15, T["up1_in"] + 0.35)); T["th1_in"] = r(T["th1"] + 0.6)
cue("g0", T["th1_in"] + 0.02)
T["up2"] = r(END[0] + 0.1); T["up2_in"] = r(T["up2"] + 0.6)
T["dash"] = r(T["up2_in"] + 0.1)
b3 = cue("b3", T["dash"] + 0.35)
T["nod1"] = r(END[0] + 0.15); T["nod2"] = r(T["nod1"] + 0.4)
T["th2"] = r(T["nod2"] + 0.45); T["th2_in"] = r(T["th2"] + 0.65)
cue("g1", T["th2_in"] + 0.15)
T["cheer"] = cue("k2", END[0] + 0.1)
# ---- LESSON
T["lesson"] = cue("l1", END[0] + 0.3)
cue("l2", END[0] + 0.1)
cue("k3", END[0] + 0.1)
# ---- HAT BACK + BYE + LOOP
m2 = cue("m2", END[0] + 0.25)
T["bow"] = r(m2 + 0.25); T["crown_in"] = r(T["bow"] + 0.7)
T["ret"] = r(m2 + 0.1); T["ret_in"] = r(T["ret"] + 0.6)       # Bunny tosses the ball back to Golu's trunk
T["bye"] = cue("e1", END[0] + 0.2)
cue("e2", END[0] + 0.1)
T["loop"] = r(END[0] + 0.1)
T["DUR"] = round(math.ceil((END[0] + 0.85) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
