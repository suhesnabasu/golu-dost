# Ep66 — Animation & build (Stage 9)
- b/gen_episode.py (from src_Ep052 bedroom + Ep66 props) → ep/index.html; one paused GSAP timeline "main" (595 tweens), 43.2 s; b/timing.py (real Fish durations), b/audio.py (music_gm seed 619 prog 1, synth boing/breath/tap, bundled SFX; −14.3 LUFS).
- Acting (types/character.md): Bunny hops = rise power2.out / fall power2.in + landing squash (#bsq) + ears offset L/R; breathing takes on Golu (#gbr 1.06) and Bunny (#bbr 1.08, +0.1 s offset) with ears lifting/settling; yawn → closed-arc sleep eyes (NEW #g-sleep); blinks every ~3.1 s, paused while asleep; pupils clamped (gl/bl/ml).
- Computed motion: the pennant (Mithu's hat #59) flight on an arc RIGHT of and above Mithu's head, written per frame at 30 fps (frames()).
- Rules followed: frame-1 states via gsap.set, svgOrigin for Golu/Bunny parts, no negative scale under f3d, locked camera (Mithu top-right), cards top 384 px.
- Fixes during the build: 'ऽ' rendered as "S" in Baloo 2 → cards "सूँ…" / "फूँ… फूँ…"; Bunny scale .5 → .58; hat scale .62 → .95; Z z moved off Bunny's ears; pennant numerals dark (contrast check).
- `hyperframes@0.9.72 check`: 0 errors (warnings only).
