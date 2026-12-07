"""Ep24 timing: places every voice line (real Fish durations), finds WORD onsets inside the multi-word sung lines
(energy valleys between words), and derives the action times.
usage: python3 timing.py <lines dir> <out timing.json>"""
import json, math, sys
import numpy as np, soundfile as sf
LD, OUT = sys.argv[1], sys.argv[2]
info = json.load(open(f"{LD}/info.json"))
D = {k: v["dur"] for k, v in info.items()}
CUES = []; END = [0.0]
def cue(lid, want, gap=0.1):
    t = round(max(want, END[0] + gap), 2); CUES.append((lid, t)); END[0] = round(t + D[lid], 2); return t

TXT = {l[0]: l[3] for l in json.load(open(f"{LD}/../lines.json"))}
KEYS = {"v1": "सिर कंधे घुटने पंजे", "v2": "घुटने पंजे", "v5": "आँखें कान मुँह नाक", "v6": "सिर कंधे घुटने पंजे",
        "e1": "Head shoulders knees toes", "e2": "Knees toes", "e5": "eyes ears mouth nose", "e6": "Head shoulders knees toes",
        "e7": "Knees toes", "x1": "सिर कंधे घुटने पंजे", "x3": "आँखें कान मुँह नाक"}
def onsets(lid, n):
    """word onsets: expected position from the text (char index of each key word), snapped to the nearest energy valley before it."""
    txt = TXT[lid]; keys = KEYS[lid].split(); pos = []; i = 0
    for k in keys:
        j = txt.find(k, i); pos.append(j); i = j + len(k)
    total = len(txt.rstrip(",!. "))
    a, sr = sf.read(f"{LD}/{lid}.wav")
    if a.ndim > 1: a = a.mean(1)
    hop = int(sr * .01); e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    e = np.convolve(e, np.ones(3) / 3, "same"); L = len(e)
    out = []
    for p in pos:
        if p == 0: out.append(0.0); continue
        c = int(L * p / total); lo, hi = max(1, c - int(L * .09)), min(L - 2, c + int(L * .03))
        v = lo + int(np.argmin(e[lo:hi])); j = v
        while j < L - 1 and e[j] < max(e[v] * 2.0, np.max(e) * .12) and j - v < 10: j += 1
        out.append(round(j * .01, 2))
    return out
def _old_onsets(lid, n):
    if n <= 1: return [0.0]
    a, sr = sf.read(f"{LD}/{lid}.wav")
    if a.ndim > 1: a = a.mean(1)
    hop = int(sr * .01); e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    e = np.convolve(e, np.ones(5) / 5, "same"); L = len(e)
    cand = sorted(range(int(L * .08), int(L * .95)), key=lambda i: e[i])
    picks = []
    for i in cand:
        if all(abs(i - p) > L * .12 for p in picks): picks.append(i)
        if len(picks) == n - 1: break
    picks.sort()
    # onset = first frame after the valley where energy rises again
    out = [0.0]
    for p in picks:
        j = p
        while j < L - 1 and e[j] < e[p] * 1.8 + 1e-4 and j - p < 12: j += 1
        out.append(round(j * .01, 2))
    return out

W = {}   # line id -> word onsets (absolute seconds)
T = {}
c = cue("h1", 0.2); T["flop"] = round(c + D["h1"] * .62, 2)      # "…ओह-हो!" -> flop (धम!)
cue("m0", END[0] + .15)
c = cue("c1", END[0] + .2); T["up"] = c
for lid, n in (("v1", 4), ("v2", 2), ("v5", 4), ("v6", 4)):
    c = cue(lid, END[0] + (.25 if lid == "v1" else .1)); W[lid] = [round(c + o, 2) for o in onsets(lid, n)]
for lid, n in (("e1", 4), ("e2", 2), ("e5", 4), ("e6", 4), ("e7", 2)):
    c = cue(lid, END[0] + (.3 if lid == "e1" else .1)); W[lid] = [round(c + o, 2) for o in onsets(lid, n)]
c = cue("n1", END[0] + .3); T["stretch"] = round(c + D["n1"] * .45, 2)
T["toot"] = round(END[0] + .05, 2); T["boatfly"] = round(T["toot"] + .15, 2); T["land"] = round(T["boatfly"] + .9, 2)
cue("n2", END[0] + .1)
cue("m2", T["land"] + .1)
cue("f1", END[0] + .3); cue("f2", END[0] + .1)
for lid, n in (("x1", 4), ("x3", 4)):
    c = cue(lid, END[0] + .1); W[lid] = [round(c + o, 2) for o in onsets(lid, n)]
T["conf"] = CUES[-1][1]
cue("g1", END[0] + .35); cue("g2", END[0] + .1)
cue("g3", END[0] + .25); c = cue("m3", END[0] + .1)
T["loop"] = round(END[0] + .1, 2)
T["DUR"] = round(math.ceil((END[0] + 1.0) * 4) / 4, 2)
T["CUES"] = CUES; T["D"] = D; T["W"] = W
json.dump(T, open(OUT, "w"), indent=1)
print("DUR", T["DUR"]); print(CUES); print(W)
