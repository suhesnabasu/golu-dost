# 09 Animation & build — Ep049
- Project: hyperframes@0.9.72 portrait 1080×1920, 30 fps, DUR 49.5 s; gen_episode.py writes index.html (one paused GSAP timeline "main", ~5.4k entries).
- Base: Ep41 ride rig (scrolling tiles ×3 copies, computed per-frame attr transforms via fr(), seated cast in one #sled group with bob()) re-dressed for
  SNOW, plus Ep45/h_tl.py helpers (card, look/blook/mlook clamps, fly, sparkle, lipsync) and golu_rig_ep20 (Ep20 clothes shown from frame 1).
- Scroll speeds: mountains ×.12, snow bank ×.5, front snow ×1.2, start pine ×2.6 + fade (QA fix). speed(t): 0 → 170 px/s at "go" → +380 in the English chorus
  → back → 0 by the viewer question; X resets to 0 under the snow-flurry wipe so the last frame = frame 1.
- Acting: snow plop = squash + ears out + trunk up (take), head shake ×5 throws the lump (arc to Mithu), Mithu squash on landing, hat wobble while he talks;
  mittens squeeze on "पकड़ो"; Bunny foot-tap hops → reach → STOP → ask → two nods → reach the knob → rope pull computed per frame (knob path) → bell swing
  −18/+14/−8/0 + ring burst; worry brows + stretch on "one-horse"; laugh with trunk curl + two hops. Blinks offset (Golu/Bunny/Mithu never in unison),
  ear flaps every ~3 s, head bob on the beat.
- Bug found & fixed: snowfall tweens placed at NEGATIVE timeline positions shifted the whole GSAP timeline (frame 0 showed the 8 s state) → each flake now
  starts with a partial first fall at t=0, then repeats.
- `hyperframes check`: 0 errors. Snapshots at every shot change: qa/sheetA–D.jpg, qa/talk.jpg, after QA fixes qa/fix1.jpg, qa/fix2.jpg.
- Branding after QA: brand.py → _yt / _meta (watermark + badge), see 10_qa.md / state history.
