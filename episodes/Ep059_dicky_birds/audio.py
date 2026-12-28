"""Ep59 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + synth water/gulp + lip-sync envelopes.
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
CH = [T["song"], C["b2"], C["g6"], C["g7"], C["x2"]]
make_song("/tmp/ep59_music.wav", DUR + 1.5, 120, seed=521, prog_id=0, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep59_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep59_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep59_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep59_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, T["song"] - .2, .6)                        # light intro
seg(C["g3"], C["g5"] + D["g5"], .45)             # problem + the wait
seg(C["b2"], C["b2"] + D["b2"] + .3, .35)        # Bunny's soft call: music almost away
seg(T["pause"], C["x2"], .3, .15)                # viewer pause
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
def put(a, t, vol, name):
    s = max(0, int(t * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += vol * a[:n]; SFX.append((name, round(t, 2), vol))
def hit(name, t, vol, align_peak=True):
    a, pk = load(name); put(a, t + 1 / FPS - (pk if align_peak else 0), vol, name)
rng = np.random.default_rng(59)
def chirp(t, vol=.12, n=2, base=3400):
    """synth bird chirp 'चीं-चीं': n fast downward sine sweeps"""
    for k in range(n):
        d = .075; m = int(d * SR); tt = np.arange(m) / SR
        fr = base * (1.25 - .45 * tt / d) * (1 + .03 * rng.standard_normal())
        a = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * tt / d) ** 2
        put(a, t + k * .11, vol, "chirp")
def flutter(t, d=.5, vol=.06):
    m = int(d * SR); tt = np.arange(m) / SR
    nz = np.convolve(rng.standard_normal(m), np.ones(12) / 12, "same") * (.5 + .5 * np.sin(2 * np.pi * 14 * tt)) ** 2
    a = nz * np.minimum(1, (d - tt) / .1); put(a / np.abs(a).max(), t, vol, "flutter")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
chirp(.27, .13); chirp(.36, .11, 2, 3900); hit("pop", .28, .12)
chirp(C["k0"] + .1, .1); chirp(C["k0"] + .3, .09, 2, 3900)
hit("sparkle", T["song"], .1, False)
tv = C["v2"] + D["v2"] * .2; flutter(tv, .7); tr = C["v3"] + D["v3"] * .2; flutter(tr, .7); chirp(tr + .7, .08)
hit("sparkle", T["eng"], .1, False)
flutter(C["e3"] + D["e3"] * .2, .8); flutter(C["e3"] + D["e3"] * .65, .8)
flutter(C["e4"] + D["e4"] * .2, .8); flutter(C["e4"] + D["e4"] * .7, .7)
hit("pop", C["g3"], .12)
hit("whoosh-short", C["g4"], .1)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .2, False)
hit("pop", C["b1"], .14); hit("click-soft", C["g5"] - .5, .18, False); hit("click-soft", C["g5"] - .15, .18, False)
chirp(T["perk"] + .05, .1, 3, 3600); flutter(T["perk"] + .15, T["home"] - T["perk"] - .1, .05)
hit("sparkle", T["hat"], .2, False)
chirp(T["home"], .1)
hit("chime", C["g6"], .16, False)
for t in [C["g7"] + D["g7"] * (i + .2) / 3 for i in range(3)]: hit("pop", t, .16)
xa = C["x1"] + D["x1"] * .45; flutter(xa, .5); flutter(C["x1"] + D["x1"] * .78, .5)
hit("click-soft", T["pause"] + .1, .2, False)
hit("chime", C["x2"], .26, False); flutter(DUR - .5, .45, .05)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep59_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep59_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
