"""Ep62 soundtrack: Fish voices on the cue sheet + original music_gm song (seed 563, prog 0) + bundled SFX (Pixabay licence)
+ synth toy-camera shutter, soft trumpet "पूँ!", boing, sniff + lip-sync envelopes. usage: python3 audio.py <proj/assets> <lines dir>"""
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
CH = [C["g4"], C["b3"], C["g11"], C["f3"]]
make_song("/tmp/ep62_music.wav", DUR + 1.5, 120, seed=563, prog_id=0, chimes=CH, finale=C["g14"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep62_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep62_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep62_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep62_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["pause1"], T["rev1"], .3, .15)
seg(T["pause3"], T["rev3"], .3, .15)
seg(C["b1"], C["g7"] + .2, .45)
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
rng = np.random.default_rng(62)
def shutter(t, vol=.22):
    """toy camera: two quick plastic clicks + a tiny whir"""
    for k, (f0, dl) in enumerate(((1800, 0), (1300, .07))):
        L = int(.05 * SR); tt = np.arange(L) / SR
        a = (rng.standard_normal(L) * .6 + np.sin(2 * np.pi * f0 * tt)) * np.exp(-tt * 90)
        put(a / np.abs(a).max(), t + dl, vol, "shutter")
    L = int(.18 * SR); tt = np.arange(L) / SR
    a = np.sin(2 * np.pi * (900 + 1400 * tt) * tt) * np.exp(-tt * 14) * .5
    put(a / np.abs(a).max(), t + .1, vol * .35, "whir")
def trumpet(t, vol=.2):
    """friendly elephant toot: a soft brassy glide up (no real animal sample)"""
    L = int(.55 * SR); tt = np.arange(L) / SR
    f = 330 + 160 * np.minimum(1, tt / .2)
    ph = 2 * np.pi * np.cumsum(f) / SR
    a = np.tanh(2.2 * (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph))) * np.minimum(1, tt / .03) * np.minimum(1, (.55 - tt) / .15) * (1 + .08 * np.sin(2 * np.pi * 6 * tt))
    put(a / np.abs(a).max(), t, vol, "trumpet")
def boing(t, vol=.16):
    L = int(.4 * SR); tt = np.arange(L) / SR
    f = 220 + 260 * np.exp(-tt * 9) + 30 * np.sin(2 * np.pi * 14 * tt)
    a = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 6)
    put(a / np.abs(a).max(), t, vol, "boing")
def sniff(t, vol=.06, n=3):
    for k in range(n):
        L = int(.12 * SR); tt = np.arange(L) / SR
        a = np.convolve(rng.standard_normal(L), np.ones(8) / 8, "same") * np.sin(np.pi * tt / .12)
        put(a / np.abs(a).max(), t + k * .2, vol, "sniff")
def tick(t, vol=.14): hit("click-soft", t, vol, False)
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
# hook
shutter(0.0, .2); boing(T["boing"], .16); sniff(T["sniff"], .07)
hit("pop", C["g2"], .12); tick(C["g3"] + .1)
for k in range(3): tick(T["pause1"] + .1 + k * (T["rev1"] - T["pause1"]) / 3.2)
for k in range(4): hit("whoosh-short", T["rev1"] + k * T["ZOOM"] / 4, .06)
hit("sparkle", C["g4"], .18, False)
hit("pop", C["g5"], .12); trumpet(T["toot"], .2); hit("whoosh", T["fly"], .1); hit("pop", T["fly"] + .7, .16)
# round 2
shutter(T["c1"], .2); hit("pop", C["g6"], .1)
for j in range(2): tick(T["taps"] + j * .22, .2)
hit("pop", C["b1"], .14); tick(C["g7"] - .5, .16); tick(C["g7"] - .15, .16)
for j in range(2): hit("click-soft", T["twitch"] + j * .32, .1, False)
for k in range(4): hit("whoosh-short", T["rev2"] + k * T["ZOOM"] / 4, .06)
hit("sparkle", C["b3"] + .05, .18, False); hit("chime", C["g8"], .14, False)
# round 3
shutter(T["c2"], .2); hit("pop", C["g9"], .1)
for k in range(3): tick(T["pause3"] + .1 + k * (T["rev3"] - T["pause3"]) / 3.2)
for k in range(4): hit("whoosh-short", T["rev3"] + k * T["ZOOM"] / 4, .06)
hit("sparkle", C["g11"], .18, False); hit("whoosh", T["phout"], .08)
# recap + lesson
for r in ("r1", "r2", "r3"): hit("pop", C[r], .15)
hit("pop", C["l1"], .12); hit("chime", C["g14"], .16, False)
shutter(T["c3"], .18)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mus = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1))
mix = mus + sfx * (1 - 0.3 * np.clip(venv / 0.02, 0, 1)) + voice
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep62_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep62_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", DUR, len(SFX), "sfx")
