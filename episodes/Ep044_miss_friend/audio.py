"""Ep44 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["hat"], T["star"], T["call"] + .2, C["g6b"] + .3, T["rec"][0]]
make_song("/tmp/ep44_music.wav", DUR + 1.5, 120, seed=251, prog_id=0, chimes=CH, finale=T["rec"][2], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep44_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep44_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep44_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep44_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["g2"] - .2, C["b2"], 0.55, .4)          # sad moment: music softer
seg(T["p3"], C["g9"] - .05, 0.3, 0.15)          # viewer pause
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
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
def ring(t, n=2, v=.22):      # soft synthesised phone trill (two short bursts of 2 alternating tones)
    for j in range(n):
        s0 = int((t + j * .42) * SR); L = int(.26 * SR); x = np.arange(L) / SR
        b = (np.sin(2*np.pi*1320*x) * (np.sin(2*np.pi*20*x) > 0) + np.sin(2*np.pi*1100*x) * (np.sin(2*np.pi*20*x) <= 0)) * np.minimum(1, np.minimum(x/.01, (x[-1]-x)/.03))
        n_ = max(0, min(L, N - s0)); sfx[s0:s0 + n_] += v * b[:n_]
def squeak(t, v=.16):
    L = int(.16 * SR); x = np.arange(L) / SR; f0 = 1500 + 900 * x / x[-1]
    b = np.sin(2*np.pi*np.cumsum(f0)/SR) * np.sin(np.pi * x / x[-1]); s0 = int(t * SR); n_ = max(0, min(L, N - s0)); sfx[s0:s0+n_] += v * b[:n_]
hit("whoosh-short", T["grab"], .16); hit("whoosh", T["flip"], .2); hit("pop", T["hat"], .36); hit("sparkle", T["hat"] + .05, .22, False)
hit("whoosh-short", T["cupdown"], .14); hit("pop", C["g2"] + .5, .2)
hit("whoosh", T["zoom"], .3); hit("click", T["skid"], .25); hit("pop", C["g3"] + .35, .22)
hit("pop", T["paper"], .26); hit("pop", C["g4"] + .3, .22); hit("pop", C["b5"] - .25, .2); hit("sparkle", T["star"], .3, False)
ring(T["ring"], 3); hit("whoosh", T["arm"], .22); hit("pop", C["g5"] + .5, .22)
for t in (T["call"] + .3, T["cdraw"] + .1, C["g6b"] + .9): squeak(t)
hit("pop", T["cdraw"], .24); hit("sparkle", T["cdraw"] + .2, .22, False); hit("pop", C["g6b"] + .05, .2)
hit("whoosh", T["armout"], .2); hit("pop", C["g7"] + .1, .2)
for t in T["rec"]: hit("pop", t, .28)
hit("pop", C["g8"], .22)
for t in (T["p3"] + .12, T["p3"] + .56): hit("click-soft", t, .3, False)
hit("chime", C["g9"], .2, False); hit("whoosh-short", T["coff"], .18); hit("pop", DUR - .14, .2)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep44_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep44_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
