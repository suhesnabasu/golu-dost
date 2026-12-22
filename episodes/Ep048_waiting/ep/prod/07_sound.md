# Ep48 — Stage 7 Music & sound design plan

- **Score:** music_gm.make_song(seed **283**, prog_id **1** = C–F–G–C, **120 bpm**, beat 0.5 s, own melody), real instrument samples
  (FluidR3 GM, MIT): nylon guitar strum, xylophone melody (Golu colour), glockenspiel sparkles (chimes at the hat, Chunmun's pop and the lesson),
  acoustic bass, light kit; generated 1.5 s longer than the video so it never fades before the loop. Golu-theme intro/finale come from make_song's
  built-in intro/finale (finale at g10).
- **Dynamics:** music ducks under every voice (envelope 70 %), hushes to 45 % during Bunny's slump (slump → g3), 25 % during the 1 s viewer
  pause after g9, 40 % around the squeak so it is heard.
- **Character colours:** Bunny's zooms = whoosh-short; Chunmun = synthesised high squeaks (no sample in the library); Mithu = his voice twice.
- **SFX (bundled HyperFrames library, Pixabay licence, 0.12–0.3):** leaf rustle (synth filtered noise) at 0.05 and at the breeze; whoosh-short on
  all 6 zooms; pop ×5 on the counted numbers (Golu) + click-soft ×5 on the kids' numbers; pop + sparkle when the card appears; sparkle at the
  gate; 2 squeaks + whoosh + soft thud (synth) at the arrival; pop + squeak at Chunmun's pop-up; pop/whoosh/pop/sparkle for the mitten-string
  hat; sparkle + squeak on the hug; chime on the lesson; yawn-squeak, whoosh, pop on the exit; pop at DUR−0.45 for the loop card.
  First transient lands one frame after its picture (hit() aligns the peak +1/30 s).
- **Cue sheet:** timing.json (CUES = every voice line with its start second, computed from the real Fish durations with ≥0.1 s gaps;
  event keys zc1, zg2, slump, cardup, nod, help, sq, arm, pop, pull, hat, hug, dip, hatin, lift, zg_end) and sfx_cues.json (every SFX + second).
- **Mix:** voices on top, kids ×1.5, loudnorm −14 LUFS / −1 dBTP → ep/assets/song.mp3; replaced into the render's audio before branding (Ep40 rule).
