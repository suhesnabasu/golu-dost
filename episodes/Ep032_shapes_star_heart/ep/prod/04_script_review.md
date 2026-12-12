# Ep32 script review (Stage 4): गोलू के आकार #2, तारा · दिल · आयत / Star · Heart · Rectangle

**Verdict: PASS WITH FIXES.** No dialogue line needs re-recording. The recorded Fish takes can all be kept. Every fix below is in the visuals, on-screen text, SFX or timing, except item 1, which is a scheduling question and leaves the script unchanged.

## What already works
- **Age fit (2–8):** three shapes, short exclamations, a comic mishap, a viewer question and a recap. Nothing in it is scary.
- **Hindi:** every line is simple, natural and correctly spelled. This includes अरे! तारा मेरी नाक पर! · देखो… पाँच नोकें! · ये है तारा! · और ये… प्यार वाला आकार! · तुम बताओ! · दिल… धक-धक! · और ये लम्बा वाला? · मेरी बारी? · आयत… जैसे खिड़की! · शाबाश, बनी! · कल फिर मिलेंगे! The English lines are natural too.
- **Bilingual counts:** each word is said at least 3 times. तारा ×4, Star ×4, दिल ×3, Heart ×4, आयत ×3, Rectangle ×4. Hindi comes before English for each shape, and the kids' chorus says the English (s3, d2, k3, rk).
- **Retention:** the comic surprise (the star lands on Golu's trunk) and the question card both come in the first 0.4 s. No gap between beats is longer than about 2 s. There is a 1.0 s viewer pause with a card, 2 ticks and a music dip. The recap uses pills, the loop is planned, and the length is about 35 s.
- **Characters:**
  - Mithu repeats every line twice (h2, s2, m1, d3, m2, e2).
  - Bunny says "मेरी बारी?", waits for two nods, gets it right and hears "शाबाश, बनी!". This matches Ep13 and Ep31.
  - Golu is kind and curious and praises Bunny.
  - The trunk-is-my-nose gag matches Ep26 ("फूल मेरी नाक पर!").
- **Continuity:** a paper HEART is a NEW hat. The bible list runs to #24 (bell). The only earlier stars are hat #9 and the brinjal calyx #23, and Ep21's hearts were props, not hats. So the heart as hat #25 is correct. The heart is bowed back to the garland for the loop, which keeps the "gives it back" habit.
- **Copyright and safety:** no brands, original props, the paper is light, nobody is hurt, and the breeze or a slipping knot moves things rather than anyone pulling them.

## Fixes

1. **MUST-FIX: Scheduling (not a script fix).** Sunday 13 Dec 11:00 is a RHYME slot. RUNBOOK GROWTH RULES §4 says the Mon/Wed/Fri/Sun MORNING Short is a traditional public-domain rhyme. The brief's reasoning ("stale Sat 12 Dec → not a rhyme day … → next day") picks the type for Saturday but posts on Sunday. Before publishing, either:
   - put this learning Short in a non-rhyme morning slot (Tue 15 Dec 11:00 is the next one), and make a rhyme for Sun 13 Dec, or
   - record an explicit, reasoned exception in the state file and the run log (Ep30 on Friday was the last rhyme).

   Leave the script as it is.

2. **MUST-FIX: Lesson accuracy, the window.** The Ep24 courtyard window is almost SQUARE (`win()`: frame 184×190, glass 160×166). Its cross bars split it into four small squares. With that window, "आयत… जैसे खिड़की!" teaches the wrong shape, right after kids learned the square in Shapes #1. Redraw the window Golu points at (or both) as a clearly tall rectangle, about 150 wide × 250 tall (ratio about 1:1.7). Use one vertical glazing bar or none, and no cross that makes squares. The glowing outline should trace the frame only.

3. **MUST-FIX: Lesson accuracy, the rectangle prop and the side flash.**
   - Draw the green paper RECTANGLE at about 2:1 so it can never read as a square.
   - In the "long side / short side" flash (f1, 24.0–25.4 s), light BOTH long sides together in one colour, then BOTH short sides together in a second colour. Add small on-screen labels "लम्बी · long" and "छोटी · short". This shows the real rule: 4 sides, the opposite sides are equal, 2 long and 2 short.
   - Use the same treatment on the window outline.

4. **MUST-FIX: Lesson accuracy, the star.** The paper star must have exactly 5 points. Put the number pops 1–5 on the tips in order, clockwise from the top, one per about 0.3 s during s1 (3.4–5.0 s). Show them as Hindi and English digits ("१ · 1" … or the .nb badge style), so the "पाँच नोकें / Five points" card matches what kids just counted.

5. **MUST-FIX: Rendering, the glyphs in the cards.** The script's on-screen text uses ⭐, ❤ and ▭. Baloo 2 has no such glyphs (Ep28: "the fonts have no arrow glyphs"), so they would render as empty boxes or fall back to a random emoji font. Draw the three shape icons as inline SVG in the shapes' own colours (yellow star, pink-red heart, green rectangle) in the word cards and the recap pills. Follow Ep30: no coloured dot above the Devanagari.

6. **MUST-FIX: Loop (ALGORITHM 1b).** The last 0.5 s must match frame 1: the same Golu pose, the same trunk angle and the same camera.
   - Frame 1 says "Golu ties the garland", but the end says "Golu looks up at the star". Pick ONE pose for both, for example Golu just under the garland, looking up with his trunk raised.
   - At the end the heart must be back on the garland, Mithu hat-less, the star mid-slip and the card "ये कौन सा आकार? / Which shape?" fading back in, all matching frame 1.
   - No fade to black.

7. **NICE-TO-HAVE: Trunk-tip rule (Ep26).** When the star sits on the trunk tip (h1) and when the trunk lifts it (s1), keep the trunk at −40° or above. Put the star on the OUTSIDE of the tip, as with #g-tipflower, so it never covers Golu's right eye. Lift the big floating star to the centre above the faces.

8. **NICE-TO-HAVE: Hindi-first in the hook.** Mithu says "Shapes! Shapes!" (h2, 2.0 s) before आकार is spoken anywhere. Show the Hindi row of the card ("ये कौन सा आकार?") alone by 0.5 s, and add "Which shape?" under it only on Mithu's line. That way Hindi still comes first on screen.

9. **NICE-TO-HAVE: Card translation mismatch.** The r1 card reads "ये कौन सा? / And this one?". The Hindi means "which one is this?". Change it to "और ये? / And this one?" to match Golu's line, or to "ये कौन सा? / Which one?".

10. **NICE-TO-HAVE: Hook SFX.** The brief says paper is light and soft, but the hook uses a hard "ठक!". Use a soft paper "टप! · Tap!" sound word with a papery flutter, plus the comic boing. The surprise stays without suggesting a hard hit.

11. **NICE-TO-HAVE: Bunny's speed during the wait.** While she waits (19.2–20.8 s), show her fast nature held in: a quick foot-tap, ear twitches and her paw still up. Then she hops on "शाबाश, बनी!". This makes the patience visible.

12. **NICE-TO-HAVE: Heart beat.** On "दिल… धक-धक!" (d4), make the heart hat pulse exactly twice, in sync with "धक" and "धक". Golu's mitten should go on his own chest, not touch Mithu. Keep the pulse a gentle scale (attr-transform, Ep27 GSAP rule), not a shake.

13. **NICE-TO-HAVE: Layout and continuity checks.**
    - Keep Chintu's face and the Bunny-stool face left of x≈900, away from the Shorts buttons (Ep12/24 QA).
    - Keep Mithu's heart hat at least 30 px on screen and its flight path below the word cards (Ep29 QA).
    - Golu keeps the Ep26 scarf tail AND the yellow knot (Ep25 must-fix).
    - Hold the rangoli circle on screen during the recap as the quiet nod to Shapes #1.

14. **NICE-TO-HAVE: Bible update after the episode.** Add hat #25 = the paper HEART to the hat list. Add the new props (paper बंदनवार garland: star, heart, rectangle; the redrawn rectangular windows). Close the Ep7 thread "Shapes #2: Star, Heart, Rectangle".
