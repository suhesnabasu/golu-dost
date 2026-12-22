# Ep48 — Stage 8 Voices
Fish Audio S2.1 Pro via the Drive drop-box (job **Ep048_waiting**, tts_job_Ep048_waiting.json, Drive 141GxgJVkXhqQRdTOgJHNSzXDP4HHOiq3): **31/31 takes ok on the first try, no Kokoro**.
Same voice per role as every episode (voices_fish.py ROLE map: golu/mithu = Girl kid, bunny = indian girl, kids = 2-take chorus).
Processing: fish_prep.py (trim, level) → tight.py (inner pauses ≤0.13 s; tempo m1 1.1, m4 1.12, g7 1.06, g8a 1.08, g5 1.06, m2 1.05) → kids.py
(word-aligned chorus for k2 and k5; k1/k3/k4 kept as the plain mix because their word gaps were not separable). Listen-check by numbers:
every line 0.6–3.0 s, none silent. Cue sheet re-timed to these durations (timing.py); g4 word onsets read by hand from the energy curve
(0.00/0.61/1.40/1.97/2.52 s) for the bulb + number sync.

| id | role | dur (s) | cue (s) |
|---|---|---|---|
| b1 | bunny | 0.88 | 0.35 |
| m1 | mithu | 2.07 | 1.38 |
| g1 | golu | 1.76 | 3.65 |
| b2 | bunny | 1.01 | 5.86 |
| m2 | mithu | 1.35 | 7.42 |
| g2 | golu | 1.77 | 9.47 |
| k1 | kids | 1.41 | 11.34 |
| b3 | bunny | 1.26 | 12.95 |
| g3 | golu | 1.83 | 14.56 |
| g4 | golu | 2.98 | 16.64 |
| k2 | kids | 2.16 | 19.77 |
| g5 | golu | 1.9 | 22.23 |
| b4 | bunny | 0.77 | 24.38 |
| g6 | golu | 1.4 | 25.6 |
| m3 | mithu | 1.21 | 28.7 |
| b5 | bunny | 0.63 | 30.03 |
| g7 | golu | 2.47 | 30.78 |
| k5 | kids | 0.91 | 33.35 |
| m4 | mithu | 1.66 | 35.11 |
| b6 | bunny | 1.19 | 36.92 |
| g8a | golu | 1.94 | 38.31 |
| g8b | golu | 1.66 | 40.45 |
| k3 | kids | 1.52 | 42.21 |
| g9 | golu | 1.94 | 44.03 |
| g10 | golu | 1.26 | 47.02 |
| k4 | kids | 1.26 | 48.38 |
