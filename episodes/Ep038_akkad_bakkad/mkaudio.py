import re
s=open('../src/s34/src_Ep034_old_macdonald/audio.py').read()
a=s.index('C = dict((k, v)'); b=s.index('mus, _ = sf.read'); c=s.index('seg(0, T["pop"]'); d=s.index('mus = mus * g'); e=s.index('hit("click-soft", 0.05'); g=s.index('json.dump(SFX')
s=(s[:a]+'''C = dict((k, v) for k, v in T["CUES"]); D = T["D"]; ON = T["ON"]
P1 = [C[l] + o for l in ("v1", "v2", "v3", "v4") for o in ON[l]]; P2 = [C[l] + o for l in ("e1", "e2", "e3", "e4") for o in ON[l]]
CH = [T["hat"], C["k1"], T["bwin"], C["r2"], C["x2"]]
make_song("/tmp/ep38_music.wav", DUR + 1.5, 120, seed=181, prog_id=1, chimes=CH, finale=C["x2"], intro_soft=0.0)
subprocess.run(["cp", "/tmp/ep38_music.mid", f"{HERE}/song.mid"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ep38_music.wav", "-af", "loudnorm=I=-20:TP=-2", "-ar", "44100", "/tmp/ep34_music_n.wav"], check=True)
'''+s[b:c]+'''seg(C["b1"] - .1, C["g1"] + .6, 0.55)                # Bunny hopes
seg(T["pause"], C["x2"] - .05, 0.3, 0.15)            # viewer pause
'''+s[d:e]+'''mus[-int(.06*SR):] *= np.linspace(1, 0, int(.06*SR))      # full music to the loop point
hb = T["headbop"]
hit("whoosh-short", hb, .16); hit("pop", hb + .3, .34); hit("pop", hb + .62, .28); hit("pop", hb + 1.0, .22)
for i, t in enumerate(P1 + P2): hit("pop", t, .2 if i not in (15, 31) else .36)      # one tick per count, under the voice
hit("sparkle", T["hat"] + .03, .3, False); hit("whoosh", T["mfly"], .24); hit("whoosh-short", T["mback"], .18); hit("pop", T["ballback"] + .5, .24)
hit("pop", C["b1"], .16); hit("sparkle", C["k1"] + .05, .2, False)
hit("riser", T["bwin"] - .55, .12, False, .6); hit("sparkle", T["bwin"] + .03, .3, False)
for k in ("bfly", "con", "pon", "gon"): hit("whoosh", T[k] + .1, .22); hit("pop", T[k] + .42, .22)
for j in range(3): hit("pop", C["r1"] + D["r1"] * (.36 * j) + .02, .24)
hit("pop", C["x1"], .2); hit("click-soft", T["pause"] + .12, .24, False); hit("click-soft", T["pause"] + .56, .24, False)
hit("whoosh", C["x2"] + .2, .24); hit("pop", C["x2"] + .55, .34); hit("sparkle", C["x2"] + .6, .26, False)
hit("whoosh-short", C["x2"] + 1.9, .18); hit("chime", C["g9"], .24, False)
'''+s[g:]).replace('ep34','ep38').replace('Ep34','Ep38').replace('end + 0.1 - 1e-6','end - 0.06')
open('audio.py','w').write(s)
