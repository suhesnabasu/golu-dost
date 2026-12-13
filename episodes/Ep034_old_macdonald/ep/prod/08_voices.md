# Ep034 — Voices
- Fish Audio S2.1 Pro via the Drive drop-box: job tts_job_Ep034_old_macdonald.json (Drive 1UD6q4s-G1AXFu_ryWFX2QQxKwPP1t9AH) — 27 lines / 38 clips (kids = 2 takes merged), ALL ok on the first try (done.txt). No Kokoro.
- Same voice per role as every episode (voices_fish.py ROLE): golu / bunny / mithu / nar (Oonie) / kids.
- TTS spellings per script review: म्म्बाँ for म्बाँ (screen keeps म्बाँ), "E-I-E-I-O" in Latin inside the Hindi lines, "पूं… पूं!" for the trumpet.
- fish_prep.py (trim, level, merge kids takes) → fit_lines.py (inner pauses >0.16 s trimmed, atempo 1.12–1.34) — raw sum 70.3 s → 47.5 s so the Short lands at 56.0 s. Every line 1.08–3.81 s, none silent. Cue sheet + storyboard re-timed from these real durations (timing.py).
| id | role | raw s | fitted s | tempo |
|---|---|---|---|---|
| h1 | golu | 3.4 | 1.594 | 1.34 |
| h2 | mithu | 2.13 | 1.199 | 1.2 |
| c1 | golu | 2.55 | 1.39 | 1.28 |
| v1 | kids | 3.09 | 2.315 | 1.34 |
| v2 | kids | 4.53 | 3.386 | 1.34 |
| v3 | kids | 3.82 | 2.53 | 1.34 |
| v4 | bunny | 1.59 | 1.209 | 1.2 |
| v5 | golu | 1.77 | 1.48 | 1.2 |
| m1 | mithu | 4.29 | 2.41 | 1.34 |
| o1 | nar | 1.79 | 1.163 | 1.2 |
| e1 | kids | 4.85 | 3.551 | 1.34 |
| e2 | kids | 5.12 | 3.322 | 1.34 |
| e3 | kids | 3.04 | 2.269 | 1.34 |
| e4 | kids | 3.85 | 2.497 | 1.34 |
| t1 | golu | 4.46 | 2.322 | 1.34 |
| r1a | golu | 2.22 | 1.413 | 1.28 |
| r2a | kids | 1.56 | 1.3 | 1.2 |
| r1b | golu | 2.06 | 1.296 | 1.2 |
| r2b | kids | 1.3 | 1.095 | 1.12 |
| r1c | golu | 1.67 | 1.166 | 1.2 |
| r2c | kids | 1.37 | 1.081 | 1.12 |
| r1d | golu | 1.21 | 1.077 | 1.12 |
| r2d | kids | 1.23 | 1.102 | 1.12 |
| x1 | golu | 2.41 | 1.625 | 1.28 |
| x2 | golu | 1.65 | 1.183 | 1.2 |
| g1 | golu | 1.43 | 1.278 | 1.12 |
| m2 | mithu | 1.88 | 1.277 | 1.2 |
