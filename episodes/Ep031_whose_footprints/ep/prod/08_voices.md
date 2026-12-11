# Ep31 — Stage 8 VOICES
- Fish Audio S2.1 Pro via the Drive drop-box (job tts_job_Ep031_whose_footprints.json, public folder, Drive id 1U5usr3lgY1LQURd_BFU5mWSLtW3x8xqy); done.txt arrived within ~3 min; ALL 30 clips OK first try (kids lines = 2 takes merged by fish_prep.py). No Kokoro.
- Roles fixed per voices_fish.py: golu = Girl-kid voice (cheerful), mithu = same voice squeaky, bunny = "indian girl" (giggly), kids = 2-take chorus.
- Raw total 53.6 s → fit_lines.py (inner pauses > 0.2 s trimmed, atempo 1.25 for > 3 s, 1.18 for > 2.2 s, 1.1 for > 1.5 s) → 40.7 s. Fact line f1 ("जाल वाले पैर… तैरने के लिए!") was dropped to keep the Short under 50 s.
- Real durations (s): {"h1": 1.878, "h2": 1.512, "c1": 2.594, "a1": 1.344, "k1": 0.575, "f1": 2.09, "c2": 2.669, "k2": 1.677, "a2": 1.808, "m2": 1.783, "c3": 3.433, "b1": 0.66, "b2": 0.432, "k3": 0.817, "g2": 1.673, "c4": 2.183, "k4": 1.967, "g3": 1.214, "l1": 2.363, "l2": 1.834, "r1": 1.545, "r2": 1.933, "e1": 1.281, "e2": 1.464}
- Cue sheet re-timed from the real durations by timing.py (no overlaps, ≥0.12 s gaps); DUR = 49.25 s.
