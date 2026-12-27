"""Ep57 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + synth water/gulp + lip-sync envelopes.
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
CH = [C["g2"], C["b2"], C["g6"], C["g7"], C["x2"]]
make_song("/tmp/ep57_music.wav", DUR + 1.5, 120, seed=487, prog_id=2, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep57_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep57_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep57_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep57_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, T["song"] - .2, .55)                       # soft rainy intro
seg(T["fog"], C["g4"] + D["g4"], .45)            # fog hush
seg(C["b1"], C["g5"] + .2, .45)                  # the wait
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
rng = np.random.default_rng(57)
def rainhiss(t0, t1, vol=.05, fade=1.2):
    n = int((t1 - t0) * SR); tt = np.arange(n) / SR
    nz = np.convolve(rng.standard_normal(n), np.ones(6) / 6, "same") - np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same")
    env = np.minimum(1, tt / .2) * np.minimum(1, (t1 - t0 - tt) / fade)
    a = nz * env; put(a / np.abs(a).max(), t0, vol, "rain")
def plop(t, vol=.22):
    n = int(.18 * SR); tt = np.arange(n) / SR; fr = 900 + 1400 * tt / .18
    a = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 30); put(a, t, vol, "plop")
def roll(t, d=.9, vol=.08):
    n = int(d * SR); tt = np.arange(n) / SR
    nz = np.convolve(rng.standard_normal(n), np.ones(80) / 80, "same") * (1 + .5 * np.sin(2 * np.pi * 9 * tt))
    a = nz * np.minimum(1, (d - tt) / .3); put(a / np.abs(a).max(), t, vol, "roll")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
rainhiss(0, T["stop"] + .4, .05); rainhiss(DUR - .55, DUR, .04, .01)
plop(0.29, .24); plop(C["m1"] + .4, .12)
hit("pop", C["g1"] + D["g1"] * .45, .16)
for lid in ("v1", "v2", "v3", "v4"): hit("pop", C[lid], .12)
hit("sparkle", T["eng"], .12, False)
hit("whoosh", C["e3"], .12)
hit("sparkle", C["g2"], .18, False)
hit("whoosh", T["fog"], .16); hit("pop", C["g3"], .14)
for j in range(3): hit("whoosh-short", T["flap"] + j * .4, .1)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .2, False)
hit("pop", C["b1"], .14); hit("click-soft", C["g5"] - .5, .18, False); hit("click-soft", C["g5"] - .15, .18, False)
hit("whoosh", T["fogout"], .14); hit("sparkle", T["hat"] + .1, .2, False)
hit("chime", C["g6"], .22, False)
for t in [C["g7"] + D["g7"] * (i + .2) / 3 for i in range(3)]: hit("pop", t, .18)
hit("pop", T["roll"], .14); roll(T["roll"] + .25)
hit("click-soft", T["pause"] + .1, .2, False)
hit("chime", C["x2"], .28, False); hit("whoosh-short", DUR - .55, .14)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep57_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep57_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
