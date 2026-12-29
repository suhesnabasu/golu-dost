# Ep61 — QA review (Stage 10)

**Verdict: FAIL.** There are 2 must-fixes. Both are small layout fixes and nothing needs re-voicing. Everything else is release quality.

**What passed:**
- **Characters:** Golu stays on-model throughout: green sweater, orange scarf with the yellow knot, eyes and mouth on the face, arms attached. Bunny and Mithu are consistent too. Mithu wears the crown from about 1.1 s.
- **Hindi text:** renders cleanly on every card and on the carriage plates. Matras such as ँ, ़, ृ and ु are intact, and there are no boxes.
- **Days and carriages:** every day card matches the carriage that arrives or bounces (tiles 11–18, 23–29, 39–52). Carriages come in from the right.
- **Recap:** runs in pairs, as the storyboard asks.
- **Loop:** f_57.6 matches f_0.0 (crown on the chimney, empty shelf, same pose).
- **Shorts UI area:** nothing important sits in the right 120 px (only the decor calendar).
- **Audio:** −14.5 LUFS integrated and −1.2 dBTP are within spec.

## MUST-FIX
1. **The wide cards cover Mithu's crown and head top (30.5–38 s).** Affected cards: "शुक्रवार को नया साल!" (f_31.6, tiles 31–32), "नया साल मुबारक!" (f_33.0) and "मैं इंतज़ार करूँगी!" (f_36.5, tiles 35–37). At 31.6 s the crown is almost hidden behind the card. Fix by capping card width at about 380 px from centre, or by keeping the left edge at x ≥ 150 (1080 scale) with a smaller font.
2. **The gold star flag floats free of the Friday carriage (31–56 s).** It sits about 80 px (1080 scale) above the purple carriage with the stick not reaching the roof, and it touches the right end of the badge pill (f_33.0, f_36.5, tiles 32–55). Fix by seating the flag on the carriage roof, below the badge.

## NITS
1. **Frame-1 hook is weak.** f_0.0 has no words. The "पूँ! / Toot!" burst at 0.3–0.6 s is small (about 50 px text at 1080) and overlaps the badge, as does the steam puff (f_0.6). Make it about 2× bigger and lower it to around y 420.
2. **Ugly crossfades.** Two cards are on screen together for about 0.3 s, which reads as garbled text: "शुक्रवार को नया साल!" → "नया साल मुबारक!" (around 32.3 s, tile 32) and "मैं इंतज़ार करूँगी!" → "शाबाश!" (around 38 s). Fade out first, then fade in.
3. **"मेरी बारी?" card drops out too early.** It disappears around 20.8 s, leaving 21–23 s with no card while Golu says "हाँ, बनी! बोलो!" (f_21.5, tiles 21–22). Hold the card until 23.0 s as the storyboard says.
4. **Feet in the bottom zone.** Golu's and Bunny's feet sit at about y 1600–1650, just inside the bottom 350 px. Only the feet and rug are affected, which is acceptable.
5. **Not checked: Mithu's beak.** The vet crops don't cover Mithu, so I couldn't confirm his beak moves on "Friday! Friday!" and "I will wait!". Spot-check it.
