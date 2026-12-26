"""Ep56 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
usage: python3 audio.py <proj/assets> <lines dir>"""
import json, sys, subprocess, os, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/golu_pipeline")
from music_gm import make_song
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json"))
SR = 44100; FPS = 30; DUR = T["DUR"]
OUT, LD = sys.argv[1], sys.argv[2]
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 467; PROG = int(sys.argv[4]) if len(sys.argv) > 4 else 1
info = json.load(open(f"{LD}/info.json"))
CUES = [tuple(c) for c in T["CUES"]]
OCC = {}
for k, v in CUES: OCC.setdefault(k, []).append(v)
end = -1
for lid, t0 in CUES:
    assert t0 >= end - 0.02, (lid, t0, end); end = t0 + info[lid]["dur"]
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
C = {k: v[0] for k, v in OCC.items()}; D = T["D"]
CH = [T["on"], C["g9"] + D["g9"] - .3, C["x2"]]
make_song("/tmp/ep56_music.wav", DUR + 1.5, 120, seed=SEED, prog_id=PROG, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep56_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep56_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep56_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep56_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, C["g1"] + D["g1"], .6, .1)                     # hook: voices first
seg(C["g2"] - .1, END_b0 := C["b0"] + D["b0"] + .3, .35, .3)   # disappointed beat: music softens
seg(T["tap"] - .1, T["zip"] - .1, 0.45, .15)          # Bunny asks + waits
seg(T["bubble"], T["bubout"], .55, .3)                # thought bubble: gentle
seg(T["pause"] - .1, C["x2"] - .05, .3, .15)          # viewer pause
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
tg, bu = T["tug"], T["burst"]
hit("whoosh-short", tg, .14); hit("pop", bu, .24); hit("sparkle", bu + .8, .16, False); hit("pop", bu + .8, .12)
hit("whoosh-short", T["lift"], .12); hit("sparkle", T["lift"] + .3, .1, False)
for j, fq in enumerate((0, .25, .5)): hit("ping", C["g2"] + .3 + fq, .1 - j * .015, False)
for j in range(2): hit("click-soft", T["tap"] + j * .22, .3, False)
hit("whoosh", T["zip"] - .02, .15); hit("pop", T["flip"] + .15, .2); hit("sparkle", T["flip"] + .3, .2, False)
for j in range(int((T["bubout"] - T["bubble"]) / .72)): hit("click-soft", T["bubble"] + .1 + j * .72, .06, False)
hit("chime", C["k1"] + .1, .18, False)
hit("sparkle", T["heart"] + .2, .14, False); hit("sparkle", T["heart"] + 1.1, .16, False)
hit("whoosh", T["breeze"], .1)
hit("whoosh-short", T["socks"], .12); hit("sparkle", T["on"], .24, False); hit("pop", T["on"], .16)
hit("pop", C["b3"] + .1, .14); hit("pop", C["b3"] + .55, .1)
hit("sparkle", C["g9"] + D["g9"] - .2, .16, False)
hit("pop", T["pause"] - .4, .14); hit("click-soft", T["pause"] + .1, .25, False); hit("click-soft", T["pause"] + .55, .25, False)
lp = T["wipe"]
hit("whoosh", lp, .16); hit("sparkle", lp + .05, .18, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep56_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep56_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
