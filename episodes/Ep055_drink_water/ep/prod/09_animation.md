# Ep055 — animation & build (Stage 9)
- Code: w55/gen_episode.py (packed in src) built on the Ep46 courtyard + Ep46 helpers_part/golu_rig_ep20; timing.py → timing.json from real Fish durations; audio.py → assets/song.mp3 + lips.json.
- All glass motion = attr-transform tweens in world space (tfr), never transform-origin; water level = opacity of the surface ellipse; Bunny sits via an attr-transform wrapper #bsit; hat swap = opacity swap between the flying glass and #m-hat at landing.
- Build fixes from snapshots: Mithu cut by the left edge → pole + Mithu to x 185; stand lowered twice (glass A sat in front of Bunny's face when she moved) → shelves 1580/1440, Bunny no longer slides sideways, she hops to the tap; Bunny scale .52 → .6; hiccup bubbles moved left (were cut at the right edge); Bunny's raised arm 155° hid behind her head → 122°; Bunny's held glass lowered below her mouth.
- `hyperframes check`: 0 errors, 0 warnings.
