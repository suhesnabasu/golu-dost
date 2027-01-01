# Ep68 — Animation & build (Stage 9)
- Built with HyperFrames 0.9.72 from src_Ep068 gen_episode.py (Ep65 base: golu_rig_ep20, helpers_part, Mithu/Bunny v2 sources, lip-sync from
  audio envelopes). Acting per types/character.md: swish = anticipation → snap → settle; take on the surprise (double-take, trunk curl, ears);
  offset parts (left arm gestures, right arm holds the brush; ears offset 0.05 s); holds after each answer; blinks every 3.2 s offset per character;
  idle breathing on #g-body, head bob reduced to 4 px.
- Mechanisms: SVG saturate/component-transfer filters for the grey world (fgS/fgU/fgT/fgR), magic paint trails (pathLength dash tweens),
  swirl dots flying into the brush (attr transform arcs), answer cards with swatches, tell card with 3 ticking dots, recap pills, confetti, rainbow.
- Fixes during build: brush in the trunk tip lay across Golu's eye → moved to the right hand; arm −95 hid the brush behind his ear → −75;
  Bunny moved LEFT (the brush pointed at her face on the right); helpers_part.hut() overrode the new hut (renamed hut68); question cards overlapped
  the tell card (hyperframes check content_overlap) → question cards end as the tell card starts; "शाबाश, बनी!" overlapped the green card → the
  green card leaves first; rainbow faded before the loop; Mithu's hat scale moved to an inner attr-transform group.
- `hyperframes check`: 0 errors (warnings: tiny bunting digits are texture; the loop's hook card is intentionally short).
