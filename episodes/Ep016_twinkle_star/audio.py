"""Ep16 soundtrack: Fish voices (chanted rhyme) + original music_gm song (seed 59, prog 2 — our OWN melody, not the Twinkle/Ah vous dirai-je tune) + bundled SFX + lip-sync.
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
    m = np.percentile(e[e > 0], 85); e = np.clip(e / m, 0, 1)
    lips[r] = np.where(e < 0.18, 0, np.where(e < 0.45, 1, np.where(e < 0.75, 2, 3))).astype(int).tolist()
json.dump(lips, open(f"{OUT}/lips.json", "w"))
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]
CH = [T["ting"] + .02, T["moon"], T["hat"], C["d1"]]
make_song("/tmp/ep16_music.wav", DUR, 120, seed=59, prog_id=2, chimes=CH, finale=C["r1"], intro_soft=0.0)
if os.path.exists("/tmp/ep16_music.mid"): subprocess.run(["cp", "/tmp/ep16_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep16_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep16_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep16_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.3):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["t1"] + .3, T["wink"] + .05, 0.45, 0.2)   # music holds its breath while Golu reaches up
seg(DUR - 1.0, DUR, 0.6, 0.3)   # soft tail into the loop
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
hit("sparkle", T["ting"], .3, False); hit("pop", T["ting"], .22)          # TING! the star pops on
boing(T["pop"], .26); hit("pop", T["pop"] + .02, .26)                  # Oonie pops up
hit("pop", C["h2"] + D["h2"] * .45, .2)                                 # तारा card
hit("sparkle", T["moon"], .22, False); hit("pop", T["moon"], .2)       # the moon opens its eyes
hit("whoosh-short", T["sky"] - .3, .16); hit("sparkle", T["sky"], .2, False)   # tilt up to the sky
hit("pop", C["v1"], .18); hit("whoosh-short", C["v3"] - .15, .14)
for t in (C["v4"] + D["v4"] * .3, C["v4"] + D["v4"] * .75, C["e4"] + D["e4"] * .55): hit("ping", t, .14)
hit("pop", C["e1"], .2)
hit("sparkle", C["e4"], .16, False)
hit("riser", C["t1"] + .2, .14, False, maxlen=1.6)
hit("sparkle", T["wink"], .3, False); hit("ping", T["wink"] + .05, .2)
hit("whoosh-short", T["fall"] + .2, .14); hit("pop", T["hat"], .28); hit("sparkle", T["hat"] + .05, .2, False)
hit("chime", C["r1"], .24, False)
for lid in ("r1", "r2"):
    for j, fr in enumerate((.05, .38, .7)): hit("pop", C[lid] + D[lid] * fr, .18)
c = [C["d1"] + D["d1"] * k for k in (.03, .27, .5)]
hit("sparkle", c[0] - .05, .22, False); hit("pop", c[0], .22); hit("pop", c[1], .22); hit("sparkle", c[2] - .05, .22, False); hit("pop", c[2], .22)
for j in range(3): hit("pop", C["d2"] + D["d2"] * (.05 + .22 * j), .18)
hit("click-soft", C["g1"] + .4, .2)
hit("whoosh-short", T["exit"] + .2, .16)
hit("sparkle", DUR - .7, .14, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.6 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep16_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep16_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
