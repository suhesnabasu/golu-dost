# Ep 18 — Music & sound design plan

- **Song:** `music_gm.make_song()` seed **67**, prog_id **0** (music_gm has 3 progressions; seed 67 never used before — earlier seeds 41, 43, 47, 53, 59, 61). 120 bpm, beat 0.5 s, C major (music_gm). Procedural original melody — it does not follow any channel's tune for this rhyme.
- **Golu theme:** the music_gm intro/finale motif (xylophone + glockenspiel) opens on the splash and returns on the lesson line (finale = r1).
- **Character colours:** Golu = xylophone/bass (song bed), kids = claps on the chorus (music_gm drums), Mithu = whistle-like pops on his ×2 lines. chimes=[splash, crown bow, petal landing, count] (music_gm chimes).
- **Structure:** hook splash (0–2) → discover (2–11, light) → Hindi verse (full band) → English verse (full band) → twist (music dips 0.45 under the trunk reach on v3 and holds before the double leap) → lesson (finale motif) → count → bye (soft tail 0.6 into the loop).
- **SFX (assets/sfx, Pixabay licence), 0.14–0.3, peak-aligned 1 frame after the picture:**
  - splash = pop (rate .7) + whoosh-short + sparkle (hook, t2 ×2, e1 small)
  - fish bow / crown = ping; ripples on the पानी sweep = 3 soft pings
  - shy "bloop" dive on v3 = pop at rate .5 + 3 tiny pops for bubbles (no sting, no scary sound)
  - smile on v4 = sparkle; cards = pop; petal flight = whoosh-short; petal lands = pop + sparkle
  - lesson = chime; count = sparkle + pop per baby, pops on the kids' flashes; bye = whoosh-short; loop = soft sparkle.
- **Mix:** voices on top, music ducks 60% under voice (envelope), kids chorus ×1.5, loudnorm −14 LUFS / TP −1. Measured after render (qa/audio_levels.txt).
- Full cue sheet with seconds: `timing.json` (voice cues) + `sfx_cues.json` (every SFX with its second), written by timing.py / audio.py after the Fish durations are known.
