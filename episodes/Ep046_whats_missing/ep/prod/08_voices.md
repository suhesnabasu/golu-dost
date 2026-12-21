# Ep46 — Voices (Stage 8)
Fish Audio S2.1 Pro via the Drive drop-box: job tts_job_Ep046_whats_missing.json (31 takes: 16 single + 7 kids lines × 2 voices) → all 31 "ok"
in ~1 min, first try. No Kokoro. Roles/voices fixed per voices_fish.py (golu, bunny, mithu, kids).
k1 ("What's missing?") was recorded but cut for length (the title card already shows the English).
Post-processing: fish_prep.py → tight.py (inner pauses > 0.16 s → 0.13 s; tempo g2 1.1, r1 1.15, g6 1.1, g3 1.06, m1 1.1, g5 1.08, g8 1.1,
g1 1.08, g4/g7/g9 1.06) → kids.py word-by-word alignment of the two kids' takes (k2, k3, k3e, k4, r2; k4e and k5 kept as plain mix — no clean word gaps).
Speech 59.0 s raw → 47.2 s. Word onsets for item names and counts read from the silence runs of each take (timing.py ON) and re-timed into the
cue sheet; every line 0.5–5.3 s, none silent. Durations (s): g1 2.09 · g2 3.68 · k2 1.92 · g3 2.51 · g4 1.77 · k3 .91 · k3e 1.75 · m1 2.42 ·
g5 2.19 · b1 1.54 · g6 3.84 · g7 1.68 · k4 1.41 · k4e 1.57 · b2 .51 · g8 2.59 · r1 5.28 · r2 2.06 · m2 1.48 · g9 2.28 · g10 1.30 · k5 1.33.
