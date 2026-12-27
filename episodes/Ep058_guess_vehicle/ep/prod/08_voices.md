# 08 Voices — Ep058
- Engine: **Fish Audio S2.1 Pro** via the Drive drop-box (public folder) → GitHub poller → branch tts. Job `tts_job_Ep058_guess_vehicle.json` (31 lines, kids = 2 takes each) — all 37 clips ok; re-voice job `tts_job_Ep058_g2fix.json` (g2 changed to "गोल पहिये… और घंटी!" after the script review) ok. **No Kokoro used.**
- Fixed voices (voices_fish.ROLE): golu/mithu = "Girl kid" voice with their delivery tags, bunny = "indian girl", kids = both voices merged (kids2.py: trimmed + stretched to a common length).
- fish_prep.py → lines/ (cleaned, levelled); tight.py → tl/ (inner pauses > 0.16 s cut to 0.13 s, tempo ≤ 1.2 on Mithu lines, ≤ 1.15 Golu).
- Durations (s): g1 1.71, m1 1.39, g2 1.83, m5 2.54, g3 1.42, g4 0.75, k1 0.75, m2 1.63, g5 1.39, b1 1.13, g6 1.86, b2 1.12, b3 0.48, k2 1.06, m3 1.28, g7 1.49, g8 2.05, g13 1.1, m6 1.52, g9 1.7, g10 0.9, k3 0.83, g14 2.28, m4 1.63, g11 2.41, k4 2.38, g12 1.66, k5 1.51, x1 1.82, x2 1.3, x3 1.07. All within 0.3–6 s, none silent.
- Cue sheet and storyboard re-timed to these durations (timing.py → timing.json); total voiced 46.0 s in a 59.0 s film.
