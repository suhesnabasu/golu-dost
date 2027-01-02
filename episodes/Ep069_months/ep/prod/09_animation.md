# Ep69 — Animation & build (Stage 9)
- Generator: w69/gen_episode.py (from src_Ep068 structure: golu_rig_ep20.py + helpers_part.py + mithu/bunny v2 sources; verandah from src_Ep064
  re-lit). Layers: back SVG (set) → HTML calendar → front SVG (Mithu, Golu, Bunny, speed lines, flying hat, confetti, sparkles) → HTML overlays
  (badge, word cards, recap grid). One paused GSAP timeline "main", 760 timeline statements, DUR 51.0 s.
- HyperFrames skills applied: character acting (anticipation/squash on Bunny's zoom and hops, offset ears/arms, idle breathing + blinks every 3.2 s,
  eyes on what matters — calendar, hat, Bunny), motion (arrivals on back/expo-outs, exits ~half as long, one flip = one tween), captions rules
  (bilingual cards, one group at a time, hard kills), sound (effects only on visible causes).
- Lip-sync: Golu and Bunny mouths toggled by lips.json levels with svgOrigin (never CSS transform-origin); Mithu jaw/head rig.
- `npx hyperframes@0.9.72 check`: **0 errors** (after: data-layout-allow-overlap on the page stack, darker month text colours for AA contrast,
  calendar raised out of the bottom safe zone). Remaining warnings reviewed: line_unread (speech-timed cards), svg container_overflow (full-bleed set),
  badge/nameplate safe-zone notes, benign overlapping idle tweens.
- Snapshots checked at 0, 1.0, 1.6, 2.6, 4.5, 8, 9.6, 12, 19, 20.5, 27, 29, 31.5, 35, 37.5, 40, 43, 48, 49.5, 50.9 s (+ full-size 2.2/3.2/29.2/46.9/47.5):
  fixed hat too small (×1.5), grid pill icons overlapping Hindi, bye card colliding with the fading grid.
