"""Ep52 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
    assert lid == "b5" or t0 >= end - 0.06, (lid, t0, end); end = max(end, t0 + info[lid]["dur"])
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
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]
CH = [T["hat"], T["draw0"] + 2.4, T["take"] + .4, T["lights"], C["k3"]]
make_song("/tmp/ep52_music.wav", DUR + 1.5, 120, seed=389, prog_id=1, chimes=CH, finale=C["k3"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep52_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep52_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep52_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep52_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, C["g2"] - .1, 0.5, .3)                    # whisper hook: soft night music
seg(C["g4"] - .2, C["b1"], 0.5, .4)               # worry: softer
seg(T["p3"], C["g11"] - .05, 0.3, 0.15)          # viewer pause
seg(T["loop"] + .3, DUR, 0.55, .4)               # back to sleep (matches the soft frame 1)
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
def rustle(t, d=.35, v=.08):   # paper rustle: band-passed noise burst (seeded)
    rng = np.random.default_rng(int(t * 100)); L = int(d * SR); x = rng.standard_normal(L)
    x = np.convolve(x, np.ones(6) / 6, "same") - np.convolve(x, np.ones(40) / 40, "same")
    x *= np.sin(np.pi * np.arange(L) / L) ** 2; s0 = int(t * SR); n_ = max(0, min(L, N - s0)); sfx[s0:s0 + n_] += v * x[:n_] / (np.abs(x).max() + 1e-9)
def tap(t, v=.18):
    L = int(.06 * SR); x = np.arange(L) / SR; b = np.sin(2 * np.pi * 180 * x) * np.exp(-x * 60); s0 = int(t * SR); sfx[s0:s0 + L] += v * b[:max(0, min(L, N - s0))]
def twinkle(t, n=8, v=.05):
    for j in range(n): hit("ping", t + j * .05, v * (1 - j / (n * 1.5)), False, .3)
hit("whoosh-short", T["flap"], .16); rustle(T["flip"], .4, .1); hit("pop", T["hat"], .34); hit("sparkle", T["hat"] + .05, .2, False)
hit("pop", C["g2"] + .05, .22); hit("pop", C["k1"], .26); rustle(T["draw0"], 1.6, .05); rustle(T["draw0"] + 2.0, 1.4, .05); hit("sparkle", T["draw0"] + 2.4, .2, False)
hit("pop", T["bub"], .2); hit("whoosh-short", T["shrink"], .18); hit("pop", T["shrink"] + .45, .14)
hit("pop", C["m3"] + .05, .22); hit("whoosh-short", T["wake"], .12)
rustle(T["give"], .7, .1); hit("pop", C["b2"] + .5, .22)
tap(T["taps"]); tap(T["taps"] + .22)
rustle(T["star"], .35, .09); hit("whoosh-short", T["offer"], .16); hit("pop", T["take"] + .35, .24); hit("sparkle", T["take"] + .4, .22, False)
twinkle(T["lights"], 10, .06); hit("chime", T["lights"] + .05, .22, False); hit("pop", C["g9"] + .05, .2)
hit("pop", C["g10"], .22)
for t in (T["p3"] + .12, T["p3"] + .56): hit("click-soft", t, .3, False)
hit("pop", C["g11"], .2); hit("chime", C["g11"] + D["g11"] * .5, .16, False); hit("whoosh-short", T["hang"], .14); hit("whoosh-short", T["coff"], .14)
hit("pop", DUR - .3, .16)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep52_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep52_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
