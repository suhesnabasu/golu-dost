# Ep62 — Animation & build (Stage 9)
work/gen_episode.py (Ep58 lane code + golu_rig_ep20 + helpers_part + props62) → HyperFrames index.html, one GSAP timeline (~694 tween lines).
Polaroid = live <use> of the real character rigs inside a clip window, zoomed with nested attr transforms (#phs scale / #php focus) in 4 beat-steps.
Acting per types/character.md: anticipation/squash on the trumpet and the mitten landing, offset ears (L then R), blinks every 3.2 s staggered per character,
eyes follow the photo, holds after each reveal; Bunny taps → lean → stop → paw up → wait → two nods. Lip-sync for Golu/Bunny from lips.json with svgOrigin.
hyperframes check: 0 errors (warnings: loop-end lines under 2 s by design, single-file composition). Fixed during build: wTurn/wLook card overlap;
mitten sway swung around the world origin (moved to inner #mitsw); polaroid pop origin (svgOrigin 540 686).
Snapshots looked at: 0–55.45 s in 3 contact sheets + Golu / Bunny / Mithu / mitten crops.
