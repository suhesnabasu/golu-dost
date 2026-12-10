# Ep030 — Voices
- Fish Audio S2.1 Pro via the Drive drop-box: job tts_job_Ep030_aloo_kachaloo.json (Drive 1rxXhGMTcU6CcofZQ30n44_TB_17VTtI_) — 27 lines / 38 clips (kids = 2 takes merged), ALL ok on the first try (done.txt), no Kokoro.
- Same voice per role as every episode (voices_fish.py ROLE): golu / bunny / mithu / kids.
- fish_prep.py (trim, level −16 LUFS, merge kids takes) → fit_lines.py (inner pauses >0.2 s → 0.14 s, atempo 1.06–1.3) so the Short lands at 48.25 s.
- Every line 0.54–2.75 s, none silent. Cue sheet and storyboard re-timed from these real durations (timing.py).
| id | role | raw s | fitted s | tempo |
|---|---|---|---|---|
| h1 | golu | 1.18 | 1.117 | 1.06 |
| h2 | mithu | 1.71 | 1.184 | 1.15 |
| c1 | golu | 2.63 | 1.625 | 1.22 |
| v1 | golu | 2.81 | 2.078 | 1.22 |
| v2 | kids | 1.99 | 1.739 | 1.15 |
| v3 | bunny | 1.89 | 1.568 | 1.15 |
| v4 | kids | 3.12 | 2.345 | 1.22 |
| v5 | golu | 2.68 | 2.019 | 1.22 |
| m0 | mithu | 2.15 | 1.577 | 1.22 |
| e1 | kids | 2.49 | 2.042 | 1.22 |
| e2 | kids | 3.3 | 2.709 | 1.22 |
| e3 | kids | 3.08 | 2.451 | 1.22 |
| e4 | kids | 3.93 | 2.754 | 1.3 |
| m1 | mithu | 2.57 | 1.854 | 1.22 |
| r0 | golu | 2.52 | 1.701 | 1.22 |
| r1a | golu | 0.73 | 0.685 | 1.06 |
| r2a | kids | 0.61 | 0.58 | 1.06 |
| r1b | golu | 0.57 | 0.544 | 1.06 |
| r2b | kids | 0.94 | 0.896 | 1.06 |
| r1c | golu | 0.8 | 0.759 | 1.06 |
| r2c | kids | 0.64 | 0.617 | 1.06 |
| r1d | golu | 0.86 | 0.813 | 1.06 |
| r2d | kids | 1.0 | 0.954 | 1.06 |
| y1 | golu | 1.5 | 1.302 | 1.15 |
| y2 | kids | 0.91 | 0.866 | 1.06 |
| g1 | golu | 1.47 | 1.282 | 1.15 |
| m2 | mithu | 1.85 | 1.395 | 1.15 |
