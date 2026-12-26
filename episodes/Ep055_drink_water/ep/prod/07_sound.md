# Ep055 — music & sound plan (Stage 7)
- Song: music_gm make_song seed 449 prog 2, 120 bpm (beat 0.5 s), generated DUR+1.5 s so it never fades before the loop; series signature motif intro/finale by make_song; chimes on g2, g4, b4, g7, g10; finale at g10. Loudnorm music −20 LUFS, final mix −14 LUFS (TP −1).
- Ducking: music × (1 − 0.7·voice envelope); extra dips: Golu's sips (.35), Bunny's wait b3→g5 (.5), her sips (.4), viewer pause (.3).
- Character colours via the song's instruments (xylophone/bass for Golu; Bunny's pizzicato feel in the bed).
- SFX (Pixabay bundled library, 0.12–0.3): whoosh-short (snatch, scene beats), pop (hiccups, cards, pills), sparkle (hat, water, hiccups gone, loop refill), chime (praise, bye), click-soft (foot taps, nods, tap knob, viewer pause). Synthesised in audio.py: soft GULP (pitch-drop blip), POUR (filtered noise + rising tone, 0.9 s), steel TING (glass landing on Mithu / back on the shelf). 40 SFX total, list in sfx_cues.json.
- Voices on top; kids ×1.5 gain. Cue sheet = 08_voices.md.
