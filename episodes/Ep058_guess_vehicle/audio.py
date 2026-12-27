"""Ep58 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + synth vehicle sounds
(bicycle bell, scooter horn + putt, helicopter whirr, little bell jingle) + lip-sync envelopes. usage: python3 audio.py <proj/assets> <lines dir>"""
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
CH = [C["g4"], C["b3"], C["g10"], C["g11"], C["x2"]]
make_song("/tmp/ep58_music.wav", DUR + 1.5, 120, seed=503, prog_id=1, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep58_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep58_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep58_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep58_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["pause1"], T["rev1"], .3, .15)              # thinking pauses
seg(T["pause3"], T["rev3"], .3, .15)
seg(C["b1"], C["g6"] + .2, .45)                   # the wait
seg(T["pause"], C["x2"], .3, .15)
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
rng = np.random.default_rng(58)
def tring(t, vol=.22, n=2):
    """bicycle bell: two quick strikes of a bright inharmonic bell"""
    for k in range(n):
        L = int(.32 * SR); tt = np.arange(L) / SR
        a = sum(w * np.sin(2 * np.pi * f * tt) for f, w in ((2350, 1), (3900, .5), (5600, .25))) * np.exp(-tt * 11) * (1 + .3 * np.sin(2 * np.pi * 28 * tt))
        put(a / np.abs(a).max(), t + k * .16, vol, "tring")
def horn(t, vol=.16, n=2):
    """friendly scooter 'peen-peen': two soft square-ish beeps"""
    for k in range(n):
        L = int(.2 * SR); tt = np.arange(L) / SR
        a = np.tanh(3 * (np.sin(2 * np.pi * 520 * tt) + .6 * np.sin(2 * np.pi * 660 * tt))) * np.minimum(1, tt / .01) * np.minimum(1, (.2 - tt) / .03)
        put(a / np.abs(a).max(), t + k * .26, vol, "horn")
def putt(t, d=1.0, vol=.06):
    L = int(d * SR); tt = np.arange(L) / SR
    a = np.convolve(rng.standard_normal(L), np.ones(60) / 60, "same") * (.5 + .5 * np.sign(np.sin(2 * np.pi * 14 * tt))) * np.minimum(1, (d - tt) / .3)
    put(a / np.abs(a).max(), t, vol, "putt")
def whirr(t0, t1, vol=.08):
    L = int((t1 - t0) * SR); tt = np.arange(L) / SR
    nz = np.convolve(rng.standard_normal(L), np.ones(30) / 30, "same") * (.45 + .55 * np.abs(np.sin(2 * np.pi * 7 * tt)))
    e = np.minimum(1, tt / .6) * np.minimum(1, (t1 - t0 - tt) / 1.0)
    a = nz * e; put(a / np.abs(a).max(), t0, vol, "whirr")
def jingle(t, vol=.16):
    for k in range(4):
        L = int(.25 * SR); tt = np.arange(L) / SR
        a = (np.sin(2 * np.pi * 3100 * tt) + .5 * np.sin(2 * np.pi * 4700 * tt)) * np.exp(-tt * 18)
        put(a / np.abs(a).max(), t + k * .1, vol * (1 - .15 * k), "jingle")
def roll(t, d=1.0, vol=.05):
    L = int(d * SR); tt = np.arange(L) / SR
    nz = np.convolve(rng.standard_normal(L), np.ones(80) / 80, "same") * (1 + .5 * np.sin(2 * np.pi * 9 * tt))
    a = nz * np.minimum(1, tt / .1) * np.minimum(1, (d - tt) / .3); put(a / np.abs(a).max(), t, vol, "roll")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
# round 1
tring(0.08, .24); tring(T["peek1"], .22); roll(T["peek1"], .5)
hit("pop", C["g2"], .12); hit("click-soft", T["pause1"] + .1, .18, False)
for k in range(3): hit("click-soft", T["pause1"] + .1 + k * (T["rev1"] - T["pause1"]) / 3.2, .14, False)
roll(T["rev1"], 1.0); tring(T["rev1"] + 1.0, .18, 1); hit("sparkle", C["g4"], .18, False)
roll(T["ex1"], 2.2, .035)
# round 2
horn(T["horn1"], .16); hit("pop", C["g5"], .12)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .2, False)
hit("pop", C["b1"], .14); hit("click-soft", C["g6"] - .5, .18, False); hit("click-soft", C["g6"] - .15, .18, False)
horn(T["horn2"] + .4, .14); putt(T["horn2"], .5)
putt(T["rev2"], 1.05, .07); hit("sparkle", C["b3"] + .05, .18, False)
hit("chime", C["g7"], .16, False); putt(T["ex2"], 2.4, .04)
# round 3
whirr(T["whirr"], T["out3"] + 1.6, .09); hit("pop", C["g13"], .12)
for k in range(3): hit("click-soft", T["pause3"] + .1 + k * (T["rev3"] - T["pause3"]) / 3.2, .14, False)
hit("sparkle", C["g10"], .18, False)
for j in range(3): hit("whoosh-short", T["fan"] - .5 + j * .3, .1)
hit("whoosh", T["fan"], .12); jingle(T["fan"] + 1.1, .18); jingle(C["m4"] + .3, .1)
for t in [C["g11"] + D["g11"] * (i + .2) / 3 for i in range(3)]: hit("pop", t, .16)
hit("chime", C["g12"], .18, False)
hit("click-soft", T["pause"] + .1, .2, False)
hit("chime", C["x2"], .26, False); hit("whoosh-short", DUR - .55, .12); tring(DUR - .12, .2, 1)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep58_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep58_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
