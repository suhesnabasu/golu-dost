# Ep47 — Animation & build (Stage 9)
- gen_episode.py (from the Ep46 build): v2 cast rigs (golu_rig_ep20 + mithu_src + bunny_v2), helpers_part.py (cards, fly(), look clamps), NEW meadow()/awning()/poles()/counter()/tinbox()/basket/pumpkins/oranges.
- Every prop moves by ATTR transform tweens on inner wrappers (no scale+transformOrigin on SVG props); lid = attr rotate about its hinge.
- Lip-sync: Golu #g-mouth/#g-rest and Bunny #b-mouth/#b-rest from the Fish envelopes (lips.json), set times 4 ms early.
- Pupils always through clamped look()/blook()/mlook().
- `hyperframes check`: 0 errors; 2 warnings = the final title card is on screen 0.55 s (intended: it is the loop back to frame 1).
- Snapshots checked at every shot change (lid open position fixed from 105° (stood over Golu's ear) to 172° (lies flat to the right)).
