"""Ep41 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [C["k1"], C["v1"], C["k2"], T["dream"], C["g4"], C["r2"], C["x2"]]
make_song("/tmp/ep41_music.wav", DUR + 1.5, 120, seed=223, prog_id=2, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep41_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep41_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep41_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep41_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["clash"], C["g2"], .45, .1)                     # splash beat
seg(T["nod"] - .7, C["g3"], .5); seg(T["dream"], C["g4"] + .3, .45, .3); seg(T["pause"], C["x2"] - .05, .3, .15)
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
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))      # full music to the loop point
rs = np.random.RandomState(41)
def splash(t, vol, d=.5, lo=700):                       # our own synthesised water splash: shaped, filtered noise + blips
    n = int(d * SR); x = rs.randn(n); k = np.ones(int(SR / (lo * 6))) / int(SR / (lo * 6)); y = np.convolve(x, k, "same"); y = y - np.convolve(y, np.ones(220) / 220, "same")
    tt = np.arange(n) / SR; y *= np.minimum(tt / .012, 1) * np.exp(-tt * 9 * .5 / d)
    for q in range(4):
        t0 = .05 + q * d * .16; m = tt > t0; f0 = 500 + rs.rand() * 500
        y[m] += .25 * y.std() * 3 * np.sin(2 * np.pi * (f0 * (tt[m] - t0) + 900 * (tt[m] - t0) ** 2)) * np.exp(-(tt[m] - t0) * 40)
    y /= np.abs(y).max(); s = max(0, int(t * SR)); y = y[:N - s]; sfx[s:s + len(y)] += vol * y; SFX.append(("splash(synth)", round(t, 2), vol))
for t in (.12, .62, 1.1, 1.55): splash(t, .16, .3)
for k in range(4): splash(C["b1"] + .1 + .38 * k, .13, .24)
splash(C["g1"] + .7, .13, .5); splash(C["g1"] + 1.7, .13, .5)
splash(T["clash"], .42, .8); hit("impact-bass-1", T["clash"], .22); hit("whoosh", T["clash"] + .3, .2); hit("pop", T["hat"], .34)
hit("sparkle", C["k1"] + .1, .2, False)
t = C["v1"]
while t < C["v4"] + 2: splash(t, .09, .45); t += 1
hit("pop", T["nod"], .16); hit("riser", T["fast0"] - .1, .12, False, .7); hit("whoosh", T["fast0"] + .5, .26)
t = round(T["fast0"] * 2) / 2 + .5
while t < T["fast1"]: splash(t, .16, .3); t += .5
t = C["e1"]
while t < C["e4"] + 1: splash(t, .08, .45); t += 1
for k in range(4): hit("pop", C["e3"] + .49 * k + .05, .24)
hit("sparkle", T["dream"], .3, False); hit("whoosh-cinematic", T["dream"] + .3, .14)
hit("pop", C["g4"], .24); hit("pop", C["g5"], .2)
for j in range(3): hit("pop", C["r1"] + [0, .64, 1.19][j], .26)
hit("click-soft", T["pause"] + .2, .24, False); hit("click-soft", T["pause"] + .55, .24, False)
hit("whoosh", T["back"], .26); splash(T["back"] + .1, .2, .5); hit("chime", C["x2"], .22, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep41_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep41_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
