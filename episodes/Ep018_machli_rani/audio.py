"""Ep18 soundtrack: Fish voices + original music_gm song (seed 67, prog 0 — our OWN melody) + bundled SFX + lip-sync envelopes.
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
    assert t0 >= end + 0.06 - 1e-6, (lid, t0, end); end = t0 + info[lid]["dur"]
assert end <= DUR, end
N = int(SR * DUR); voice = np.zeros(N)
env = {r: np.zeros(int(DUR * FPS) + 2) for r in ("golu", "kids", "mithu", "nar")}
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
    if not (e > 0).any(): lips[r] = [0] * len(e); continue
    m = np.percentile(e[e > 0], 85); e = np.clip(e / m, 0, 1)
    lips[r] = np.where(e < 0.18, 0, np.where(e < 0.45, 1, np.where(e < 0.75, 2, 3))).astype(int).tolist()
json.dump(lips, open(f"{OUT}/lips.json", "w"))
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]
CH = [T["splash"] + .02, T["bow"], T["hat"], C["d1"]]
make_song("/tmp/ep18_music.wav", DUR, 120, seed=67, prog_id=0, chimes=CH, finale=C["r1"], intro_soft=0.0)
if os.path.exists("/tmp/ep18_music.mid"): subprocess.run(["cp", "/tmp/ep18_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep18_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep18_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep18_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.3):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["reach"], T["duck"] + .6, 0.5, 0.2)       # music holds its breath while Golu reaches / the fish hides
seg(T["leap1"] - .4, T["leap1"], 0.55, 0.15)     # tiny breath before the double leap
seg(DUR - 1.0, DUR, 0.6, 0.3)                    # soft tail into the loop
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
def hit(name, t, vol, align_peak=True, maxlen=None, rate=1.0):
    a, pk = load(name)
    if rate != 1.0:
        idx = np.arange(0, len(a) - 1, rate); a = np.interp(idx, np.arange(len(a)), a); pk = pk / rate
    t0 = t + 1 / FPS - (pk if align_peak else 0)
    if maxlen: a = a[:int(maxlen * SR)] * np.linspace(1, 0, int(maxlen * SR))[:len(a[:int(maxlen * SR)])]
    s = max(0, int(t0 * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += vol * a[:n]; SFX.append((name, round(t, 2), vol))
def splash(t, vol=.28):   # take-off + re-entry
    hit("whoosh-short", t, vol * .6); hit("pop", t + .05, vol, rate=.7); hit("sparkle", t + .1, vol * .7, False)
    hit("pop", t + .9, vol * .9, rate=.6); hit("impact-bass-1", t + .9, vol * .3)
splash(T["splash"], .3)
hit("pop", C["h2"] + D["h2"] * .55, .2); hit("ping", T["bow"] + .35, .18)         # मछली card + crown bow
hit("whoosh-short", T["sweep"] - .25, .14)
for j in range(3): hit("ping", T["sweep"] + .25 * j, .12)                          # ripple rings
hit("pop", C["v1"], .18); hit("ping", C["v1"] + .4, .14)
hit("pop", T["duck"], .26, rate=.5)                                                # shy "bloop"
for j in range(3): hit("pop", T["duck"] + .2 + .15 * j, .1, rate=1.6)               # bubbles
hit("sparkle", T["smile"], .22, False)
hit("pop", C["e1"], .18); splash(C["e1"] + .4, .14)
hit("pop", C["e4"] + .1, .16)
splash(T["leap1"], .26); splash(T["leap2"], .26)
hit("whoosh-short", T["fall"] + .2, .14); hit("pop", T["hat"], .28); hit("sparkle", T["hat"] + .05, .2, False)
hit("chime", C["r1"], .24, False)
c = [C["d1"] + D["d1"] * k for k in (.03, .3, .58)]
for k in c: hit("sparkle", k - .05, .18, False); hit("pop", k, .22)
for j in range(3): hit("pop", C["d2"] + D["d2"] * (.05 + .25 * j), .18)
hit("whoosh-short", T["exit"], .16)
for j in range(3): hit("pop", T["exit"] + .3 + .35 * j, .1, rate=.6)
hit("sparkle", DUR - .5, .12, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.6 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep18_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep18_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
