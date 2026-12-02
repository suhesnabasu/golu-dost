"""Ep17 soundtrack: Fish voices + original music_gm song (seed 61, prog 3 — new melody) + bundled SFX + lip-sync.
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
    assert t0 >= end + 0.1 - 1e-6, (lid, t0, end); end = t0 + info[lid]["dur"]
assert end <= DUR, end
N = int(SR * DUR); voice = np.zeros(N)
env = {r: np.zeros(int(DUR * FPS) + 2) for r in ("golu", "kids", "mithu", "nar", "bunny")}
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
    m = np.percentile(e[e > 0], 85); e = np.clip(e / m, 0, 1)
    lips[r] = np.where(e < 0.18, 0, np.where(e < 0.45, 1, np.where(e < 0.75, 2, 3))).astype(int).tolist()
json.dump(lips, open(f"{OUT}/lips.json", "w"))
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]
CH = [T["drop"] + .6, C["n3"], T["puff"] + .7, C["k3"]]
make_song("/tmp/ep17_music.wav", DUR, 120, seed=61, prog_id=1, chimes=CH, finale=C["k3"], intro_soft=0.0)
if os.path.exists("/tmp/ep17_music.mid"): subprocess.run(["cp", "/tmp/ep17_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep17_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep17_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep17_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.3):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["sad"], C["g1"] + 0.2, 0.35, 0.3)        # music dips: Oonie is sad (silent beat)
seg(T["pause"], C["k3"], 0.4, 0.2)            # answer pause for the child
seg(T["jump2"] + .3, C["b2"] + .2, 0.75, 0.1)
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
def boing(t, vol=.3, rate=1.0):   # "boing" = a pitched-down pop + soft bass thump (bundled SFX only)
    hit("pop", t, vol, rate=0.55 * rate); hit("impact-bass-1", t, vol * .45)
boing(T["jump1"] + .02, .3); boing(T["jump2"] + .02, .3, 1.1)
hit("whoosh", T["gust"] - .1, .2, False)                 # gust 1
hit("whoosh-short", T["gust"] + .25, .14)
hit("pop", T["gust"] + .82, .26)                          # mitten lands on the branch
hit("pop", 0.1, .22)                                      # "अरे नहीं!" card
hit("pop", C["h1"] + D["h1"] * .5, .2)
hit("whoosh-short", T["bun_in"], .2)
hit("click-soft", C["b2"] + D["b2"] * .6, .16)
hit("whoosh-short", T["sad"], .1, False)
hit("pop", C["k1"], .22); hit("sparkle", C["k1"] + .1, .16, False)
hit("whoosh-short", T["tug"] + .3, .16); hit("pop", T["tug"] + .62, .3)
hit("whoosh-short", T["reach"], .12)
hit("whoosh-short", T["drop"], .14); hit("pop", T["drop"] + .62, .3); hit("sparkle", T["drop"] + .65, .22, False)
hit("whoosh", T["swing"], .16); hit("pop", T["swing"] + .62, .26); hit("sparkle", T["swing"] + .65, .18, False)
hit("chime", C["n3"], .26, False)
hit("whoosh", T["gust2"], .2, False)
for j in range(5): hit("click-soft", C["g4"] - .05 + j * .2, .11)   # teeth chatter
hit("pop", C["n4"], .2)
hit("whoosh-short", T["puff"], .16); hit("pop", T["puff"] + .7, .28); hit("sparkle", T["puff"] + .75, .2, False)
hit("pop", C["g6"] + .1, .2)
hit("pop", C["k3"], .22); hit("chime", C["k3"] + .05, .2, False)
hit("whoosh-short", C["k4"] + .3, .18)
hit("whoosh", DUR - 1.15, .16, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.6 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep17_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep17_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
