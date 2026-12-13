"""Ep34 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["pop"], T["cow"], T["hat"], T["perk"], C["t1"] + 1.2, T["laugh"], T["bye"]]
make_song("/tmp/ep34_music.wav", DUR, 120, seed=131, prog_id=2, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep34_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep34_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep34_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep34_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, T["pop"], 0.75)                               # hook: who's in the hay?
seg(T["pause"], C["x2"], 0.3, 0.15)                  # viewer pause "तुम बोलो!"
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
hit("click-soft", 0.05, .2, False); hit("click-soft", 1.0, .18, False)          # hay rustle
hit("pop", T["pop"], .32); hit("whoosh-short", T["pop"] - .05, .2); hit("sparkle", T["pop"] + .1, .22, False)
hit("pop", C["c1"], .2)
hit("whoosh", C["v1"] - .15, .18); hit("pop", C["v1"] + .3, .2)
hit("pop", T["cow"] - .05, .28); hit("sparkle", T["cow"], .18, False)
hit("pop", C["v3"] + .1, .2)
hit("pop", T["duck"], .28); hit("pop", T["pup"], .28)
hit("whoosh", T["straw"], .22); hit("pop", T["hat"], .3); hit("sparkle", T["hat"] + .05, .24, False)
hit("pop", C["o1"], .26); hit("sparkle", T["perk"], .2, False)
hit("whoosh", C["e1"] - .15, .18); hit("pop", T["e_cow"] - .05, .24)
de = D["e4"] / 3
for j in range(3): hit("pop", C["e4"] + j * de, .24)
hit("whoosh", C["t1"] - .1, .18); hit("pop", C["t1"] + .1, .2)
hit("whoosh", T["recap"] - .1, .18)
for s_ in "abcd": hit("pop", C["r1" + s_], .22)
hit("pop", T["pause"] - .3, .2); hit("click-soft", T["pause"] + .3, .2, False); hit("click-soft", T["pause"] + .65, .2, False)
hit("riser", C["x2"] - .5, .12, False, .6); hit("sparkle", C["x2"] + .2, .26, False)
hit("chime", T["bye"], .26, False)
hit("whoosh-short", T["bowback"] + .25, .18); hit("click-soft", T["loop"], .18, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep34_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep34_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
