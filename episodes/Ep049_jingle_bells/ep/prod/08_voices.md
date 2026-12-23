# 08 Voices — Ep049
- Fish Audio S2.1 Pro via the Drive drop-box: job tts_job_Ep049_jingle_bells.json (35 takes = 26 lines, kids lines ×2 takes) uploaded to the public folder
  (Drive id 1DM4nJkUpJhJi3gAxhl-DoquDbc6XMDKm); done.txt OK, all 35 wavs fetched with buffer_post.fetch_tts within ~3 min. **No Kokoro.**
- Same voice per role as every episode (voices_fish.py ROLE: golu/mithu = "Girl kid" with role tags, bunny = "indian girl", kids = both voices).
- voices.py (Ep45 method): trim silences, loudnorm, tempo-fit the 8 rhyme lines to the 2-s bar (v1 1.90, v2 1.76, v3 1.95, v4 1.75, e1 1.92, e2 1.74,
  e3 1.89, e4 1.96 s; tempo factors 0.83–1.28), kids chorus = best take + a pitched double (takes differed too much for a word-aligned mix).
- Listen-check by numbers: every line 0.49–3.22 s, none silent (RMS checked for e4, r3, h1, x3). Total speech 39.5 s in a 49.5 s film.
- Cue sheet re-timed from the real durations (timing.py → timing.json); storyboard times above are the real ones.

| id | role | dur (s) |
|---|---|---|
| h1 | golu | 1.18 |
| m1 | mithu | 1.61 |
| g1 | golu | 2.21 |
| k1 | kids | 1.30 |
| v1 | golu | 1.90 |
| v2 | kids | 1.76 |
| v3 | golu | 1.95 |
| v4 | kids | 1.75 |
| b1 | bunny | 1.17 |
| g2 | golu | 2.06 |
| e1 | kids | 1.92 |
| e2 | kids | 1.74 |
| e3 | kids | 1.89 |
| e4 | kids | 1.96 |
| m2 | mithu | 3.22 |
| g3 | golu | 1.70 |
| r1 | golu | 0.83 |
| r2 | mithu | 1.25 |
| r3 | golu | 0.49 |
| r4 | mithu | 1.12 |
| r5 | golu | 0.61 |
| r6 | mithu | 1.48 |
| r7 | kids | 1.35 |
| x1 | golu | 1.28 |
| x2 | golu | 1.08 |
| x3 | kids | 0.69 |
