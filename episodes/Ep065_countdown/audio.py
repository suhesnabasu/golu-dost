"""Ep65 soundtrack: Fish voices on the cue sheet + original music_gm song (seed 607 prog 1) + bundled SFX (Pixabay licence)
+ synth bulb PLINKs (rising pitch as the count goes down), soft paper confetti RUSTLE + lip-sync envelopes.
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
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]
TMP = "/tmp/ep65"; os.makedirs(TMP, exist_ok=True)
CH = [C["g3"], C["h10"], C["g6"], C["x1"]]
make_song(f"{TMP}/music.wav", DUR + 1.5, 120, seed=607, prog_id=1, chimes=CH, finale=C["g6"], intro_soft=0.0)
subprocess.run(["cp", f"{TMP}/music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{TMP}/music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", f"{TMP}/music_n.wav"], check=True)
mus, _ = sf.read(f"{TMP}/music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["h10"] - .2, C["e4"] + D["e4"], .6)          # counting: music lighter so every number reads
seg(C["b1"] - .3, C["g5"] + D["g5"], .45)          # the wait
seg(C["bh3"] - .1, C["e1"] + D["e1"], .5, .15)     # last three: suspense
mus = mus * g
SFXD = "/home/claude/golu_pipeline/assets/sfx"; cache = {}
def load(name):
    if name not in cache:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SFXD}/{name}.mp3", "-ac", "1", "-ar", str(SR), f"{TMP}/sfx_{name}.wav"], check=True)
        a, _ = sf.read(f"{TMP}/sfx_{name}.wav"); a = a / (np.abs(a).max() + 1e-9)
        pk = int(np.argmax(np.abs(a)[:int(SR * 1.0)])) / SR
        cache[name] = (a, pk)
    return cache[name]
sfx = np.zeros(N); SFX = []
def put(a, t, vol, name):
    s = max(0, int(t * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += vol * a[:n]; SFX.append((name, round(t, 2), vol))
def hit(name, t, vol, align_peak=True):
    a, pk = load(name); put(a, t + 1 / FPS - (pk if align_peak else 0), vol, name)
rng = np.random.default_rng(65)
def plink(t, f0, vol=.07):
    """soft bulb 'plink' (sine + octave, fast decay) — the count climbs in pitch as the number goes down"""
    m = int(.35 * SR); tt = np.arange(m) / SR
    a = (np.sin(2 * np.pi * f0 * tt) + .35 * np.sin(4 * np.pi * f0 * tt)) * np.exp(-tt * 11)
    put(a / np.abs(a).max(), t + 1 / FPS, vol, "plink")
def rustle(t, d=1.6, vol=.05):
    m = int(d * SR); tt = np.arange(m) / SR
    nz = np.convolve(rng.standard_normal(m), np.ones(5) / 5, "same") * (rng.random(m) > .7)
    a = nz * np.minimum(1, tt / .1) * np.minimum(1, (d - tt) / .5); put(a / np.abs(a).max(), t, vol, "rustle")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
# hook: zoom whoosh at frame 1, pinwheel flight, hat
hit("whoosh-short", 0.0, .14, False); hit("pop", .34, .1)
hit("whoosh", T["pw"], .08, False); hit("sparkle", T["pw"] + .8, .16, False)
hit("pop", C["g1"], .08); hit("sparkle", C["g2"] + .1, .08, False)
hit("pop", C["g3"], .1); hit("riser", T["go"] - .6, .05, False)
notes = [523, 587, 659, 698, 784, 880, 988, 1047, 1175, 1319]   # C5 .. E6
for n in range(10, 3, -1):
    k = 10 - n; plink(C[f"h{n}"] + .05, notes[k]); hit("pop", C[f"h{n}"], .09); hit("click-soft", C[f"e{n}"], .1, False)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .2, False)
hit("pop", C["b1"], .1); hit("click-soft", C["g5"] - .5, .16, False); hit("click-soft", C["g5"] - .15, .16, False)
for n in (3, 2, 1):
    k = 10 - n; plink(C[f"bh{n}"] + .05, notes[k], .085); hit("pop", C[f"bh{n}"], .1)
hit("sparkle", C["e1"] + .1, .14, False)
hit("chime", C["g6"], .3, False); hit("impact-bass-1", C["g6"], .05); rustle(C["g6"] + .05, 2.4, .05)
for k in range(10): plink(C["g7"] + .2 + .12 * k, notes[9 - k] * .5, .035)
hit("chime", C["x1"], .2, False)
hit("whoosh-short", T["sink"] + .1, .07); hit("sparkle", DUR - 1.1, .12, False)
hit("whoosh-short", DUR - .34, .12, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write(f"{TMP}/mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{TMP}/mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
