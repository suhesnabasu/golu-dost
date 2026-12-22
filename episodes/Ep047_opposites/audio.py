"""Ep47 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
usage: python3 audio.py <proj/assets> <lines dir>"""
import json, sys, subprocess, os, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/golu_pipeline")
from music_gm import make_song
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json"))
SR = 44100; FPS = 30; DUR = T["DUR"]
OUT, LD = sys.argv[1], sys.argv[2]
info = json.load(open(f"{LD}/info.json"))
CUES = [tuple(c) for c in T["CUES"]]
end = -1
for lid, t0 in CUES:
    assert t0 >= end - 0.06, (lid, t0, end); end = t0 + info[lid]["dur"]
assert end <= DUR, end
N = int(SR * DUR); voice = np.zeros(N)
env = {r: np.zeros(int(DUR * FPS) + 2) for r in ("golu", "bunny", "kids", "mithu", "nar")}
for lid, t0 in CUES:
    a, _ = sf.read(f"{LD}/{lid}.wav")
    if a.ndim > 1: a = a.mean(1)
    if info[lid]["role"] == "kids": a = a * 1.5
    s = int(t0 * SR); voice[s:s + len(a)] += a[:N - s]
    role = info[lid]["role"]; hop = SR // FPS
    for k in range(len(a) // hop):
        fi = int(round(t0 * FPS)) + k
        if fi < len(env[role]): env[role][fi] = np.sqrt(np.mean(a[k * hop:(k + 1) * hop] ** 2))
lips = {"fps": FPS}
for r, e in env.items():
    m = np.percentile(e[e > 0], 85) if (e > 0).any() else 1.0; e = np.clip(e / m, 0, 1)
    lips[r] = np.where(e < 0.18, 0, np.where(e < 0.45, 1, np.where(e < 0.75, 2, 3))).astype(int).tolist()
json.dump(lips, open(f"{OUT}/lips.json", "w"))
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]; ON = T["ON"]
def at(l, k): return C[l] + ON[l][k]
CH = [T["float"] + .85, C["g9"] + .6, C["g10"]]
make_song("/tmp/ep47_music.wav", DUR + 1.5, 120, seed=287, prog_id=1, chimes=CH, finale=C["g10"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep47_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep47_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep47_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep47_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["b2"] + D["b2"], C["g7"], 0.4, .15)          # Bunny waits for the nod: music holds its breath
mus = mus * g
SFXD = "/home/claude/golu_pipeline/assets/sfx"; cache = {}
def load(name):
    if name not in cache:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SFXD}/{name}.mp3", "-ac", "1", "-ar", str(SR), f"/tmp/sfx_{name}.wav"], check=True)
        a, _ = sf.read(f"/tmp/sfx_{name}.wav"); a = a / (np.abs(a).max() + 1e-9)
        pk = int(np.argmax(np.abs(a)[:int(SR * 1.0)])) / SR
        cache[name] = (a, pk)
    return cache[name]
sfx = np.zeros(N); SFX = []
def hit(name, t, vol, align_peak=True, maxlen=None):
    a, pk = load(name); t0 = t + 1 / FPS - (pk if align_peak else 0)
    if maxlen: a = a[:int(maxlen * SR)] * np.linspace(1, 0, int(maxlen * SR))[:len(a[:int(maxlen * SR)])]
    s = max(0, int(t0 * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += vol * a[:n]; SFX.append((name, round(t, 2), vol))
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
def thud(t, v=.35, f0=320):     # synthesised tin-lid "ठक" (short metallic knock)
    L = int(.16 * SR); x = np.arange(L) / SR
    b = (np.sin(2*np.pi*(f0 - 400*x)*x) + .35*np.sin(2*np.pi*f0*2.7*x)) * np.exp(-x * 34)
    s0 = int(t * SR); sfx[s0:s0+L] += v * b[:max(0, min(L, N - s0))]; SFX.append(("thud", round(t, 2), v))
def creak(t, v=.12):            # soft spring "boing" for the lid opening
    L = int(.22 * SR); x = np.arange(L) / SR; b = np.sin(2*np.pi*(380 + 260*np.sin(2*np.pi*9*x))*x) * np.exp(-x * 14)
    s0 = int(t * SR); sfx[s0:s0+L] += v * b[:max(0, min(L, N - s0))]; SFX.append(("boing", round(t, 2), v))
LID_SHUT = [T["snap"] + .14, T["close1"] + .17]; LID_OPEN = [T["open1"] + .05]
k2on = [C["k2"] + x for x in ON["k2"]]; LID_OPEN.append(k2on[0]); LID_SHUT.append(k2on[1] + .14)
LID_OPEN += [at("r1", 1) + .05, DUR - .75]; LID_SHUT.append(at("r1", 2) + .17)
for t in LID_SHUT: thud(t, .4 if t < 1 else .3)
for t in LID_OPEN: creak(t)
hit("pop", T["snap"] + .2, .18)
hit("pop", at("g5", 1), .26); hit("pop", at("b1", 1) + .1, .22)
k3on = [C["k3"] + x for x in ON["k3"]]; hit("pop", k3on[0], .2); hit("pop", k3on[-1] + .1, .2)
hit("pop", at("g6", 1), .22)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .3, False)
hit("whoosh", T["zoom"], .3)
for k in range(6): hit("whoosh-short", T["zoom"] + .14 + k * .11, .1)
hit("whoosh", C["k4"] + D["k4"] * .6, .2)
hit("sparkle", T["float"] + .1, .2, False); hit("pop", T["float"] + .85, .3); hit("sparkle", T["float"] + .9, .22, False)
hit("pop", at("g8", 1), .22)
hit("sparkle", C["g9"] + .6, .2, False)
for l, k in (("r1", 1), ("r3", 0), ("r5", 0)): hit("pop", at(l, k) - .05, .2)
hit("chime", C["g10"], .18, False); hit("sparkle", C["g10"] + .35, .16, False); hit("whoosh-short", C["k6"] - .1, .14)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep47_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep47_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
