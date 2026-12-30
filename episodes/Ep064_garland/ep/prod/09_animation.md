# Ep64 — Animation & build (Stage 9)
- HyperFrames 0.9.72 project `ep/`, composition built by gen_episode.py from timing.json + lips.json; `hyperframes check` passed (0 errors).
- COMPUTED MOTION: golu(t) / bunny(t) / mithu(t) / shape(t) are pure Python functions of time written as per-frame tl.set at 30 fps (4 ms early; frame 0 = gsap.set). The garland ends are evaluated from the SAME functions (trunk tip from x/lift/trunk angle/lean; Bunny's paw from her arm angle; Mithu's beak), so ends never slip off the trunk/paw/beak. Only changed values are written.
- Garland: span(A,B,L) = parabola-sag solved by bisection to the garland length, clamped to the floor line; hang3(A,M,B) for the lifted middle; DRAPE = Golu-local wig points; blends between phases.
- Layering: #gback behind Golu (all hook/hold beats: the garland passes behind him, a red-gold knot sits on the trunk tip while he holds an end), #gfront in front only while the middle is lifted and draped.
- Acting: anticipation/settle on every hook (tiptoe ease), squash on landings (#gsq, #bsq), offset ear flicks, clamped pupils, blinks every ~3.1 s (paused during the take and the laugh), worry brows for slip/strain.
