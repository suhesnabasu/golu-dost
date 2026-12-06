# Ep 22 — Animation & build
- gen_episode.py (from src_Ep021 helpers + Ep15 kitchen re-lit by day) + props22.py (NEW clock + Chunmun). HyperFrames 0.9.72, 1080×1920, 30 fps, scene group translate(0,−200).
- Chunmun rig: outer #mz moves ONLY by attr-transform tweens (translate/rotate/scale strings, path segments along the clock's left edge), inner #mzi = squash (svgOrigin 0 0), scurry wobble, sway, bob while riding Mithu. Hour hand #hHour rotates about the face centre (1 → 2 o'clock, spins back to 12 for the loop). Pendulum #pend ±12° on the beat about its pivot.
- Camera: #cam scale + x/y (origin 0 0): push 1.08 on "घड़ी", 1.1 on the hop/slide, 1.25 toward Mithu for the living hat, back to 1.0.
- Lip-sync: Golu pre-drawn mouth via lips.json (svgOrigin), kids mouth toggles on their lines, Mithu jaw/head bob.
- `hyperframes check`: 0 errors (warnings: overlapping tween notes, pendulum pivot drift = intended, loop card hold = intended). Snapshots: prod/qa/contact-sheet-1..4.jpg.
