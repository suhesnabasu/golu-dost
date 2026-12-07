"""Ep25 timing: real Fish durations -> cue sheet + story event times. usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
LD, OUT = sys.argv[1], sys.argv[2]
D = {k: v["dur"] for k, v in json.load(open(f"{LD}/info.json")).items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.15):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = t + D[lid]; return t
T = {}
cue("h1", 0.15)
T["ch0"] = round(CUES[0][1] + min(0.75, D["h1"] * .4), 2)   # clock chimes right after the trumpet
T["pk1"] = round(T["ch0"] + 0.25, 2)                         # Chunmun pops up
T["shy1"] = round(T["pk1"] + 0.55, 2)                        # paws over eyes
T["duck1"] = round(max(T["shy1"] + 0.6, END[0] - 0.1), 2)    # ducks back down
cue("m1", T["duck1"] + 0.35)
cue("m2", END[0] + 0.12)
T["pk2"] = round(END[0] + 0.1, 2)                            # peek #2
T["dash"] = round(T["pk2"] + 0.55, 2)                        # Bunny zooms to the hole
cue("b1", T["dash"] + 0.05)
T["duck2"] = round(T["dash"] + 0.25, 2)
T["doily"] = round(T["dash"] + 0.12, 2)                      # gust lifts the doily
T["hat"] = round(T["doily"] + 0.7, 2)                        # lands on Mithu = hat #18
cue("m3", max(T["hat"] + 0.1, END[0] + 0.15))
cue("g1a", END[0] + 0.25)
cue("g1b", END[0] + 0.12)
cue("g2", END[0] + 0.2)
cue("m4", END[0] + 0.12)
T["back"] = cue("b2", END[0] + 0.2)                          # Bunny hops back to her spot
cue("o1", END[0] + 0.25)
cue("o2", END[0] + 0.2)
T["pk3"] = round(END[0] + 0.1, 2)                            # peek #3 (paws on cheeks)
cue("o3", T["pk3"] + 0.45)
T["think"] = round(END[0] + 0.1, 2)                          # 1-beat pause: Chunmun thinks…
T["waveback"] = round(T["think"] + 0.8, 2)                   # …and waves back (sparkle)
cue("k1", T["waveback"] + 0.85)
T["join"] = round(END[0] + 0.15, 2)                          # scurry out
T["hop"] = round(T["join"] + 0.4, 2)                         # arc onto Golu's head
T["slide"] = round(T["hop"] + 0.5, 2)                        # slide down the trunk (1.1 s)
cue("g3", T["slide"] + 0.3)
T["plate"] = round(T["slide"] + 1.15, 2)                     # hop from the trunk tip onto the plate (0.5 s)
T["bisc"] = round(T["plate"] + 0.65, 2)                      # picks a biscuit, nibbles
T["bow"] = round(max(END[0] + 0.2, T["bisc"] + 0.3), 2)      # Mithu bows, the doily drops back to the plate
cue("m5", T["bow"] + 0.05)
T["dback"] = round(T["bow"] + 0.7, 2)
T["moral"] = cue("g4", END[0] + 0.25)
cue("k2", END[0] + 0.15)
T["you"] = cue("e1", END[0] + 0.35)
T["pause"] = round(END[0], 2)                                # 1.0 s pause after the question
T["bye"] = cue("e2", END[0] + 1.0)
cue("e3", END[0] + 0.12)
T["home"] = round(CUES[-1][1] + 0.1, 2)                      # Chunmun waves, scurries home (1.0 s)
T["duckh"] = round(T["home"] + 1.05, 2)
T["loop"] = round(max(END[0] + 0.15, T["duckh"] + 0.35), 2)
T["DUR"] = round(math.ceil((T["loop"] + 0.75) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES)
