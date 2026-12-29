"""Ep61 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + lip-sync envelopes.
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
CH = [T["star"], C["k6"], C["g9"]]
make_song("/tmp/ep61_music.wav", DUR + 1.5, 120, seed=557, prog_id=1, chimes=CH, finale=C["g9"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep61_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep61_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep61_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep61_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["b1"] + D["b1"], C["g6"] + .4, 0.45, .15)         # Bunny waits for the nod
seg(C["g7"], T["star"], 0.6, .2)                         # hush before the New-Year star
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
def boing(t, v=.16):            # synthesised springy tinsel "boing"
    L = int(.4 * SR); x = np.arange(L) / SR; b = np.sin(2*np.pi*(260 + 180*np.exp(-x*6)*np.sin(2*np.pi*11*x))*x) * np.exp(-x * 7)
    s0 = int(t * SR); sfx[s0:s0+L] += v * b[:max(0, min(L, N - s0))]; SFX.append(("boing", round(t, 2), v))
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
def toot(t, v=.2):              # synthesised toy-train whistle (two-tone)
    L = int(.5 * SR); x = np.arange(L) / SR; env = np.minimum(1, x / .03) * np.exp(-np.maximum(0, x - .3) * 12)
    b = (np.sin(2*np.pi*620*x) + .7*np.sin(2*np.pi*780*x) + .3*np.sin(2*np.pi*1240*x)) * env * (1 + .05*np.sin(2*np.pi*6*x))
    b += np.random.RandomState(7).randn(L) * .08 * env
    s0 = int(t * SR); n = max(0, min(L, N - s0)); sfx[s0:s0+n] += v * b[:n] / 2; SFX.append(("toot", round(t, 2), v))
def clack(t, v=.18):            # coupling clack (two short noise ticks)
    for dt in (0, .07):
        L = int(.04 * SR); b = np.random.RandomState(int(t*100)).randn(L) * np.exp(-np.arange(L) / SR * 90)
        s0 = int((t + dt) * SR); n = max(0, min(L, N - s0)); sfx[s0:s0+n] += v * b[:n]; SFX.append(("clack", round(t + dt, 2), v))
def chug(t, v=.07):            # little "chuff" while the carriage rolls
    for j in range(3):
        L = int(.06 * SR); b = np.random.RandomState(j+int(t*10)).randn(L) * np.exp(-np.arange(L) / SR * 40)
        s0 = int((t + j*.1) * SR); n = max(0, min(L, N - s0)); sfx[s0:s0+n] += v * b[:n]
sp = T["spring"]
toot(sp - .04); hit("whoosh-short", sp + .12, .14); hit("pop", sp + .8, .24); hit("sparkle", sp + .82, .16, False)
for n in range(7):
    t = OCC[f"h{n+1}"][0] if n < 4 else OCC[f"bh{n+1}"][0]
    chug(t - .4); clack(t); hit("pop", t + .03, .2)
for j in range(2): hit("click-soft", T["taps"] + j * .22, .3, False)
hit("riser", T["star"] - .6, .12); hit("sparkle", T["star"], .26, False); hit("chime", T["star"] + .05, .24, False)
hit("sparkle", C["k6"], .2, False); hit("pop", C["k6"] + .1, .12)
hit("sparkle", T["well"] + D["m3"] + .1, .14, False)
for n in range(7):
    hit("ping", OCC[f"h{n+1}"][-1] + .02, .04, False)
lp = DUR - .95
hit("whoosh", lp, .18); hit("sparkle", lp + .5, .14, False); hit("chime", C["g9"], .14, False)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep61_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep61_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
