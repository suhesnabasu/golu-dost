# Ep48 — Stage 9 Animation & build
- Built with gen_episode.py (this folder) from the Ep37 lane code + Ep46 helpers (clamped look()/blook()/mlook()), golu_rig_ep20.py, bunny_v2, mithu_src, props22.mouse() (Chunmun) and the Ep44 Mummy arm.
- NEW: lane_fence() (low teal gate + picket fence + lane strip), leaf_svg() tumbling leaf + breeze, card_svg() (Ep44 drawing as welcome card),
  bundle_back()/bundle_front() open cloth पोटली sandwich with #mzy (Chunmun y), mittens_svg() mitten-string (Mithu's hat #41 via #m-hat),
  bzoom() Bunny's crate↔gate zooms (attr transform + squash + speed streaks), bulb glows #bg0–4 + HTML number badges #n0–4.
- Character acting per types/character.md: takes on every mood change (slump: ears droop L/R offset, sad mouth + brows, squash; recovery with back.out),
  offset arms/ears, blinks every 3.2 s, idle breathing/head bob on the 0.5 s beat grid, holds after reactions; lip-sync by opacity-swapped mouths with svgOrigin.
- `npx hyperframes@0.9.72 check`: 0 errors (warning: the loop card "आ गया?" is on screen only 0.45 s at the end — intended, it continues into frame 1).
- Render: `npx hyperframes@0.9.72 render -q delivery` (v2 after QA fixes) → audio replaced by assets/song.mp3 (−14.6 LUFS) → brand.py (BADGE_Y=.905).
