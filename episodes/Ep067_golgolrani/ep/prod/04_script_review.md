# Ep67 — Script review (Stage 4) — गोल गोल रानी
Verdict: good to go once the MUST fixes below are made. The Hindi is correct (पैरों/घुटनों/कंधों तक use the right oblique plurals; नए साल का पहला खेल is right). Copyright is clean: only the 2-line core "गोल गोल रानी, इत्ता इत्ता पानी" is traditional, "कितना पानी?" is a documented variant, and there is no डूब/sinking line. The hook, Mithu's ×2 gag, the chorus-only Pari & Chintu and the loop all follow the bible.

1. **MUST — length.** The script has 23 separate voice takes (26 rows on the timeline), over the 22 maximum, and Fish takes run long (Ep24 and Ep63 overran). Cut g2 "और ऊपर?" and put another re-use of q1 "कितना पानी?" in its place at 17.0 s. That leaves 22 takes. After the Fish run, re-time every cue from the real wav lengths (start ≥ previous end + 0.15 s). For example, h1 is about 2.2 s long, so m1 cannot start at 2.0.
2. **MUST — every taught word heard ~3× and Hindi→English pairs.** Right now each body word is spoken once in Hindi (6–19 s) and once in English about 15 s later. A card is not a hearing, and the Ep61 lesson says separated blocks break the link for 2–4 year olds. Make each kids' answer take a pair (Hindi first, English from the kids' chorus):
   - a1 `पैरों तक — Feet!` · a2 `घुटनों तक — Knees!` · a3 `कमर तक — Waist!` · a4 `कंधों तक — Shoulders!` · a5 `सिर तक — Head!`
   - (on-screen stays: Hindi big / English below, in the Ep24 part colours.)
3. **MUST — x1 becomes the Hindi recap and the viewer's turn** (this gives the second spoken Hindi hearing, in the base noun forms the brief teaches). Replace `अब तुम खेलो — गोल-गोल!` with
   x1 golu hi: `अब तुम खेलो — पैर, घुटने, कमर, कंधे, सिर!`. Action: Golu touches each part on the beat (Ep24 pose rig; **waist is a NEW pose**, both hands on his hips) and a ring pops on each part. Card: `अब तुम खेलो! / Now you play!` plus 5 small bilingual pills. No 1 s pause and no spin, so this also stops inviting viewers to spin until they are dizzy.
4. **MUST — safety, the English payoff.** e4 `Up to my head! Splash!` with a "small fountain" next to the kids' hands-on-head pose reads as water over someone's head. Replace it with
   e4 kids en-us: `Up to my head! Hooray!`. Action: hands on head, then a jump and a cheer. The ONLY water is Golu's trunk fountain from the bucket, pointing UP and away from everyone into the sun, with a rainbow and sparkles. No drops on any character.
5. **MUST — safety, g4.** "भी / too" suggests someone else got sprayed too, which is wrong on a winter morning. Replace it with
   g4 golu hi: `पौधों को पानी!` · card `पौधों को पानी! / Water for the plants!` (the brief's own wording).
6. **MUST — safety, the level visuals.** The rising "water" is shown ONLY by hand gestures plus the Ep24 coloured glow rings (feet #16853a, knees #1e64d0, shoulders #b85c00, head #e0282e; pick a new colour for waist, not blue). Use no blue or wavy bands, no water-line fill climbing anyone's body, and no water drawn around anyone's feet.
7. **MUST — TTS spelling in g3.** `फ़ुर्र्र!` (stacked र्र्) is a rare conjunct and Fish will garble it. Replace g3 with
   `पानी का फ़व्वारा! फ़ुर्र-फ़ुर्र!` (card stays `फ़व्वारा! / Fountain!`).
8. **SHOULD — naturalness in h1.** A bare "चक्कर!" sounds clipped. Use `गोल-गोल-गोल… हा-हा! चक्कर आ गया!` and keep the wobble gentle: he wobbles but never falls.
9. **SHOULD — the English round needs on-screen beats.** e1–e4 have no cards. Show the same bilingual pills (Hindi big, English below) and pop a ring on Golu's matching part for each level, so the Hindi word is seen a 3rd time and something new lands every 2 s.
10. **SHOULD — e1/e2/e3 naturalness.** These are fine as written ("Round and round, little queen! How much water?" / "Up to my feet! Up to my knees!" …). Keep "my", because the kids gesture on their own bodies.
11. **SHOULD — the इतना / This much goal.** "This much" is never spoken in English, and the rhyme says इत्ता (a colloquial form; keep it, because it is the traditional core). Drop इतना/This much from the episode's taught-word list and description, or don't count it as taught.
12. **SHOULD — the rows marked "(re-use)" for q1 (rows 20/22/24)** should repeat the card `कितना पानी? / How much water?` each time, and the 17.0 s row from fix 1 too.
13. **SHOULD — copyright note for the music stage.** Use an original music_gm melody. Do NOT use the familiar sing-song "गोल गोल रानी" chant contour that channel versions share (research risk 3). Also bring in no channel add-on lines (no डूब गए, no falling lines).
14. **SHOULD — title.** Drop the comma (search queries have none) and use the searched rhyme phrase in English:
    `गोल गोल रानी इत्ता इत्ता पानी | Gol Gol Rani Hindi Rhyme for Kids | Golu & Dost #shorts` (~85 chars, under the 90 GROWTH limit. The older ALGORITHM "≤60" rule is overridden by the GROWTH format for rhymes; this matches the Ep "मछली जल की रानी है" pattern.)

Checked and fine: age fit (a simple circle game); Golu is kind and curious; Mithu speaks only English ×2 (m1, m2; hat #60 parasol follows Ep66's #59); Pari and Chintu speak only in the kids' chorus; New Year greeting नया साल मुबारक / Happy New Year; sign-off कल फिर मिलेंगे / See you tomorrow; no ऽ; no subscribe/like; the bucket fountain waters the plants (no waste message problem); the setting is a sunny winter morning and nobody gets wet; the loop goes from the spin back to frame 1.

## Applied by the main agent
- 1 MUST length: g2 cut; q1 re-used (21 takes). Cues re-timed from the real Fish durations (timing.py).
- 2 MUST: kids' answers are Hindi→English pairs ("पैरों तक — Feet!" …).
- 3 MUST: x1 = "अब तुम खेलो — पैर, घुटने, कमर, कंधे, सिर!" with poses + rings (new hands-on-hips WAIST pose).
- 4 MUST: e4 = "Up to my head! Hooray!".  5 MUST: g4 = "पौधों को पानी!" / "Water for the plants!".
- 6 MUST: levels shown only by gestures + glow rings; no water bands.  7 MUST: g3 = "पानी का फ़व्वारा! फ़ुर्र-फ़ुर्र!".
- SHOULD: h1 "…चक्कर आ गया!" (gentle wobble, no fall); bilingual cards + rings in the English round; "कितना पानी? / How much water?" card on every q1; इतना dropped from taught words; original melody (music_gm seed 631, no sing-song chant contour); title per review.
