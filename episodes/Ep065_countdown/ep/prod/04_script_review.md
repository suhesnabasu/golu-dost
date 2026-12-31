# Ep65 — Script review (Stage 4) · उल्टी गिनती 10 से 1 / New Year Countdown
Checked: 02_brief, 03_script, lines.json (36 lines), RUNBOOK fixed facts / 1b / copyright / make-episode 1–2, BIBLE cast+rules, Ep51/59/61/63.
Already right: number spellings (दस नौ आठ सात छह पाँच चार तीन दो एक, छह not छः) · "उल्टी गिनती" is the natural, searched word for a countdown · g2 "नया साल आज रात आएगा!" and g7 are grammatical · Hindi-first pairs on one-word takes (Ep51/61 device) · Bunny's "मेरी बारी? मैं बोलूँ?" + 0.6 s wait + two nods · Mithu doubles · hat #58 is the next number · no fireworks, crackers or flames, paper confetti, soft trumpet instead of bangs · no known song · "See you next year!" → "एक! नया साल!" is a funny loop seam.

1. **MUST — Frame 1 must show Golu's face as well (RUNBOOK 1b).** b0 only shows Bunny mid-zoom. Stage: Golu at his Ep59 spot (420/1760), face visible, mid "startled hop" pose. Bunny streaks in at floor level in front of him. The card "एक! नया साल! / One! New Year!" is fully up at frame 0, not when the voice starts.
2. **MUST — The pinwheel hat must not look like a halo or chakra.** A flat disc spinning face-on above a head is the "flat ring above the head" QA must-fix from Ep51. Mount it TILTED on the side of Mithu's crown (about rotate(−25), stick visible, coloured petals, no gold disc, like Ep59's tilted headband). Spin only on m1 and m2.
3. **MUST — Path of the pinwheel and Bunny's zoom.** Bunny comes in from the right, Mithu is on the left, so the pinwheel must not cross Golu's face. Send it on a high arc ABOVE Golu's head, or up the left edge (Ep51 rule). Bunny zooms along the roof floor only, never along or near the parapet.
4. **MUST — Balloons stay tied and visible, never released.** Brief: "3 balloons float up from behind the parapet". Tie them on short ribbons to the water-tank stand so they rise into view, bob and sink back for the loop. Nobody reaches behind or over the parapet. Strings stay low and away from mouths. A released balloon floating into the sky is a littering message kids copy.
5. **MUST — Fix the on-screen column for the counting lines (bulbs and cards).** Today every e-line repeats "bulb N lights on the Hindi word", and bh3/bh2/bh1 say only "big N (Bunny's voice)". Use:
   - h10…h4 and bh3/bh2/bh1: "big N · हिंदी / English (e.g. 3 · तीन / Three); bulb lights on this word"
   - e10…e1: "same card stays, English line pulses; no new bulb"
   Without this the animator may light 20 bulbs, or show no English on Bunny's numbers (breaks the bilingual on-screen rule).
6. **MUST — g5 has no on-screen text, and "आख़िरी तीन" on its own is clipped.** Replace g5 with `हाँ, बनी! आख़िरी तीन — तुम्हारे!` and on-screen `आख़िरी तीन — तुम्हारे! / The last three are yours!`. "The best part is yours" is what pays off her waiting.
7. **MUST — Length must be ≤ 35 s once the Fish takes exist.** My estimate is 22 s of sentences + 20 one-word takes × 0.55 s ≈ 33–37 s, so it is borderline. If it runs over, cut in this order:
   - (a) g4 → `दस से एक! चलो!`. Right now "उल्टी गिनती" is said twice in a row in g3/g4. It is still said ×2 (g3, g7) plus Countdown ×1 and 3 cards.
   - (b) drop m2.
   - (c) drop k1. Its card "नया साल / New Year" stays.
   Never cut a number take or shrink the 0.5 s grid.
8. **SHOULD — Move Bunny's ask BEFORE the countdown.** Today b1 + g5 (about 3.5 s) sit between "चार/Four" and "तीन". That breaks the countdown's rhythm right before its climax, and a countdown must not stop. New order: g4 → b1 → g5 → h10…e4 (Bunny visibly waits: paws together, ears quivering, one held foot-tap) → bh3…e1. The patience payoff stays the same: she waits through 10–4 and gets the best part. The bulbs/number run then gives a new beat every 0.5 s straight through to the celebration.
9. **SHOULD — g3 TTS.** The ellipsis "…" gives Fish a long, breathy pause or a trailing sound. Use `पहले, उल्टी गिनती!`
10. **SHOULD — g7: say "with family", add an English on-screen line, don't encourage staying up alone.** Replace with `आज रात सबके साथ — उल्टी गिनती!`, on-screen `आज रात सबके साथ — उल्टी गिनती! / Count down with your family tonight!`. It is also shorter (saves about 0.3 s).
11. **SHOULD — TTS listen-checks on one-word Hindi takes.** Fish sometimes reads very short Devanagari words in the wrong language or with odd vowels. Check:
    - छह: must sound "chheh", not "chha-ha". If it is wrong, use TTS text `छे!` and keep छह on screen.
    - नौ: must not sound like English "now".
    - दो: must be "do" with a short o, not English "doo".
    - Bunny's एक in b0 and bh1: should sound the same, so the loop seam matches.
    - आख़िरी: if the nukta gives a harsh "kh", use `आखिरी` (TTS text only).
12. **SHOULD — Praise after Bunny's numbers (on screen only, no new line).** On e1 add a small "शाबाश, बनी! / Well done, Bunny!" pill next to her (as in Ep63), so the patience payoff is named.
13. **SHOULD — Make the loop end-state match frame 1 exactly.** Last 0.5 s:
    - all 10 bulbs dark
    - balloons back out of view
    - no confetti left in the air (frame 1's confetti comes only from Bunny's paw)
    - pinwheel back in Bunny's paw
    - Mithu without a hat
    - Golu in the frame-1 hop pose
    Diff frame 0 against the last frame (Ep64 QA lesson).
14. **SHOULD — Title ≤ 60 characters (RUNBOOK 1b).** The brief's title is about 80. Use `उल्टी गिनती 10 से 1 🎈 New Year Countdown | Golu #shorts`. Put the series name in the badge and description.
15. **SHOULD — Music and SFX.** Under g6/k3, no Auld Lang Syne melody and no "Happy New Year" jingle quote, only the music_gm theme motif. Keep the trumpet "पूँ-पूँ" soft, with no boom or bang SFX at "एक!".
16. **SHOULD — Optional callback, if there is room.** On the g2 card, add a tiny purple "शुक्रवार / Friday" tag (Ep61 colour #7e3fe0) for the Ep61 thread. No extra spoken line.
