# Stage 8 — Voices · Ep 36

Fish Audio S2.1 Pro via the Drive drop-box (tts_job_Ep036_tidy_up.json in the public folder → GitHub poller → branch tts). All 22 lines (26 takes incl. kids _a/_b) came back OK on the first job — **no Kokoro fallback**. Roles fixed per voices_fish.py (golu/bunny/mithu = series voices, kids = 2-take chorus).
fish_prep.py cleaned + levelled; fit_lines.py trimmed inner pauses >0.2 s and sped long lines (atempo 1.1–1.25, all within 0.85–1.25).

| id | raw s | final s | tempo |
|---|---|---|---|
| h1 | 2.27 | 1.709 | 1.18 |
| m1 | 2.83 | 2.112 | 1.18 |
| b1 | 1.01 | 1.008 | 1.0 |
| g1 | 1.87 | 1.57 | 1.1 |
| k1 | 0.74 | 0.734 | 1.0 |
| g2 | 3.81 | 1.905 | 1.25 |
| m2 | 2.11 | 1.341 | 1.1 |
| b2 | 0.54 | 0.539 | 1.0 |
| b3 | 1.54 | 1.202 | 1.1 |
| m3 | 1.49 | 1.246 | 1.0 |
| g4 | 1.86 | 1.532 | 1.1 |
| b4 | 1.69 | 1.43 | 1.1 |
| m4 | 1.69 | 1.394 | 1.1 |
| g5 | 3.27 | 2.078 | 1.25 |
| m5 | 2.45 | 1.82 | 1.18 |
| g6 | 2.12 | 1.478 | 1.1 |
| k4 | 1.73 | 1.577 | 1.1 |
| r1 | 4.46 | 2.738 | 1.25 |
| r2 | 4.16 | 2.952 | 1.25 |
| e1 | 1.94 | 1.766 | 1.1 |
| e2 | 1.21 | 1.208 | 1.0 |
| e3 | 0.97 | 0.963 | 1.0 |

Total voice 34.3 s; DUR 41.75 s. Cue sheet + storyboard re-timed from these (timing.py).
