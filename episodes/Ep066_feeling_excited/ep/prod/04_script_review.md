# Ep66 — Script review (Stage 4) · reviewer verdict: APPROVE WITH FIXES
Strong points: hook at 0.1 s with a card plus a comic surprise (the pennant lands on Mithu) before 3 s. Nobody says "calm down"; Golu says "उत्साहित होना ठीक है". Hindi gender agreement is right everywhere (नींद आएगी, बुझाऊँ). Mithu repeats twice and only after the Hindi. Bunny's arc keeps "मेरी बारी?". No flames, no clock, no midnight, nothing copied. Length is 45 s.

1. **MUST — the loop must match frame 1 exactly.** Frame 1 has Golu awake, the lamp ON and 5 pennants on the bunting (one still shaking loose). Add to the g10 action: "Mithu bows the pennant back onto the bunting, then tucks his head." Add to the k5 action: "Golu's eyes open too, a sleepy smile at Bunny; lamp clicks on; fairy lights back to full." Diff frame 0 against the last frame.
2. **MUST — let the viewer breathe WITH Golu, not after him.** Right now "तुम भी करो!" comes after the breath and leaves a 1.6 s circle, which is too short for one breath. Move g7 to straight after k3 and show the circle during g5 and g6 (it grows on the inhale and shrinks on the exhale). New order and times:
   - g7 20.9 "तुम भी करो!" · g5 21.9 "फूल सूँघो…" (inhale ≈2 s) · g6 24.4 "अब धीरे से… फूँ…" (exhale ≈2 s) · b3 27.4 "आह… अब अच्छा लगा!"
   - This also keeps the brief's "breathe together (viewer joins)".
3. **MUST — make the breath sounds safe for TTS.** On screen keep "सूँऽऽ" and "फूँऽऽ…". In the Fish LINES, never send "ऽ": it is skipped or read as a stray "s/a". Use:
   - g5 TTS: `फूल सूँघो… [breathes in slowly through the nose]`
   - g6 TTS: `अब धीरे से… फूँ… [breathes out slowly]`
   - If Fish speaks the tags aloud, fall back to `फूल सूँघो… सूँ…` and `अब धीरे से… फूँ…`, add a soft synthesized inhale/exhale SFX underneath, and stretch the vowel in audio.py (time-stretch), not in the text.
4. **MUST — g9 is too long (about 2.8 s) and a little untrue.** The New Year really starts at midnight, not "in the morning". Replace it with a shorter line that is true for kids:
   - g9: `सुबह उठेंगे — तो नया साल!` (about 1.9 s) · card: `सुबह उठेंगे — नया साल! / When we wake up — New Year!`
   - k4: `When we wake up — New Year!`
5. **MUST — Bunny must visibly turn off the lamp herself (the payoff of her patience arc).** Today the "lamp off" sits on g9, Golu's line. Put it in a new action after g8: "Bunny taps the lamp switch with one paw (click) → big lamp off, fairy lights soften." Fix the timing too:
   - b4 needs ≥0.6 s of foot taps before it, and g8 needs ≥0.6 s of Bunny waiting for the two nods. Today b3 ends at about 31.0 with b4 at 31.2, and b4 ends at about 33.4 with g8 at 33.6.
   - After fix 2, use: taps 29.0 · b4 29.6 · two nods 31.8 · g8 32.4 · lamp tap 33.8 · g9 34.6 · k4 36.7 · g10 38.8 · k5 40.0 · loop tag 41.2–43.5. Total is about 43.5 s, inside the brief's 40–48 s.
6. **SHOULD — name the feeling as a question, like the series pattern** (Ep37 "क्या तुम्हें जलन हो रही है?", Ep40 "तुम निराश हो?"):
   - g2: `बनी… तुम उत्साहित हो ना?` then a new b-line `हाँ!` (one happy bounce, 0.5 s), then k1 / m2 as written.
7. **SHOULD — Golu shares the feeling** (no new line needed). In the g3 action, add "his trunk curls with a tiny excited wiggle (his own excited gag)". This shows excitement is a good feeling everyone has, not Bunny's problem.
8. **SHOULD — bed safety.** In the b0 and b1 actions write "small springy hops ON her pillow, paws never leave the quilt area, never near the bed edge". Replace "two more big bounces" with "two springy hops". Don't let the loop tag look like a reward for staying up: Bunny's eyes pop open, she does one hop and a giggle, and it cuts. No clock and no "midnight" anywhere.
9. **SHOULD — every card must be bilingual.**
   - b2 card "?" → `नींद कैसे आएगी? / How will I sleep?`
   - g8 card (empty) → `हाँ! धीरे से! / Yes! Gently!`
10. **SHOULD — b1 is close to the 2.5 s limit** (about 2.4 s for "नींद नहीं आ रही! बोइंग, बोइंग!"). Deliver it fast (that is Bunny's voice anyway) or trim it to `नींद नहीं आ रही! बोइंग!` with a second, silent bounce on the SFX.
11. **SHOULD — the "Taught words" note overcounts.** उत्साहित is spoken only 2× (the card isn't speech). Fix 6 makes it a clear 2× spoken plus 2 cards. That's fine, but correct the note.
12. **SHOULD — TTS punctuation.** Change b0 `नया साल कब आएगा?!` to `नया साल कब आएगा?` for TTS (Fish sometimes adds a glitchy rise on "?!"); keep "?!" energy in the delivery tag. Keep "—" only where a pause is wanted (g9).
13. **SHOULD — hat continuity.** Note in the script that this is "Mithu's 59th hat", and make m1's action read "the pennant flutters DOWN from above onto his crown, never across a face" (Ep64 rule: things reach Mithu from above).
