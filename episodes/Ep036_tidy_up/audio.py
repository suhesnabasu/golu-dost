"""Ep36 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["hat"], T["zoom"] + .55, T["ball"], T["sweep"]]
make_song("/tmp/ep36_music.wav", DUR, 120, seed=139, prog_id=0, chimes=CH, finale=C["r2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep36_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep36_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep36_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep36_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["pause"], T["bye"] - 0.05, 0.3)       # question to the child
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
hit("whoosh-short", 0.08, .2); hit("pop", 0.12, .26)                 # car zips away under Golu's foot
hit("whoosh", T["top"], .18); hit("pop", T["hat"], .3); hit("sparkle", T["hat"] + .05, .2, False)
hit("pop", C["g1"] + .7, .2)
for k in range(3):
    tb = T["blk"] + k * .45
    hit("whoosh-short", tb, .12); hit("pop", tb + .42, .3)
hit("click-soft", T["nod"], .3, False)
hit("whoosh", T["zoom"], .26); hit("whoosh-short", T["zoom"] + .2, .2); hit("pop", T["zoom"] + .55, .34); hit("sparkle", T["zoom"] + .6, .22, False)
hit("whoosh-short", T["zoom"] + .7, .2)
hit("chime", T["well"], .2, False)
hit("whoosh-short", T["lift"], .14); hit("pop", T["lift"] + 1.2, .22)
hit("sparkle", T["ball"] + .1, .3, False); hit("pop", C["b4"] + .7, .26)
hit("whoosh-short", T["drop"] + .15, .14); hit("pop", T["drop"] + .6, .3)
hit("sparkle", T["sweep"], .3, False); hit("chime", T["sweep"] + .4, .2, False)
hit("chime", C["g6"], .2, False)
rc = C["r1"]; dr = D["r1"]
for k in range(3): hit("pop", rc + .35 + k * (dr - .35) / 3, .24)
hit("sparkle", C["r2"], .26, False)
hit("whoosh", T["you"] - .15, .18)
hit("chime", T["bye"], .24, False)
hit("whoosh", T["bounce"], .18); hit("pop", T["bounce"] + .7, .32)
hit("sparkle", T["reset"] + .1, .3, False); hit("pop", T["reset"] + .3, .26)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep36_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep36_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
