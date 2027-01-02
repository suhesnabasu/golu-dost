"""Ep70 soundtrack: Fish voices on the cue sheet + original music_gm song (seed 661 prog 1) + bundled SFX (Pixabay licence)
+ synthesised SNIFFS, Chunmun SQUEAKS, guard-march DRUM taps + lip-sync envelopes.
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
    role = info[lid]["role"]
    if role == "kids": a = a * 1.5
    s = int(t0 * SR); voice[s:s + len(a)] += a[:N - s]
    hop = SR // FPS
    for k in range(len(a) // hop):
        fi = int(round(t0 * FPS)) + k
        if fi < len(env[role]): env[role][fi] = np.sqrt(np.mean(a[k * hop:(k + 1) * hop] ** 2))
lips = {"fps": FPS}
for r, e in env.items():
    m = np.percentile(e[e > 0], 85) if (e > 0).any() else 1.0; e = np.clip(e / m, 0, 1)
    lips[r] = np.where(e < 0.18, 0, np.where(e < 0.45, 1, np.where(e < 0.75, 2, 3))).astype(int).tolist()
json.dump(lips, open(f"{OUT}/lips.json", "w"))
C = dict((k, v) for k, v in T["CUES"]); D = T["D"]
TMP = "/tmp/claude-0/ep70"; os.makedirs(TMP, exist_ok=True)
CH = [C["g2"], C["g7"], C["g11"], C["g10"], C["x1"]]
make_song(f"{TMP}/music.wav", DUR + 1.5, 120, seed=661, prog_id=1, chimes=CH, finale=C["g11"], intro_soft=0.0)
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
seg(T["glance"], T["catch"], .45)                   # sneaky temptation: music tiptoes quietly
seg(T["nod1"] - .6, C["g7"], .5, .15)               # Bunny's visible wait
seg(T["pz"], C["x1"], .4, .15)                      # viewer question pause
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
rng = np.random.default_rng(70)
def sniff(t, vol=.22):
    d = .2; m = int(d * SR); tt = np.arange(m) / SR
    nz = rng.standard_normal(m); nz = np.convolve(nz, np.ones(3) / 3, "same") - np.convolve(nz, np.ones(25) / 25, "same")
    a = nz * np.sin(np.pi * tt / d) ** 1.5; put(a / np.abs(a).max(), t, vol, "sniff")
def squeak(t, vol=.12, f0=1900, f1=2700, d=.09):
    m = int(d * SR); tt = np.arange(m) / SR; fr = np.linspace(f0, f1, m)
    a = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * tt / d); put(a, t, vol, "squeak")
def drum(t, vol=.25):
    d = .16; m = int(d * SR); tt = np.arange(m) / SR
    a = np.sin(2 * np.pi * (90 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 22) + .3 * rng.standard_normal(m) * np.exp(-tt * 60)
    put(a / np.abs(a).max(), t, vol, "drum")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
# hook: wobble squeaks, plop, sparkle
squeak(0.15, .08); squeak(.5, .07, 2100, 2900); hit("whoosh-short", T["plop"] - .1, .08, False); hit("pop", T["plop"] + .32, .12); hit("sparkle", T["plop"] + .3, .1, False)
squeak(T["please"] + .1, .1); hit("pop", T["please"] + .4, .07)
squeak(T["nods"] + .05, .1, 2000, 3000); squeak(T["nods"] + .37, .08)
hit("pop", C["g2"], .07); hit("sparkle", C["k1"], .08, False)
squeak(T["zip"] + .2, .08); hit("whoosh-short", T["zip"] + .35, .11, False)
sniff(T["sniff"]); sniff(T["sniff"] + .28)
hit("riser", T["creep"], .05, False)
hit("whoosh-short", T["catch"], .1, False); hit("pop", T["catch"] + .1, .1)
hit("whoosh", T["bzoom"] - .05, .14, False); hit("pop", T["bzoom"] + .32, .08)
hit("pop", C["b2"], .07); hit("click-soft", T["nod1"], .14, False); hit("click-soft", T["nod2"], .14, False)
for j in range(4): drum(T["guard"] + j * .25, .22 if j % 2 == 0 else .16)
hit("pop", C["m2"], .06); hit("sparkle", C["m3"], .08, False)
hit("whoosh-short", T["back"], .11, False); squeak(T["back"] + .4, .1, 2000, 3100)
hit("whoosh-short", T["slide"], .06, False)
for j in range(3): squeak(T["joy"] - .2 + .12 * j, .08, 2100 + 150 * j, 3000)
hit("chime", C["g11"], .22, False); hit("sparkle", C["k2"], .1, False)
hit("click-soft", T["brk"] + .2, .25, False); hit("pop", T["brk"] + .45, .1)
for k in range(3): hit("pop", T["brk"] + .9 + .15 * k, .07)
hit("whoosh-short", T["hat"], .08, False); hit("pop", T["hat"] + .6, .12); hit("sparkle", T["hat"] + .62, .1, False)
for j in range(3): hit("click-soft", T["pz"] + .05 + .36 * j, .14, False)
hit("chime", C["x1"], .16, False)
hit("whoosh-short", C["k3"] + D["k3"], .09, False)
hit("sparkle", T["reset"] - .3, .1, False); hit("whoosh-short", T["reset"], .07, False); squeak(T["reset"] + .3, .07)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write(f"{TMP}/mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{TMP}/mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
