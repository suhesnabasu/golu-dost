"""Ep63 soundtrack: Fish voices on the cue sheet + original music_gm song (seed 571 prog 2) + bundled SFX (Pixabay licence)
+ synth wooden KNOCK (ठक-ठक), hen CLUCK, buckle CLICK + lip-sync envelopes.  usage: python3 audio.py <proj/assets> <lines dir>"""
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
CH = [T["song"], T["eng"], C["g4"], C["x2"]]
make_song("/tmp/claude-0/ep63_music.wav", DUR + 1.5, 120, seed=571, prog_id=2, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/claude-0/ep63_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/claude-0/ep63_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/claude-0/ep63_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/claude-0/ep63_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(0, T["song"] - .2, .55)                       # light intro (knock mystery)
seg(C["b1"] - .3, C["g3"] + D["g3"], .5)          # the wait
seg(T["pause"] - .1, C["x2"], .45, .15)           # viewer counting
mus = mus * g
SFXD = "/home/claude/golu_pipeline/assets/sfx"; cache = {}
def load(name):
    if name not in cache:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SFXD}/{name}.mp3", "-ac", "1", "-ar", str(SR), f"/tmp/claude-0/sfx_{name}.wav"], check=True)
        a, _ = sf.read(f"/tmp/claude-0/sfx_{name}.wav"); a = a / (np.abs(a).max() + 1e-9)
        pk = int(np.argmax(np.abs(a)[:int(SR * 1.0)])) / SR
        cache[name] = (a, pk)
    return cache[name]
sfx = np.zeros(N); SFX = []
def put(a, t, vol, name):
    s = max(0, int(t * SR)); n = min(len(a), N - s)
    if n > 0: sfx[s:s + n] += vol * a[:n]; SFX.append((name, round(t, 2), vol))
def hit(name, t, vol, align_peak=True):
    a, pk = load(name); put(a, t + 1 / FPS - (pk if align_peak else 0), vol, name)
rng = np.random.default_rng(63)
def knock(t, n=2, vol=.32, gap=.12):
    """wooden gate knock: short low thump (180 Hz decaying) + filtered click"""
    for k in range(n):
        m = int(.12 * SR); tt = np.arange(m) / SR
        a = np.sin(2 * np.pi * (190 - 300 * tt) * tt) * np.exp(-tt * 38) + .5 * np.convolve(rng.standard_normal(m), np.ones(6) / 6, "same") * np.exp(-tt * 90)
        put(a / np.abs(a).max(), t + k * gap + 1 / FPS, vol, "knock")
def cluck(t, n=2, vol=.13, base=520):
    """soft hen cluck 'कुक-कुक': n short nasal tones with a fast pitch drop"""
    for k in range(n):
        d = .11; m = int(d * SR); tt = np.arange(m) / SR
        fr = base * (1.3 - .5 * tt / d) * (1 + .02 * rng.standard_normal())
        ph = 2 * np.pi * np.cumsum(fr) / SR
        a = (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * np.sin(np.pi * tt / d) ** 1.5
        put(a / np.abs(a).max(), t + k * .16, vol, "cluck")
def flap(t, d=.4, vol=.05):
    m = int(d * SR); tt = np.arange(m) / SR
    nz = np.convolve(rng.standard_normal(m), np.ones(14) / 14, "same") * (.5 + .5 * np.sin(2 * np.pi * 11 * tt)) ** 2
    a = nz * np.minimum(1, (d - tt) / .1); put(a / np.abs(a).max(), t, vol, "flap")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
# hook knocks (frame 1) + during h1
knock(0.0, 3, .34, .1); knock(C["h1"] + D["h1"] * .55, 2)
hit("pop", C["g1"], .1)
hit("sparkle", T["song"], .1, False)
def nums(lid, a=.03, b=.2):
    for k in range(2): hit("pop", C[lid] + D[lid] * (a + b * k), .13)
nums("v1"); hit("whoosh-short", C["v1"] + D["v1"] * .04 + .05, .08); hit("whoosh-short", C["v1"] + D["v1"] * .26 + .05, .07)
put(np.sin(2*np.pi*2400*np.arange(int(.03*SR))/SR) * np.exp(-np.arange(int(.03*SR))/SR*120), C["v1"] + D["v1"] * .72, .12, "buckle-click")
hit("sparkle", C["v1"] + D["v1"] * .72, .14, False)
nums("v2"); knock(C["v2"] + D["v2"] * .45, 3); knock(C["m2"] + .05, 2); knock(C["m2"] + D["m2"] * .55, 2)
nums("v3"); hit("pop", C["v3"] + D["v3"] * .62, .1)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .2, False)
hit("pop", C["b1"], .12); hit("click-soft", C["g3"] - .5, .18, False); hit("click-soft", C["g3"] - .15, .18, False)
hit("whoosh-short", T["zip"], .1); hit("whoosh-short", T["back"] - .3, .09)
for k in range(4): hit("click-soft", T["zip"] + .55 + k * .22, .15, False)
nums("v4")
for k in range(4): hit("click-soft", C["v4"] + D["v4"] * .45 + k * .2 + .28, .16, False)
hit("sparkle", T["shab"], .12, False)
nums("v5"); to = C["v5"] + D["v5"] * .42; hit("whoosh-short", to, .09); flap(to + .36, .4); cluck(to + .82, 3, .14)
hit("sparkle", T["eng"], .1, False)
for lid in ("e1", "e2", "e3", "e4", "e5"): nums(lid)
hit("sparkle", C["e1"] + D["e1"] * .6, .12, False)
knock(C["e2"] + D["e2"] * .55, 2, .3); cluck(C["e2"] + D["e2"] * .55 + .3, 2, .1)
for k in range(4): hit("click-soft", C["e3"] + D["e3"] * .55 + k * .1, .12, False)
flap(C["e5"] + D["e5"] * .45, .5); cluck(C["e5"] + D["e5"] * .5, 3, .13)
hit("pop", C["g4"], .1)
cluck(T["nods"] + .05, 2, .14); flap(T["str"], .35)
hit("whoosh-short", T["str"] + .12, .08); hit("sparkle", T["hat"], .2, False)
for k in range(10): hit("pop", T["pause"] + k * .5, .14)
hit("chime", C["x2"], .26, False); cluck(C["x3"], 2, .1)
hit("sparkle", DUR - .78, .12, False); knock(DUR - .2, 2, .3, .09)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/claude-0/ep63_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/claude-0/ep63_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
