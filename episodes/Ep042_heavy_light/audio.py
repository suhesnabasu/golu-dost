"""Ep42 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["hat"], C["k1"], T["out1"] + .4, C["k5"], T["rec"][0]]
make_song("/tmp/ep42_music.wav", DUR + 1.5, 120, seed=229, prog_id=0, chimes=CH, finale=T["rec"][2], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep42_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep42_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep42_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep42_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["p1"], T["out1"], 0.25, 0.15); seg(T["p2"], C["b4"] - .05, 0.25, 0.15); seg(T["p3"], C["g13"] - .05, 0.3, 0.15)
seg(T["tip"] - .4, T["tip"] + .1, 0.35, 0.1)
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
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))      # full music to the loop point
def thud(t, v=.5):      # soft low thump: bundled impact + synthesised 150->70 Hz body so a phone speaker plays it
    hit("impact-bass-1", t, v * .8, True, .5); n = int(.22 * SR); x = np.arange(n) / SR; b = np.sin(2 * np.pi * (70 * x + 80 * (1 - np.exp(-x * 18)) / 18)) * np.exp(-x * 16)
    s0 = int((t + 1 / FPS) * SR); sfx[s0:s0 + n] += v * b[:max(0, N - s0)]
s = T["slam"]
thud(s + .08, .62); hit("whoosh-short", s + .3, .24); hit("pop", T["hat"], .36); hit("sparkle", T["hat"] + .05, .22, False)
hit("pop", C["g2"] + .35, .26); hit("pop", C["g3"] + .9, .26); hit("pop", C["g4"] + .1, .22); hit("whoosh", T["poff"] + .15, .24); hit("click-soft", T["pin1"], .4)
thud(T["c1"], .42); hit("whoosh-short", C["g5"] + .7, .12); hit("ping", T["bal"], .16, False); hit("pop", C["b1"], .2)
for p in ("p1", "p2", "p3"):
    hit("click-soft", T[p] + .12, .3, False); hit("click-soft", T[p] + .56, .3, False)
hit("click", T["out1"], .36); thud(T["out1"] + .34, .5); hit("sparkle", T["out1"] + .5, .26, False); hit("pop", C["b2"] + .35, .24); hit("pop", C["g8"] + .05, .24)
hit("whoosh-short", T["boff"] + .2, .2); hit("click-soft", T["pin2"], .4); thud(T["c2"], .42); hit("pop", C["g9"] + .9, .22); hit("pop", C["b3"], .18)
hit("click", T["out2"], .36); hit("whoosh-short", T["out2"] + .3, .12); hit("sparkle", C["k5"], .28, False)
hit("whoosh-short", T["drop"] + .25, .18); hit("pop", T["tip"], .4)
for t in T["rec"]: hit("pop", t, .28)
hit("pop", C["g12"], .22); hit("chime", C["g13"], .2, False); hit("whoosh", T["coff"] + .1, .24); hit("whoosh-short", DUR - .3, .18)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep42_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep42_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
