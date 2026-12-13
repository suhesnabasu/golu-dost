# Ep034 — Music & sound plan
- Song: music_gm.make_song(seed=131, prog_id=2, 120 bpm, beat 0.5 s) — our OWN melody/arrangement (strummed guitar, xylophone, glockenspiel, bass, light kit). NOT the famous Old MacDonald tune; the voices chant on the beat (no descending 5-note E-I-E-I-O figure). MIDI saved as song.mid.
- Character colours on screen: Bunny's dholak drum rolls on c1, verses and e4 (acted over the beat).
- Chimes: cow pop, cow reveal, hat, Oonie perk, the Hindi/English twist, the laugh, bye. Finale lift at x2.
- Music dips: hook (0.75 until the cow pops), viewer pause "तुम बोलो!" (0.3 for 1.0 s). Voices always on top (music ducks 70% under the voice envelope).
- SFX (bundled HyperFrames/Pixabay, 0.12–0.32): see sfx_cues.json — click-soft hay rustles, pop on every animal/card, whoosh on verse starts + straw flights, sparkle on reveals/hat, riser into the trumpet, chime on bye.
- Mix: loudnorm −14 LUFS / −1 dBTP → assets/song.mp3.
- Cue sheet (line, start s): [["h1", 0.15], ["h2", 1.88], ["c1", 3.28], ["v1", 4.97], ["v2", 7.42], ["v3", 10.95], ["v4", 13.68], ["v5", 15.09], ["m1", 16.71], ["o1", 19.57], ["e1", 21.08], ["e2", 24.77], ["e3", 28.23], ["e4", 30.64], ["t1", 33.49], ["r1a", 36.86], ["r2a", 38.41], ["r1b", 39.87], ["r2b", 41.31], ["r1c", 42.56], ["r2c", 43.87], ["r1d", 45.11], ["r2d", 46.33], ["x1", 47.78], ["x2", 50.41], ["g1", 52.19], ["m2", 53.61]]
