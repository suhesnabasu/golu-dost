# Ep26 — Stage 9 Animation & build
- Built with gen_episode.py (Ep23 build helpers re-used: rig, word cards, cam with clamp, fly() attr-transform flights, lipsync from lips.json via svgOrigin "-62 -314").
- `hyperframes@0.9.72 check`: 0 errors (warnings: line_unread on the loop card "वाह, फूल!" at DUR−0.45 — intentional loop frame; "चलो फिर से!" 0.97 s — followed by the recap pills).
- Fixes during build after the first contact sheet: (1) world zoom 1.22→1.3 + layout shift (cast bigger, less empty sky); (2) the trunk-tip bloom covered Golu's right eye at trunk −62/−74° → moved to trunk-local (40,−238), r 32, trunk ≥ −40°;
  (3) scarf hidden by head/sweater → added a scarf tail; (4) marigold bush moved IN FRONT of Golu (was hidden behind his ear); (5) question push-in let Bunny's face sit in the Shorts-button zone → push 1.25 anchored left so she leaves frame.
- Snapshots at every shot change in .hyperframes/artifacts/snapshots (copied to prod/qa/).
