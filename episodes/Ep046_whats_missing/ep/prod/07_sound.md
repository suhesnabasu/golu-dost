# Ep46 — Music & sound plan (Stage 7)
- Song: music_gm.make_song seed 271, prog 2, 120 bpm (beat 0.5 s), length DUR+1.5 s (no fade before the loop); own melody, real-instrument
  soundfont; chimes on the cap reveal (16.78), the mitten reveal (34.1) and the viewer line (47.0); finale from "कल फिर मिलेंगे" (49.4).
- Ducking: music under voices (−70 % with the voice envelope); hushed to 45 % while eyes are closed; 25 % during both 1 s viewer pauses.
- SFX (bundled library, Pixabay licence; sfx_cues.json has all 40): synthesised soft "ठक" quilt knock at 0.32; pops on the item hop wave, every
  item name (g2, r1), every ghost and reveal; whoosh on both dims and the zoom; click-soft ticks on 1-2-3 and in the viewer pauses;
  sparkle on both reveals; chime on the viewer line. SFX 0.16–0.36 so voices stay on top.
- Cue sheet: timing.json (CUES) — g1 0.30 · g2 2.54 · k2 6.32 · g3 8.49 · g4 11.20 · k3 14.02 · k3e 14.98 · m1 16.88 · g5 19.40 · b1 22.44 ·
  g6 24.13 · g7 28.27 · k4 31.00 · k4e 32.46 · b2 34.23 · g8 34.84 · r1 37.88 · r2 43.26 · m2 45.42 · g9 47.00 · g10 49.43 · k5 50.81; DUR 52.75.
- Master: loudnorm −14 LUFS, TP −1 (assets/song.mp3); the render's audio is replaced by song.mp3 before branding (Ep24/Ep40 rule).
