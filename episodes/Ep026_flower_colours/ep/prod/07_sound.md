# Ep26 — Stage 7 Music & sound plan
- Score: music_gm.make_song seed 107, prog_id 1 (C–F–G–C), 120 bpm (beat 0.5 s), key C major; original melody, FluidR3 GM samples
  (strummed nylon guitar, xylophone/glockenspiel lead = Golu theme colours, acoustic bass, light kit). song.mid packed in src.
- Golu theme motif on the intro/finale via make_song (same generator as every episode); chimes on: bloom sticks (2.16), Pink answer
  (14.9), Mithu's hat (21.2), pot tok-tok, recap start (33.22), lesson (40.69); finale lift at l2.
- Music dips to 0.3 under both 1.0 s viewer pauses (pause1 13.9, pause2 19.4) and to 0.35 under the end question pause.
- Voices on top: music ducks up to −70 % under the voice envelope; kids chorus ×1.5. Mix loudnorm −14 LUFS / −1 dBTP.
- SFX (assets/sfx, Pixabay licence; vol 0.18–0.34, peak aligned 1 frame after the picture): whoosh on each colour/scene beat, whoosh-short
  for the breeze + Bunny's zoom + flights, pop on every bloom/card landing and each recap pill (8), sparkle on correct answers + hat,
  click-soft ×2 for "tum batao" ticks and the pot tok-tok, chime on "कल फिर मिलेंगे". Full list: sfx_cues.json.
- Event grid (s):
- hop: 1.71
- stick: 2.16
- orange: 4.21
- pink: 11.24
- zoomB: 12.48
- paw: 12.93
- nod: 13.62
- pause1: 13.9
- ans1: 14.9
- purple: 18.49
- pause2: 19.4
- ans2: 20.4
- shoot: 20.5
- hat: 21.2
- brown: 27.28
- again: 32.17
- recap: 33.22
- recap2: 36.41
- lesson: 39.01
- you: 42.74
- pause3: 44.44
- bye: 45.44
- loop: 47.82
- DUR: 48.75
