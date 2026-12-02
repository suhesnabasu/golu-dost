# Ep 17 — Voices (Stage 8)
- Fish Audio S2.1 Pro via the Drive drop-box: job `tts_job_Ep017_can_i_help.json` (public folder file 1u-yQr7C9aQ0OCCqCN48ZrBTI95r3p4Ct) → 26/26 takes OK on the first try (done.txt all "ok"), fetched read-only from the repo's tts branch. No Kokoro.
- Roles (fixed voices): golu, bunny, mithu, nar (= Oonie), kids (2 takes merged by fish_prep.py).
- atempo applied to keep lines ≤ ~2.8 s: g3 ×1.12, m2 ×1.10, k3 ×1.08, g6 ×1.08, m1 ×1.08.
- Durations (s): h1 1.95, m1 2.00, b1 0.73, b2 1.97, g1 1.34, g2 1.91, k1 2.84, n2 2.05, m2 2.32, g3 2.82, n3 1.73, k2 2.32, m3 1.66, g4 2.66, n4 1.62, n5 0.73, g5 1.88, g6 2.62, k3 2.79, m4 2.38, g7 1.23, k4 1.10. Every line 0.3–6 s, no silent file (RMS 0.12–0.17).
- Cue sheet re-timed from these durations by timing.py → timing.json (no overlaps, ≥0.15 s gaps); storyboard 06 uses the real times. Total 53.25 s (story Short; runbook allows 40–55 s).
