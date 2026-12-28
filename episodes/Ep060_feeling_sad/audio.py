"""Ep60 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
usage: python3 audio.py <proj/assets> <lines dir>"""
import json, sys, subprocess, os, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/golu_pipeline")
from music_gm import make_song
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json"))
SR = 44100; FPS = 30; DUR = T["DUR"]
OUT, LD = sys.argv[1], sys.argv[2]
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 541; PROG = int(sys.argv[4]) if len(sys.argv) > 4 else 2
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
CH = [T["colour"] + 1.5, C["g7"] + D["g7"] - .3, C["x2"]]
make_song("/tmp/ep60_music.wav", DUR + 1.5, 120, seed=SEED, prog_id=PROG, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep60_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep60_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep60_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep60_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, C["g1"] + D["g1"], .6, .1)                     # hook: voices first
seg(T["sad"] - .2, T["hug"], .22, .5)                 # SAD beat: music almost away (soft bed)
seg(T["hug"], T["better"], .4, .4)                    # hug + breathing: gentle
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
sn = T["snap"]
for j in range(3): hit("click-soft", .3 + j * .45, .08, False)    # crayon scribbles
hit("impact-bass-1", sn, .1); hit("pop", sn, .28); hit("whoosh-short", sn + .05, .14); hit("pop", T["land"], .16); hit("sparkle", T["land"], .14, False)
for j, fq in enumerate((0, .3, .6)): hit("ping", T["sad"] + .4 + fq, .07 - j * .015, False)
hit("ping", T["tilt"] + .1, .06, False)
for j in range(2): hit("click-soft", T["tap"] + j * .22, .3, False)
hit("pop", T["nod"], .08); hit("pop", T["nod"] + .4, .08)
hit("whoosh", T["zip"] - .02, .15); hit("chime", T["hug"] + .1, .14, False); hit("sparkle", T["hug"] + .3, .12, False)
hit("sparkle", T["better"], .12, False)
hit("whoosh-short", T["bow"] + .1, .12); hit("pop", T["catch"], .18)
hit("pop", C["b3"] + .5, .12); hit("pop", C["b3"] + .8, .12)
for j in range(5): hit("click-soft", T["colour"] + .2 + j * .25, .1, False)
hit("sparkle", T["colour"] + 1.5, .22, False)
hit("sparkle", C["g7"] + D["g7"] - .2, .16, False)
for j in range(4): hit("pop", T["pause"] - .6 + j * .22, .1)
lp = T["wipe"]
hit("whoosh", lp, .16); hit("sparkle", lp + .05, .18, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep60_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep60_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
