"""Ep64 soundtrack: Fish vocal sounds + original music_gm song + bundled SFX (Pixabay licence) + synthesised boings/whistle/squeaks + lip-sync envelopes.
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
C = dict((k, v) for k, v in T["CUES"]); CUE_END = C["g6"]
make_song("/tmp/ep64_music.wav", DUR + 1.5, 120, seed=587, prog_id=2, chimes=[T["endsin"], T["tassel"]], finale=CUE_END, intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep64_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep64_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep64_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep64_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(C["g3"], T["sling"], 0.45, .3)            # the strain: music holds its breath
seg(T["drape"] + .1, C["g4"] + .3, 0.2, .15)   # freeze before the double take
seg(T["cam"], T["cam"] + .7, 0.4, .15)          # the take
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
def flutter(t, d=.5, v=.08):
    L = int(d * SR); x = np.arange(L) / SR; a = np.random.RandomState(3).randn(L) * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * x)) ** 2
    a = np.convolve(a, np.ones(30) / 30, "same") * np.sin(np.pi * x / d); put(a / (np.abs(a).max() + 1e-9), t, v); SFX.append(("flutter*", round(t, 2), v))
whistle(0.0, .35, .1)                                   # frame 1: falling end
hit("whoosh-short", .0, .1); thud(T["flop1"], .2)
hit("click-soft", T["hookR"], .32, False); hit("ping", T["hookR"] + .02, .05, False)
for k in range(3): hit("click-soft", T["walk1"][0] + k * .27, .18, False)
hit("click-soft", T["hookL"], .32, False); hit("ping", T["hookL"] + .02, .05, False)
whistle(T["slip"], T["slip"] + .45, .1); thud(T["slip1"], .2)
for dt in (0, .2): hit("click-soft", T["taps"] + dt, .3, False)
hit("pop", C["b1"] - .02, .2)
hit("whoosh", T["zip"], .28); hit("pop", T["bgrab"] + .1, .18)
for k, t in enumerate(T["hops"]): boing(t + .02, .16 + .025 * k, 300 + 30 * k, 160, .3)
hit("pop", T["pop"], .22); whistle(T["bslip"], T["land"], .1); thud(T["land"], .3)
hit("whoosh-short", T["bback"], .14)
for k in range(3): hit("click-soft", T["walk2"][0] + k * .2, .18, False)
hit("riser", C["g3"] + .2, .12, False, maxlen=1.6)
hit("whoosh-cinematic", T["sling"], .3); thud(T["drape"], .16); hit("sparkle", T["drape"] + .05, .12, False)
flutter(T["mfly"], T["mnail"] - T["mfly"], .09); flutter(T["tassel"] + .1, T["mhome"] - T["tassel"], .08)
hit("sparkle", T["ends"] + .1, .2, False); hit("click-soft", T["endsin"], .3, False); hit("chime", T["endsin"] + .05, .16, False)
hit("pop", T["tassel"], .26); hit("sparkle", T["mhome"], .16, False)
hit("sparkle", C["g6"] + .2, .16, False)
hit("sparkle", T["lp"], .2, False); hit("whoosh-short", DUR - .35, .12)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.6 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep64_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep64_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
