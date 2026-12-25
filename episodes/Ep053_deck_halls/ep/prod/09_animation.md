# 09 Animation & build — Ep053
- gen_episode.py (from src_Ep051 living room; helpers_part.py + golu_rig_ep20.py + mithu_src.txt + bunny_v2.svg.txt) → ep/index.html; timing.py → timing.json; audio.py (seed 409 prog 2) → assets/song.mp3 + lips.json.
- Rig rules followed: lip-sync = opacity toggles + scaleY with svgOrigin (never CSS transform-origin); props moved by attr-transform tweens (fly()/bpose());
  pupils clamped (look/blook/mlook); no negative timeline positions; no camera push (Mithu top-left).
- Hand-written GSAP timeline, one composition, 581 tween lines. `hyperframes check`: 0 errors (warnings: g-head nod overlaps the head bob — same as Ep51; file size; safe-zone of the badge as in every episode).
- Snapshots: qa/s1.jpg, s2.jpg, sheetA.jpg, sheetB.jpg, talk.jpg. Fixes after the first look: sun moved to the left pane (it sat behind the tree star), Bunny's star scaled up (.5 → .85) and lifted, holly 1.25×.
- Render: `hyperframes@0.9.72 render -q delivery` → renders/ep53.mp4.
