# Ep32 voices (Stage 8)
- Engine: Fish Audio S2.1 Pro (free API) via the Drive drop-box. Job **Ep032_shapes_star_heart** (tts_job_Ep032_shapes_star_heart.json, public folder, uploaded 11 Dec by the interrupted 11 Dec morning run with exactly these lines); done.txt = 27/27 ok. Re-used (no new Fish job needed — the script review changed no line).
- Fixed roles (voices_fish.py): golu/mithu = "Girl kid" voice with role tags, bunny = "indian girl", kids = 2-take chorus (merged by fish_prep.py). No Kokoro.
- fish_prep.py (trim, level) → fit_lines.py (inner pauses >0.2 s → 0.14 s; atempo 1.0–1.25 by length). Total voice 42.6 s → 34.3 s.
- Listen-check by numbers: every line 0.5–2.7 s, none silent. Cue sheet re-timed from the real durations (timing.py) → DUR 42.75 s.

| id | start s | role | raw dur | fitted dur | tempo |
|---|---|---|---|---|---|
| h1 | 0.40 | golu | 3.10 | 1.96 | 1.25 |
| h2 | 2.50 | mithu | 2.36 | 1.85 | 1.18 |
| s1 | 4.80 | golu | 2.12 | 1.65 | 1.1 |
| s1b | 6.59 | golu | 0.87 | 0.87 | 1.0 |
| s2 | 7.60 | mithu | 1.86 | 1.24 | 1.1 |
| s3 | 8.98 | kids | 1.70 | 1.49 | 1.1 |
| m1 | 11.61 | mithu | 3.32 | 2.66 | 1.25 |
| d1 | 14.42 | golu | 3.05 | 1.99 | 1.25 |
| d1b | 16.55 | golu | 0.93 | 0.93 | 1.0 |
| d2 | 18.53 | kids | 1.54 | 1.30 | 1.1 |
| d3 | 19.97 | mithu | 1.46 | 1.34 | 1.0 |
| d4 | 21.45 | golu | 2.23 | 1.63 | 1.18 |
| r1 | 23.53 | golu | 1.29 | 1.28 | 1.0 |
| b1 | 25.02 | bunny | 0.51 | 0.50 | 1.0 |
| b2 | 26.52 | bunny | 0.60 | 0.58 | 1.0 |
| k3 | 27.25 | kids | 1.13 | 1.13 | 1.0 |
| m2 | 28.52 | mithu | 2.70 | 1.97 | 1.18 |
| f1 | 30.64 | golu | 2.29 | 1.83 | 1.18 |
| g2 | 32.61 | golu | 1.98 | 1.71 | 1.1 |
| rc | 34.62 | golu | 2.00 | 1.52 | 1.1 |
| rk | 36.28 | kids | 2.31 | 1.96 | 1.18 |
| e1 | 38.49 | golu | 1.20 | 1.20 | 1.0 |
| e2 | 39.83 | mithu | 2.06 | 1.69 | 1.1 |
