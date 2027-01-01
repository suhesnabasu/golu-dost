"""Ep68 soundtrack: Fish voices on the cue sheet + original music_gm song (seed 643 prog 2) + bundled SFX (Pixabay licence)
+ soft paper confetti RUSTLE + lip-sync envelopes. p1b/p1c re-use the p1 take ("तुम बताओ!").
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
    assert t0 >= end - 0.06, (lid, t0, end); end = t0 + info[T["ALIAS"].get(lid, lid)]["dur"]
assert end <= DUR, end
N = int(SR * DUR); voice = np.zeros(N)
env = {r: np.zeros(int(DUR * FPS) + 2) for r in ("golu", "bunny", "kids", "mithu", "nar")}
for lid, t0 in CUES:
    a, _ = sf.read(f"{LD}/{T['ALIAS'].get(lid, lid)}.wav")
    if a.ndim > 1: a = a.mean(1)
    if info[T["ALIAS"].get(lid, lid)]["role"] == "kids": a = a * 1.5
    s = int(t0 * SR); voice[s:s + len(a)] += a[:N - s]
    role = info[T["ALIAS"].get(lid, lid)]["role"]; hop = SR // FPS
    for k in range(len(a) // hop):
        fi = int(round(t0 * FPS)) + k
        if fi < len(env[role]): env[role][fi] = np.sqrt(np.mean(a[k * hop:(k + 1) * hop] ** 2))
lips = {"fps": FPS}
for r, e in env.items():
    m = np.percentile(e[e > 0], 85) if (e > 0).any() else 1.0; e = np.clip(e / m, 0, 1)
    lips[r] = np.where(e < 0.18, 0, np.where(e < 0.45, 1, np.where(e < 0.75, 2, 3))).astype(int).tolist()
json.dump(lips, open(f"{OUT}/lips.json", "w"))
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]
TMP = "/tmp/claude-0/ep68"; os.makedirs(TMP, exist_ok=True)
CH = [C["g2"], C["a1"], C["a2"], C["b2"], C["g4"], C["x1"]]
make_song(f"{TMP}/music.wav", DUR + 1.5, 120, seed=643, prog_id=2, chimes=CH, finale=C["g4"], intro_soft=0.0)
subprocess.run(["cp", f"{TMP}/music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{TMP}/music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", f"{TMP}/music_n.wav"], check=True)
mus, _ = sf.read(f"{TMP}/music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["drain"], C["g2"], .75)                       # grey world: music only a little quieter, still happy
for pz, ans in (("pz1", "a1"), ("pz2", "a2")): seg(T[pz] - .1, C[ans], .4, .15)   # answer pauses: quiet so kids can answer
seg(T["pz3"] - .1, C["b2"], .45, .15)               # pause + Bunny's wait
mus = mus * g
SFXD = "/home/claude/golu_pipeline/assets/sfx"; cache = {}
def load(name):
    if name not in cache:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SFXD}/{name}.mp3", "-ac", "1", "-ar", str(SR), f"{TMP}/sfx_{name}.wav"], check=True)
        a, _ = sf.read(f"{TMP}/sfx_{name}.wav"); a = a / (np.abs(a).max() + 1e-9)
        pk = int(np.argmax(np.abs(a)[:int(SR * 1.0)])) / SR
        cache[name] = (a, pk)
    return cache[name]
sfx = np.zeros(N); SFX = []
def put(a, t, vol, name):
    s = max(0, int(t * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += vol * a[:n]; SFX.append((name, round(t, 2), vol))
def hit(name, t, vol, align_peak=True):
    a, pk = load(name); put(a, t + 1 / FPS - (pk if align_peak else 0), vol, name)
rng = np.random.default_rng(68)
def rustle(t, d=1.6, vol=.05):
    m = int(d * SR); tt = np.arange(m) / SR
    nz = np.convolve(rng.standard_normal(m), np.ones(5) / 5, "same") * (rng.random(m) > .7)
    a = nz * np.minimum(1, tt / .1) * np.minimum(1, (d - tt) / .5); put(a / np.abs(a).max(), t, vol, "rustle")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
# hook: brush swish, colours swirl into the brush (giggly pops), sparkle
hit("sparkle", 0.0, .1, False); hit("whoosh", T["sw"] - .05, .12, False)
for j in range(5): hit("pop", T["drain"] + .45 + .09 * j, .05 + .01 * (j % 2))
hit("sparkle", T["drain"] + .8, .1, False)
hit("pop", C["g1"] - .1, .08); hit("pop", C["g2"], .08)
for i, (pz, q) in enumerate((("pz1", "c1"), ("pz2", "c2"), ("pz3", "c3"))):
    hit("whoosh-short", C[q] - .05, .08, False)
    p = {"pz1": "p1", "pz2": "p1b", "pz3": "p1c"}[pz]
    for j in range(3): hit("click-soft", C[p] + .55 + .38 * j, .16, False)
for k in ("paint1", "paint2", "paint3"):
    hit("whoosh-short", T[k], .1, False); hit("sparkle", T[k] + .3, .16, False)
for a in ("a1", "a2", "b2"): hit("pop", C[a], .09)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .2, False)
hit("pop", C["b1"], .1); hit("click-soft", T["nod1"], .14, False); hit("click-soft", T["nod2"], .14, False)
hit("chime", T["burst"], .28, False); hit("impact-bass-1", T["burst"], .04); rustle(T["burst"] + .05, 2.2, .05)
hit("whoosh-short", T["hat"], .08, False); hit("pop", T["hat"] + .3, .12); hit("sparkle", T["hat"] + .32, .12, False)
for fr in (.46, .64, .82): hit("pop", C["g5"] + D["g5"] * fr, .08)
hit("chime", C["x1"], .18, False)
hit("sparkle", DUR - 1.0, .1, False); hit("sparkle", DUR - .42, .08, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write(f"{TMP}/mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{TMP}/mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
