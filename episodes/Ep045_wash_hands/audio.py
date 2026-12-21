"""Ep45 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [C["v1"], C["e1"], C["g3"], C["r1"], C["x2"]]
make_song("/tmp/ep45_music.wav", DUR + 1.5, 120, seed=263, prog_id=1, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep45_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep45_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep45_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep45_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, C["g1"], .55, .1); seg(C["g2"], T["nod"] + .3, .45); seg(T["nod"] - .3, T["nod"] + .4, .35, .15); seg(T["pause"], C["x2"] - .05, .3, .15)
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
def splashS(t, vol=.22, n=.35):   # synthesised water splash (no splash sound in the bundled library)
    rng = np.random.default_rng(int(t * 100)); L = int(n * SR)
    x = rng.standard_normal(L) * np.exp(-np.linspace(0, 6, L)); x = np.convolve(x, np.ones(12) / 12, "same")
    s0 = int((t + 1 / FPS) * SR); m = min(L, N - s0)
    if m > 0: sfx[s0:s0 + m] += vol * x[:m] / (np.abs(x).max() + 1e-9); SFX.append(("splash(synth)", round(t, 2), vol))
def gush(t, d, vol=.12):
    rng = np.random.default_rng(int(t * 10)); L = int(d * SR)
    x = rng.standard_normal(L); x = np.convolve(x, np.ones(30) / 30, "same"); x *= np.minimum(1, np.minimum(np.linspace(0, 8, L), np.linspace(8, 0, L)))
    s0 = int(t * SR); m = min(L, N - s0)
    if m > 0: sfx[s0:s0 + m] += vol * x[:m] / (np.abs(x).max() + 1e-9); SFX.append(("water(synth)", round(t, 2), vol))
hit("click", .14, .3, False); gush(.2, .55); splashS(.32, .3); hit("whoosh-short", .5, .16)
hit("click", C["v2"] + .1, .14, False); gush(C["v2"] + .15, .7, .08)
for k, t in enumerate((C["v1"] + .2, C["e1"] + .2, T["wash"] + .5)):
    for j in range(3): hit("pop", t + j * .3, .08 + .02 * (j % 2))
hit("whoosh-short", C["v1"] - .35, .14)
for k in range(3): hit("whoosh-short", C["v3"] + .1 + k * .6, .06)
hit("sparkle", C["v4"] + .15, .2, False)
hit("whoosh", C["v5"] + .05, .18); hit("pop", C["v5"] + .6, .22); hit("sparkle", C["v5"] + .62, .2, False)
hit("whoosh-short", C["e3"] + .5, .14); hit("chime", C["e4"] + .6, .14, False)
hit("whoosh", T["zoom"], .24); splashS(T["zoom"] + .35, .22); hit("whoosh", T["zback"], .22); hit("pop", T["zback"] + .2, .14)
hit("pop", C["b2"], .14); hit("click-soft", T["nod"], .2, False); hit("click-soft", T["nod"] + .28, .18, False)
hit("whoosh-short", T["wash"], .2); hit("whoosh-short", T["wash"] + .25, .12)
hit("click", T["rinse"] - .02, .16, False); gush(T["rinse"] + .05, .8, .1)
hit("whoosh-short", T["hat"] - .9, .12); hit("pop", T["hat"], .26); hit("sparkle", C["g3"], .22, False)
hit("whoosh", T["zret"], .2)
for j in range(3): hit("pop", C["r1"] + D["r1"] * [0, .36, .68][j], .2)
hit("click-soft", T["pause"] + .2, .24, False); hit("click-soft", T["pause"] + .55, .24, False)
hit("pop", T["back"], .26); hit("sparkle", T["back"] + .25, .22, False); hit("whoosh-short", T["back"] + .3, .2)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep45_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep45_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
