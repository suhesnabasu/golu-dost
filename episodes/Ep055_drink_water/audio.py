"""Ep55 soundtrack: Fish voices on the cue sheet + original music_gm song + bundled SFX (Pixabay licence) + synth water/gulp + lip-sync envelopes.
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
CH = [C["g2"], C["g4"], C["b4"], C["g7"], C["g10"]]
make_song("/tmp/ep55_music.wav", DUR + 1.5, 120, seed=449, prog_id=2, chimes=CH, finale=C["g10"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep55_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep55_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep55_music_n.wav"], check=True)
mus, _ = sf.read("/tmp/ep55_music_n.wav")
if mus.ndim > 1: mus = mus.mean(1)
mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
g = np.ones(N)
def seg(t0, t1, v, ramp=0.25):
    a0, a1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g[a0:a1] = np.minimum(g[a0:a1], v)
    g[max(0, a0 - r):a0] = np.minimum(g[max(0, a0 - r):a0], np.linspace(1, v, a0 - max(0, a0 - r)))
    g[a1:a1 + r] = np.minimum(g[a1:a1 + r], np.linspace(v, 1, len(g[a1:a1 + r])))
seg(T["sip"], C["g4"], .35)                      # quiet sips
seg(C["b3"], C["g5"] + 1.0, .5)                  # the wait
seg(C["b4"], C["b4"] + D["b4"], .4)
seg(T["pause"], C["g10"], .3, .15)               # viewer pause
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
rng = np.random.default_rng(55)
def gulp(t, vol=.25):      # soft synthesised gulp: low "glk" with a pitch drop
    n = int(.13 * SR); tt = np.arange(n) / SR; fr = 260 - 900 * tt
    a = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 28); put(a, t, vol, "gulp")
def pour(t, d, vol=.12):   # water stream: filtered noise with a rising tone (glass filling)
    n = int(d * SR); tt = np.arange(n) / SR
    nz = np.convolve(rng.standard_normal(n), np.ones(12) / 12, "same")
    tone = .3 * np.sin(2 * np.pi * np.cumsum(500 + 500 * tt / d) / SR)
    a = (nz + tone) * np.minimum(1, tt / .05) * np.minimum(1, (d - tt) / .1); put(a / np.abs(a).max(), t, vol, "pour")
def ting(t, vol=.22):      # soft metal "ting" (steel glass landing)
    n = int(.6 * SR); tt = np.arange(n) / SR
    a = (np.sin(2*np.pi*1850*tt) + .5*np.sin(2*np.pi*2770*tt) + .3*np.sin(2*np.pi*4100*tt)) * np.exp(-tt * 7); put(a / 1.8, t, vol, "ting")
mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))
hit("whoosh-short", T["zoom"], .24)
for j in range(4): gulp(C["b1"] + .25 + j * .2, .2)
for t in T["ON"]["b2"]: hit("pop", C["b2"] + t, .22)
hit("whoosh", T["hat"], .14); hit("sparkle", T["hat"] + .5, .16, False); ting(T["hat"] + .92, .24)
hit("pop", C["g2"] + .5, .16)
hit("whoosh-short", T["take"] + .2, .12); hit("pop", C["g3"] + .3, .16)
for j in range(2): gulp(T["sip"] + .2 + j * .7, .14)
hit("sparkle", C["g4"] + .45, .2, False)
hit("whoosh", T["back"], .12); ting(T["back"] + .9, .2)
for j in range(2): hit("click-soft", T["taps"] + j * .2, .2, False)
hit("pop", C["b3"], .14); hit("click-soft", C["g5"] - .45, .18, False); hit("click-soft", C["g5"] - .1, .18, False)
hit("click-soft", T["fill"], .25, False); pour(T["fill"] + .05, .9, .12)
hit("whoosh-short", T["fill"] + 1.1, .12); hit("pop", T["sit"], .18)
for j in range(2): gulp(C["b4"] + .35 + j * .75, .14)
hit("sparkle", C["b4"] + 1.65, .22, False); hit("chime", C["g6"], .2, False)
hit("whoosh-short", C["g7"], .14)
for t in T["ON"]["g7p"]: hit("pop", C["g7"] + t, .2)
hit("pop", C["g8"], .16); hit("click-soft", T["pause"] + .1, .2, False)
hit("chime", C["g10"], .3, False); hit("sparkle", DUR - 1.0, .16, False); hit("whoosh-short", DUR - .5, .14)
json.dump(SFX, open(f"{HERE}/sfx_cues.json", "w"))
mus = mus + sfx
venv = np.convolve(np.abs(voice), np.ones(2205) / 2205, "same")
mix = mus * (1 - 0.7 * np.clip(venv / 0.02, 0, 1)) + voice * 1.0
mix = mix / np.abs(mix).max() * 0.93
sf.write("/tmp/ep55_mix.wav", mix.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep55_mix.wav", "-af", "loudnorm=I=-14:TP=-1", "-ar", "44100", "-b:a", "192k", f"{OUT}/song.mp3"], check=True)
print("ok", end, len(SFX))
