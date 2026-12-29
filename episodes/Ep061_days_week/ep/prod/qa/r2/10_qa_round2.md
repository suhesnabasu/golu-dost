# Ep61 — QA review (Stage 10), Round 2

*Round 1: FAIL. Two must-fixes: wide cards covered Mithu's crown (30.5–38 s), and the Friday star floated above its carriage. There were also 5 nits.*

**Round 2 verdict: FAIL.** One must-fix is left, and it is a one-line placement fix.

**Fixed and verified:**
- **Cards vs Mithu:** cards now clear Mithu's crown (f_31.6, f_33.0, f_36.5, vet_mithu_02).
- **Star flag:** sits on the शुक्र roof from 32.4 s to 56 s (f_32.4, f_38.3).
- **Card hand-offs:** each card leaves before the next arrives, with no garbled overlap (tiles 32, 38).
- **"मेरी बारी?":** held through Golu's "हाँ, बनी! बोलो!" (f_21.5, tiles 20–22).

**Rest of the round-1 checklist, re-checked:**
- Characters on-model, faces intact, arms attached.
- Day cards match their carriages.
- Recap runs in pairs.
- Loop holds: f_57.6 matches f_0.0.
- Nothing important in the right 120 px.
- Audio within spec.

## MUST-FIX
1. **The frame-1 hook word is cut off.** The bigger Toot burst at 0.3–1.5 s (f_0.6, tiles 0–1) now runs up into the badge pill, and the pill is drawn on top. The badge hides the burst's upper spikes and the chandrabindu, and clips the top bar of प. On screen the hook reads "पू!" instead of "पूँ!". Fix by putting the burst's top edge at y ≥ 345 (1080 scale), meaning its centre at about y 450 or lower, or by moving it right of the badge. Also draw it above the badge.

## NITS
1. **Mithu's beak is hard to see.** His beak and head motion on "Friday! Friday!" (about 25 s) and "I will wait!" (about 37 s) is barely visible at phone size (vet_mithu_02, rows 2 and 5). A bigger beak open or a head bob per word would help.
2. **The steam puff still clips the badge's left end.** This happens at about 0.6 s (f_0.6).
3. **Feet in the bottom zone.** Golu's and Bunny's feet sit at about y 1600–1650, inside the bottom 350 px. This is acceptable.
