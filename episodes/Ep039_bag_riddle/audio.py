"""Ep39 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["r1"] + .7, T["r2"] + .7, T["r3"] + .7, T["pop"]]
make_song("/tmp/ep39_music.wav", DUR + 1.5, 120, seed=191, prog_id=2, chimes=CH, finale=C["k7"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep39_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep39_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep39_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep39_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["pause"], T["bye"] - 0.05, 0.3)
for p, l in (("p1", "o1"), ("p2", "m2"), ("p3", "b2")): seg(T[p], C[l] - .05, 0.3)   # thinking pauses
seg(C["g8"], T["pop"] - .1, .35)            # tiptoe dip before the twist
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
for t in (.02, .4, .8): hit("whoosh-short", t, .16)
hit("pop", .15, .26)
for n, r, p, l in (("t1", "r1", "p1", "o1"), ("t2", "r2", "p2", "m2"), ("t3", "r3", "p3", "b2")):
    hit("whoosh-short", T[n] + .2, .2); hit("pop", T[n] + .46, .2)
    hit("click-soft", T[p] + .3, .3, False); hit("click-soft", T[p] + .65, .3, False)
    hit("whoosh", T[r] + .1, .22); hit("pop", T[r] + .7, .32); hit("sparkle", T[r] + .72, .24, False)
hit("pop", C["k2"], .18); hit("pop", C["k4"], .22); hit("pop", C["g5"] + .84, .2)
hit("whoosh-short", T["tuft"], .18); hit("pop", T["hat"], .32)
for k in range(4): hit("whoosh-short", C["g8"] + .2 + k * .32, .13)
hit("impact-bass-1", T["pop"], .14); hit("pop", T["pop"] + .1, .34); hit("chime", T["pop"] + .15, .22, False)
for u in T["rw"]: hit("pop", u, .24)
hit("sparkle", C["k7"], .22, False); hit("whoosh", T["you"] - .1, .16); hit("chime", T["bye"], .22, False)
for k in range(3): hit("pop", T["back"] + .5 + k * .16, .22)
hit("whoosh-short", T["dive"] + .1, .2); hit("pop", T["dive"] + .5, .24); hit("whoosh-short", DUR - .35, .16)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep39_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep39_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
