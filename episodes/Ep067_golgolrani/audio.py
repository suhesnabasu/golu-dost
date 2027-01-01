"""Ep67 soundtrack: Fish voices on the cue sheet + original music_gm song (seed 571 prog 2) + bundled SFX (Pixabay licence)
+ synth wooden KNOCK (ठक-ठक), hen CLUCK, buckle CLICK + lip-sync envelopes.  usage: python3 audio.py <proj/assets> <lines dir>"""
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
CH = [T["song"], T["eng"], C["g5"], C["x2"]]
make_song("/tmp/claude-0/ep67_music.wav", DUR + 1.5, 120, seed=631, prog_id=0, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/claude-0/ep67_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/claude-0/ep67_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/claude-0/ep67_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/claude-0/ep67_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, T["song"] - .2, .6)
seg(C["x1"] - .1, C["x2"], .5, .2)
mus = mus * g
SFXD = "/home/claude/golu_pipeline/assets/sfx"; cache = {}
def load(name):
    if name not in cache:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SFXD}/{name}.mp3", "-ac", "1", "-ar", str(SR), f"/tmp/claude-0/sfx_{name}.wav"], check=True)
        a, _ = sf.read(f"/tmp/claude-0/sfx_{name}.wav"); a = a / (np.abs(a).max() + 1e-9)
        pk = int(np.argmax(np.abs(a)[:int(SR * 1.0)])) / SR
        cache[name] = (a, pk)
    return cache[name]
sfx = np.zeros(N); SFX = []
def put(a, t, vol, name):
    s = max(0, int(t * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += vol * a[:n]; SFX.append((name, round(t, 2), vol))
def hit(name, t, vol, align_peak=True):
    a, pk = load(name); put(a, t + 1 / FPS - (pk if align_peak else 0), vol, name)
rng = np.random.default_rng(67)
def spray(t, d=1.8, vol=.09):
    m = int(d * SR); tt = np.arange(m) / SR
    nz = np.convolve(rng.standard_normal(m), np.ones(3) / 3, "same")
    a = nz * np.minimum(1, tt / .08) * np.minimum(1, (d - tt) / .5); put(a / np.abs(a).max(), t, vol, "spray")
def slurp(t, vol=.12):
    m = int(.35 * SR); tt = np.arange(m) / SR
    a = np.sin(2 * np.pi * (300 + 500 * tt / .35) * tt) * np.sin(np.pi * tt / .35) * (1 + .4 * np.sin(2*np.pi*30*tt)); put(a / np.abs(a).max(), t, vol, "slurp")
def plink(t, f0, vol=.12):
    m = int(.4 * SR); tt = np.arange(m) / SR
    a = (np.sin(2*np.pi*f0*tt) + .3*np.sin(4*np.pi*f0*tt)) * np.exp(-tt * 9); put(a / np.abs(a).max(), t, vol, "plink")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
hit("whoosh", 0.0, .18, False); hit("sparkle", .8, .1, False)
hit("pop", C["g1"] + D["g1"] * .7, .12); hit("sparkle", C["g1"] + D["g1"] * .7 + .2, .12, False)
hit("sparkle", T["song"], .1, False)
for k in range(1, 6):
    hit("pop", C[f"a{k}"], .13); plink(C[f"a{k}"] + .05, [523, 659, 784, 988, 1175][k - 1])
hit("whoosh-short", T["dip"], .08); slurp(T["dip"] + .35)
hit("whoosh", T["spray"] - .1, .14, False); spray(T["spray"]); hit("sparkle", T["spray"] + .3, .16, False)
hit("whoosh-short", T["hat"] - .55, .08); hit("pop", T["hat"], .14); hit("sparkle", T["hat"], .16, False)
for dt in (0, .25):
    for j in range(4): hit("ping", C["g4"] + dt + .2 * j, .04, False)
    hit("pop", C["g4"] + dt + .8, .12)
hit("sparkle", T["eng"], .1, False)
for lid in ("e2", "e3", "e4"):
    for o in T["ON"][lid]: hit("pop", C[lid] + o, .1)
hit("chime", C["g5"], .26, False)
for o in T["ON"]["x1"]: hit("pop", C["x1"] + o, .12)
hit("chime", C["x2"], .22, False)
hit("sparkle", DUR - .72, .12, False); hit("whoosh", DUR - .45, .14, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/claude-0/ep67_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/claude-0/ep67_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
