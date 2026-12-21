"""Ep46 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["hat1"], C["b2"] - .1, C["g9"]]
make_song("/tmp/ep46_music.wav", DUR + 1.5, 120, seed=271, prog_id=2, chimes=CH, finale=C["g10"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep46_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep46_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep46_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep46_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["g3"] + .3, C["g4"], 0.45, .3); seg(C["g6"] + ON["g6a"][0] + .3, C["g7"], 0.45, .3)   # eyes closed: music hushes
seg(T["p1"], C["k3"] - .05, 0.25, 0.15); seg(T["p2"], C["k4"] - .05, 0.25, 0.15)               # viewer pauses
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
def thud(t, v=.35):     # soft synthesised quilt "ठक" (low sine knock, no sample in the library)
    L = int(.18 * SR); x = np.arange(L) / SR; b = np.sin(2*np.pi*(150 - 300*x)*x) * np.exp(-x * 28); s0 = int(t * SR); sfx[s0:s0+L] += v * b[:max(0, min(L, N - s0))]
thud(T["tap"] + .12)
for k in range(4): hit("pop", T["tap"] + .16 + k * .07 + .14, .16)
for o in ON["g2i"]: hit("pop", C["g2"] + o, .2)
for t in (C["g3"] + .25, C["g6"] + ON["g6a"][0] + .25): hit("whoosh", t, .2)
for o in ON["g3n"]: hit("click-soft", C["g3"] + o, .3, False)
for o in ON["g6n"]: hit("click-soft", C["g6"] + o, .3, False)
for t in (C["g4"], C["g7"]): hit("whoosh-short", t, .16)
for t in (C["g4"] + .6, C["g7"] + .5): hit("pop", t, .2)
for p in (T["p1"], T["p2"]):
    for dt in (.2, .62): hit("click-soft", p + dt, .32, False)
hit("pop", T["hat1"], .34); hit("sparkle", T["hat1"] + .05, .24, False)
hit("whoosh-short", T["capback"], .16); hit("pop", T["capback"] + .6, .22)
hit("whoosh", T["zoom"], .28)
hit("pop", C["b2"] - .02, .32); hit("sparkle", C["b2"] + .05, .24, False)
hit("whoosh-short", T["mitback"], .16); hit("pop", T["mitback"] + .55, .22)
for o in ON["r1i"]: hit("pop", C["r1"] + o, .2)
hit("chime", C["g9"], .18, False); hit("pop", C["g10"], .2); hit("pop", DUR - .45, .2)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep46_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep46_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
