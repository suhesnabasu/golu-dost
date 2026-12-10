# Ep030 — Music & sound plan
- Song: music_gm.make_song(seed=127, prog_id=1, 120 bpm, beat 0.5 s) — our OWN melody/arrangement (strummed guitar, xylophone, glockenspiel, bass, light kit), NOT any channel's Aloo Kachaloo tune. Chimes on pop/sleep/laugh/hat/recap/bye; finale lift at y1. MIDI saved as song.mid.
- Character colours: Bunny's dholak is acted on screen over the beat (drum rolls on v5/e4/recap/dance-along).
- Music dips: hook to the pop at 0.7 (sleepy basket), the 'sleeping' line at 0.55. Voices always on top (music ducks 70% under the voice envelope).
- SFX (bundled HyperFrames/Pixabay library, 0.16–0.34, transients aligned 1 frame after the picture): pop on each new card/word, whoosh-cinematic for the cold gust (short, trimmed), whoosh on verse starts + calyx flight, sparkle on the pop-up/hug/hat, chime on bye. See sfx_cues.json.
- Mix: loudnorm −14 LUFS / −1 dBTP → assets/song.mp3.
- Cue sheet (line, start s): [["h1", 0.16], ["h2", 1.44], ["c1", 3.12], ["v1", 5.04], ["v2", 7.28], ["v3", 9.32], ["v4", 11.14], ["v5", 13.74], ["m0", 15.92], ["e1", 17.85], ["e2", 20.05], ["e3", 22.96], ["e4", 25.57], ["m1", 28.68], ["r0", 30.83], ["r1a", 32.83], ["r2a", 33.67], ["r1b", 34.45], ["r2b", 35.15], ["r1c", 36.25], ["r2c", 37.17], ["r1d", 37.99], ["r2d", 38.96], ["y1", 40.26], ["y2", 41.72], ["g1", 44.19], ["m2", 45.63]]
