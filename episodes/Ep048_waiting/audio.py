"""Ep48 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["hat"], T["pop"], C["g8b"]]
make_song("/tmp/ep48_music.wav", DUR + 1.5, 120, seed=283, prog_id=1, chimes=CH, finale=C["g10"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep48_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep48_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep48_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep48_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["slump"], C["g3"], 0.45, .4)                         # sad slump: music hushes
seg(C["g9"] + D["g9"], C["g10"] - .05, 0.25, .15)          # viewer pause
seg(T["sq"] - .1, T["sq"] + .6, 0.4, .1)                   # the squeak is heard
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
def squeak(t, v=.22, f0=1700):   # synthesised mouse squeak (Chunmun is silent; no squeak in the library)
    L = int(.16 * SR); x = np.arange(L) / SR; fr = f0 + 900 * np.sin(np.pi * x / .16); ph = 2 * np.pi * np.cumsum(fr) / SR
    s0 = int(t * SR); sfx[s0:s0+L] += v * (np.sin(ph) * np.sin(np.pi * x / .16) ** 2)[:max(0, min(L, N - s0))]; SFX.append(("squeak", round(t, 2), v))
def thud(t, v=.3):
    L = int(.18 * SR); x = np.arange(L) / SR; b = np.sin(2*np.pi*(150 - 300*x)*x) * np.exp(-x * 28); s0 = int(t * SR); sfx[s0:s0+L] += v * b[:max(0, min(L, N - s0))]
def rustle(t, d=.5, v=.05):      # soft leaf rustle: filtered noise burst
    L = int(d * SR); rng = np.random.default_rng(int(t * 100)); n = rng.standard_normal(L); n = np.convolve(n, np.ones(6) / 6, "same") - np.convolve(n, np.ones(60) / 60, "same")
    env = np.sin(np.pi * np.arange(L) / L) ** 2; s0 = int(t * SR); sfx[s0:s0+L] += v * (n * env)[:max(0, min(L, N - s0))] / (np.abs(n).max() + 1e-9)
rustle(0.05, 1.6); rustle(T["leaf2"], 1.0, .06); hit("whoosh", T["leaf2"], .12)
for k in ("zc1", "zg2", "zc2", "help", "helpback", "zg_end"): hit("whoosh-short", T[k], .22)
for o in ON["g4"]: hit("pop", C["g4"] + o, .22)
for o in ON["k2"]: hit("click-soft", C["k2"] + o, .25, False)
hit("pop", T["cardup"] + .15, .24); hit("sparkle", T["cardup"] + .3, .2, False)
hit("whoosh-short", T["cardgate"], .14); hit("sparkle", T["cardgate"] + .6, .22, False)
squeak(T["sq"]); squeak(T["sq"] + .22, .18, 1900)
hit("whoosh", T["arm"], .16); thud(T["down"], .3)
hit("pop", T["pop"], .3); squeak(T["pop"] + .1, .2, 2000)
hit("whoosh-short", T["armout"], .12)
hit("pop", T["pull"], .24); hit("whoosh-short", T["pull"] + .2, .14); hit("pop", T["hat"], .3); hit("sparkle", T["hat"] + .05, .24, False)
hit("whoosh-short", T["hug"], .12); hit("sparkle", T["hug"] + .55, .2, False); squeak(T["hug"] + .5, .16, 2100)
hit("chime", C["g8b"], .18, False); hit("sparkle", C["k3"] + .1, .18, False)
squeak(T["dip"] - .35, .14, 1500); hit("whoosh-short", T["hatin"], .12); hit("pop", T["hatin"] + .6, .18)
hit("whoosh", T["lift"], .12); hit("pop", DUR - .45, .2)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep48_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep48_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
