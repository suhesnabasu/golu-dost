# Ep060 — Voices (Stage 8)
- Fish Audio S2.1 Pro through the Drive drop-box: job `tts_job_Ep060_feeling_sad.json` (24 lines → 28 takes, kids ×2) uploaded to the public folder (Drive id 1Q4NQ5LeGDv-fgHSeFohZ_Y5hwKfnqCrT) at ~17:00 IST. done.txt came back 28/28 ok within ~6 min and the wavs were fetched with buffer_post.fetch_tts. **No Kokoro.**
- Same voice per role as every episode (voices_fish.py ROLE map). Per-line S2 direction tags: soft/sad for g2, g3, k1, m2; caring for b0; calm for b2, k2; relieved for g5; laughing for h2.
- voices.py (Ep53/56 method): trim silences, loudnorm, kids = both takes mixed (or the best take plus a pitched double). Tempo 1.04–1.15 for normal lines, **never sped up for the sad/calm lines** (g2, g3, k1, m2, b0, b2, k2, g5).
- Listen-check by numbers: every line is 1.03–2.49 s long and none is silent. The cue sheet was re-timed from the real durations (timing.py → timing.json → cue_sheet.md). DUR 52.5 s (story target 40–55 s).
