# Ep 25 — Animation & build (Stage 9)
- gen_episode.py (Ep22 kitchen/clock/helpers + Ep21 Bunny v2/plate + oonie.py + NEW doily, lamp, shy rig) → HyperFrames 0.9.72, 1080×1920, 30 fps, world zoom 1.1.
- Chunmun hides INSIDE the hole with a clipPath (clipMz) that removes only the column below the plinth line at the hole (x 750–910), so he can stand anywhere else.
- Camera helper clamps x/y so a push never reveals an empty edge (Ep25 first snapshots showed blank wall at 23 s / 29 s / 42 s).
- Doily return path goes around Golu via a waypoint (first draft flew across Golu's eye).
- Chunmun's way home = an arc over Bunny (first draft walked through her).
- `hyperframes check`: 0 errors (warnings: tiny overlapping ear/squash tweens, file size, safe-zone note for the clock numeral "3" — not a face).
- Render: foreground `hyperframes render -q delivery` (≈6 min); audio remuxed with assets/song.mp3 → −14.5 LUFS.
