"""Ep43 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [C["v1"], C["e1"], C["b2"], C["k1"], T["cakes"], C["x2"]]
make_song("/tmp/ep43_music.wav", DUR + 1.5, 120, seed=239, prog_id=0, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep43_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep43_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep43_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep43_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["g2"], C["b2"], .45); seg(T["nod"] - .3, C["b2"], .35, .15); seg(T["pause"], C["x2"] - .05, .3, .15)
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
def thap(t, vol=.16): hit("click-soft", t, vol)
thap(.32, .3); hit("whoosh-short", .3, .2); hit("pop", .34, .14)
for k in range(4): thap(C["v1"] + .02 + k * .5)
for k in range(4): thap(C["e1"] + .02 + k * .48)
thap(C["g1"] + .15, .12)
for k in range(2): hit("whoosh-short", C["v3"] + .25 + k * .5, .1)
for k in range(2): hit("whoosh-short", C["e3"] + .25 + k * .5, .1)
hit("sparkle", C["v3"] + 1.62, .2, False); thap(C["v3"] + 1.6, .14); thap(C["e3"] + 1.3, .14)
hit("ping", C["v4"] + .3, .12, False)
for k in range(4): hit("pop", C["e2"] + k * .46, .12)
hit("pop", C["b1"], .16); hit("click-soft", T["nod"], .2, False); hit("sparkle", C["b2"], .24, False)
hit("whoosh-short", T["hat"] - .45, .2); hit("pop", T["hat"] + .1, .3)
hit("sparkle", C["m2"] + .1, .2, False); hit("sparkle", C["g4"] + .45, .2, False)
hit("sparkle", T["arm"], .22, False); hit("whoosh", T["arm"] + .3, .2); hit("click", C["g5"] + .45, .14, False)
hit("whoosh", T["inoven"] + .05, .16); hit("click", T["inoven"] + .3, .16, False); hit("chime", T["ting"], .3, False)
for j in range(3): hit("pop", T["cakes"] + .12 * j, .24)
hit("sparkle", T["cakes"], .2, False)
for j in range(3): hit("pop", C["r1"] + D["r1"] * [0, .38, .7][j], .2)
hit("click-soft", T["pause"] + .2, .24, False); hit("click-soft", T["pause"] + .55, .24, False)
hit("sparkle", T["back"] + .1, .22, False); hit("whoosh-short", T["back"] + .2, .2)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep43_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep43_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
