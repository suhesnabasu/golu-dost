# Ep61 — Script review (Stage 4)

**Checks that pass:** all 7 Devanagari spellings are correct (सोमवार मंगलवार बुधवार गुरुवार शुक्रवार शनिवार रविवार, हफ़्ते with the nukta). Order runs Mon→Sun. 1 Jan 2027 is a Friday (checked). The script never calls any day "first". Bunny's verbs are feminine (करूँगी). The script has no subscribe/like line, brand or film song. Mithu says everything twice. Bunny says "मेरी बारी?" and gets two nods. The comic surprise comes at 0.3 s. Each day is its own one-word take.

1. **MUST: no title card on frame 1** (ALGORITHM 1b: "Frame 1 = action, not a title"). Frame 1 should be Golu's face, the engine with its crown, and the sound word "पूँ! / Toot!" on screen by 0.4 s. The title text goes only in the badge or description. For the loop, end on that same frame without a title card.
2. **MUST: fix the timing of the day words.** h1 (9.4) and h2 (10.0) are only 0.6 s apart, and the recap fits 7 words into 4.0 s (0.57 s per word). Fish takes like "मंगलवार!" run about 0.8 s, so lines will overlap. Put each English word right after its Hindi word, giving each ≥0.8 s: h1 9.4 · e1 10.2 · h2 11.0 · e2 11.8 · h3 12.6 · e3 13.4 · h4 14.2 · e4 15.0, then b1 at 16.2. Do the same in the first pass for 5–7.
3. **MUST: the recap needs pairs, not blocks.** For ages 2–4, "7 Hindi, then 7 English" breaks the link between each Hindi word and its English word. Use one carriage bounce per pair: h1+e1 … h7+e7, 1.1 s each, 7.7 s in total (the same takes are reused).
4. **SHOULD: length.** At ~45 s this is over the 25–35 s rule for learning Shorts. Fix #3 helps. Also cut g8 to the card + SFX only (keep the "शाबाश!" card) and start r0 at the moment Bunny finishes. Target ≤40 s, or the owner can confirm the Ep51 exception.
5. **SHOULD:** in g2, use Golu's catchphrase: "चलो, सीखें — हफ़्ते के सात दिन!" Then make k1 "Seven days of the week!" (on screen: हफ़्ते के 7 दिन / 7 days of the week).
6. **SHOULD:** b2 is about 3 s, longer than the 2.5 s limit, and "बस थोड़े दिन!" sounds unfinished. Split it into b2a "बस थोड़े दिन और!" and b2b "मैं इंतज़ार करूँगी!". Then add the English repeat of the lesson as m3, mithu, en-us: "I will wait! I will wait!" (on screen: मैं इंतज़ार करूँगी! / I will wait!).
7. **SHOULD:** g6 becomes "हाँ, बनी! बोलो!" so her question gets an answer. Add a 0.6 s wait between her paw going up and the first nod, as the bible says.
8. **NIT:** k6 has no on-screen card. Add "नया साल मुबारक! / Happy New Year!". Golu could say "नया साल मुबारक!" first so the Hindi still comes first.
9. **NIT:** bring back the brief's train callback. When each carriage couples, show "छुक-छुक!" as an SFX word, without voice.
10. **NIT:** the BUNNY beat says she "reaches up". Keep her on the rug, reaching toward the track without climbing (bible: no jumping from heights).
11. **NIT:** the tally line "card 4×" is wrong after #3. Update it to: each day spoken in Hindi 2× and English 2×, and शुक्रवार/Friday 4× (bh5, e5, m2, g7).
