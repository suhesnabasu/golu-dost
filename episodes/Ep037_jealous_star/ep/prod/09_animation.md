# 09 Animation & build — Ep37
- Built from src_Ep033 gen_episode.py (lane set, Golu Ep20 rig + scarf tail, Bunny v2, Mithu, Humpty) with a new build() (build37.py merged into gen_episode.py), new timing.py / audio.py.
- HyperFrames 0.9.72, one root composition, GSAP timeline (575 statements), 1080x1920 30 fps, 41.75 s. `hyperframes check`: 0 errors / 0 warnings.
- Acting per HyperFrames types/character.md: every mood change is a take (Bunny: look at crown → droop → cross → turn; Golu: notice lean → worried brows → nod → camera look); offset parts (ears/arms 0.05–0.08 s apart); blinks every 3.2 s; idle body breath on the beat; hold reactions; lip-sync by opacity toggles with svgOrigin (Golu #g-mouth, Bunny #b-mouth/#b-rest).
- No camera pushes (Mithu-on-roof rule); emphasis with #rgolu scale 1.05 at the viewer question.
- Snapshots at every shot change: prod/qa_snapshots (24 frames) + re-checks after the card/hat fix.
- Render: `hyperframes render -q delivery` (setsid, polled).
