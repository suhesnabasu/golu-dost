"""Ep50 soundtrack: Fish vocal sounds + original music_gm song + bundled SFX (Pixabay licence) + synthesised boings/whistle/squeaks + lip-sync envelopes.
usage: python3 audio.py <proj/assets> <lines dir>"""
import json, sys, subprocess, os, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/golu_pipeline")
from music_gm import make_song
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json"))
SR = 44100; FPS = 30; DUR = T["DUR"]
OUT, LD = sys.argv[1], sys.argv[2]
info = json.load(open(f"{LD}/info.json"))
CUES = [tuple(c) for c in T["CUES"]]; OVL = set(T["OVL"])
end = -1
for lid, t0 in CUES:
    if lid in OVL: continue
    assert t0 >= end - 0.06, (lid, t0, end); end = t0 + info[lid]["dur"]
N = int(SR * DUR); voice = np.zeros(N)
env = {r: np.zeros(int(DUR * FPS) + 2) for r in ("golu", "bunny", "kids", "mithu", "nar")}
GAIN = {"kids": 1.2, "m3": .9, "k1": .85}
for lid, t0 in CUES:
    a, _ = sf.read(f"{LD}/{lid}.wav")
    if a.ndim > 1: a = a.mean(1)
    a = a * GAIN.get(lid, GAIN.get(info[lid]["role"], 1.0))
    s = int(t0 * SR); voice[s:s + len(a)] += a[:N - s]
    role = info[lid]["role"]; hop = SR // FPS
    for k in range(len(a) // hop):
        fi = int(round(t0 * FPS)) + k
        if fi < len(env[role]): env[role][fi] = max(env[role][fi], np.sqrt(np.mean(a[k * hop:(k + 1) * hop] ** 2)))
lips = {"fps": FPS}
for r, e in env.items():
    m = np.percentile(e[e > 0], 85) if (e > 0).any() else 1.0; e = np.clip(e / m, 0, 1)
    lips[r] = np.where(e < 0.18, 0, np.where(e < 0.45, 1, np.where(e < 0.75, 2, 3))).astype(int).tolist()
json.dump(lips, open(f"{OUT}/lips.json", "w"))
C = dict((k, v) for k, v in T["CUES"])
make_song("/tmp/ep50_music.wav", DUR + 1.5, 120, seed=353, prog_id=1, chimes=[T["hatland"], T["tuft"]], finale=T["calm"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep50_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep50_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep50_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep50_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["g3"] + .1, T["blow"], 0.4, .3)          # big breath: music holds its breath too
seg(T["up"] + .1, T["fall"], 0.18, .2)          # slow burn: near silence
mus = mus * g
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
SFXD = "/home/claude/golu_pipeline/assets/sfx"; cache = {}
def load(name):
    if name not in cache:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SFXD}/{name}.mp3", "-ac", "1", "-ar", str(SR), f"/tmp/sfx_{name}.wav"], check=True)
        a, _ = sf.read(f"/tmp/sfx_{name}.wav"); a = a / (np.abs(a).max() + 1e-9)
        pk = int(np.argmax(np.abs(a)[:int(SR * 1.0)])) / SR
        cache[name] = (a, pk)
    return cache[name]
sfx = np.zeros(N); SFX = []
def put(a, t, v):
    s = max(0, int(t * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += v * a[:n]
def hit(name, t, vol, align_peak=True, maxlen=None):
    a, pk = load(name); t0 = t + 1 / FPS - (pk if align_peak else 0)
    if maxlen: a = a[:int(maxlen * SR)] * np.linspace(1, 0, int(maxlen * SR))[:len(a[:int(maxlen * SR)])]
    put(a, t0, vol); SFX.append((name, round(t, 2), vol))
def boing(t, v=.32, f0=330, f1=150, L=.42):      # synthesised rubbery "boing" (pitch glide + wobble), no sample in the library
    x = np.arange(int(L * SR)) / SR; fr = f1 + (f0 - f1) * np.exp(-x * 7) + 18 * np.sin(2 * np.pi * 11 * x) * np.exp(-x * 4)
    ph = 2 * np.pi * np.cumsum(fr) / SR; a = (np.sin(ph) + .3 * np.sin(2 * ph)) * np.exp(-x * 6) * np.minimum(1, x / .005)
    put(a / np.abs(a).max(), t, v); SFX.append(("boing*", round(t, 2), v))
def thud(t, v=.3):
    L = int(.18 * SR); x = np.arange(L) / SR; b = np.sin(2*np.pi*(150 - 300*x)*x) * np.exp(-x * 28); put(b, t, v); SFX.append(("thud*", round(t, 2), v))
def whistle(t0, t1, v=.12):                       # falling slide-whistle
    L = int((t1 - t0) * SR); x = np.arange(L) / SR; fr = 1500 - 1000 * (x / (t1 - t0)); a = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.minimum(1, x / .05)
    a[-int(.03*SR):] *= np.linspace(1, 0, int(.03*SR)); put(a, t0, v); SFX.append(("whistle*", round(t0, 2), v))
def squeak(t, v=.08):                              # tiny rubber squeak of the balloon on wool
    L = int(.13 * SR); x = np.arange(L) / SR; fr = 900 + 300 * np.sin(2 * np.pi * 6 * x); a = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * x / .13); put(a, t, v); SFX.append(("squeak*", round(t, 2), v))
for t in (0.0, T["land1"], T["land2"], T["land3"]): boing(t + (0.0 if t == 0 else 0.0), .34 if t else .3)
hit("pop", T["tap"], .22); hit("sparkle", T["look"] + .1, .12, False)
for dt in (0, .2): hit("click-soft", T["ft"] + dt, .3, False)
hit("pop", C["b1"] - .05, .2)
hit("whoosh", T["zoom"], .3); hit("pop", T["swat"], .24)
hit("whoosh-short", T["c1"] - .15, .14)
for t in (T["c1"], T["c2"], T["c3"]): thud(t, .26); boing(t, .14, 420, 260, .22)
hit("riser", C["g3"] + .2, .14, False, maxlen=1.4)
hit("whoosh-cinematic", T["blow"], .34)
hit("whoosh-short", T["hatoff"] + .1, .14); hit("pop", T["hatland"], .3); hit("sparkle", T["hatland"] + .05, .22, False)
for dt in (.4, .8): hit("click-soft", T["up"] + dt, .32, False)
whistle(T["fall"], T["land3"])
for j in range(3): squeak(T["rub"] + j * .35 + .12)
hit("sparkle", T["stick"], .2, False); hit("ping", T["tuft"], .1, False); hit("sparkle", T["tuft"] + .05, .18, False)
hit("whoosh-short", T["shake"], .12)
hit("whoosh-short", T["hatback"], .14); hit("pop", T["hatback"] + .7, .22)
hit("chime", T["calm"], .14, False); hit("pop", T["unstick"] + .05, .18); hit("whoosh-short", T["top"] + .45, .12)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.6 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep50_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep50_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
