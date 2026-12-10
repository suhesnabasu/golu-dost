# Ep030 — Stage 4 Script Review (independent reviewer)

**Verdict: APPROVED WITH 3 SMALL FIXES.** Safe, age-fit (2–8), copyright-clean (only traditional lines 1–2 + our own lines, own melody), correct Devanagari throughout, good hook/act-along/loop. Fix the items below before voicing; no structural rewrite needed.

## Checks passed
- **Safety:** kicking/crying ("लात मारी, रो रहे थे") and money ("पैसे दिए") removed; cold wind → warm hug → dance is gentle. No fear, food-reward or money.
- **Copyright:** v1–v2 = anonymous folk text (research cites UT Austin + Bookbug, no author/film/label); v3–v5 and the whole English verse are our own; melody = music_gm seed 127. Aloo design avoids the known potato-toy look. OK.
- **Devanagari:** कहाँ, गाएँ, काँप, हँस (chandrabindu correct, not हंस), बैंगन, ठंडी, ढोलक, टोकरी, गले लगाया, टोपी, मिलेंगे, दिखाओ: all spelled right. No nukta words in the script.
- **Grammar/agreement:** "आलू कचालू बेटा, कहाँ गए थे?" plus "…सो/काँप/हँस/नाच रहे थे" are all plural-respect and consistent. "ठंडी हवा आई" (fem.) and "ढोलक बजी" (fem.) agree correctly. "आलू कहाँ गया?" (h1) is fine as casual third person *about* Aloo before the formal rhyme starts. It is acceptable; see optional nit 1.
- **Recap imperatives:** सोओ / काँपो / हँसो / नाचो are correct तुम-imperatives of सोना/काँपना/हँसना/नाचना and match Sleep / Shiver / Laugh / Dance exactly.
- **Bilingual order:** Hindi verse first, then the English verse (kids), with Mithu's English repeats. On-screen text is Hindi on top, English below. OK.
- **Retention:** the on-screen question "आलू कहाँ? / Where is Aloo?" appears at 0.1 s with a wobbling basket and Z z z. A new beat comes every 1.5–2.5 s, there is act-along (recap + "तुम भी नाचो!"), and the ending loops to the peek.
- **Running gags:** Mithu says everything twice (h2, m0, m1, m2). Hat #23 (brinjal calyx) is new, since the list runs block → … → kite tail bow (#22), and it goes back for the loop. Golu's trunk curls for the hug. Bunny is fast, and her patience arc is not broken.
- **Title (GROWTH §1):** "आलू कचालू 🥔 | Aloo Kachaloo Rhyme in Hindi & English for Kids | Golu & Dost #shorts" is 83 characters (≤ 90). The search phrase comes first and it is bilingual. OK (see optional nit 4).
- **Length:** the last line (m2) ends at about 46 s, inside the 46–50 s target.

## MUST-FIX
1. **v4: Golu sings about himself in the third person ("गोलू ने गले लगाया").** That is odd for Golu to say, and it breaks the pattern "Golu asks, friends answer". Golu is also busy with the trunk hug.
   → Change the speaker to **kids** and keep the text unchanged: `v4 | kids | hi | गोलू ने गले लगाया, हँस रहे थे!` (Golu only hugs and smiles, with no lip-sync).
2. **r1/r2: the recap is one 4-word Hindi line (~3.2 s with the acted pauses, over the 2.5 s limit), followed by one English line.** The words lose the series' "Hindi word → English repeat" pairing. Split it into alternating short lines (each ≤ 1 s, same 6 s total, same pills):
   - `r1a | golu | hi | सोओ!` → `r2a | kids | en | Sleep!`
   - `r1b | golu | hi | काँपो!` → `r2b | kids | en | Shiver!`
   - `r1c | golu | hi | हँसो!` → `r2c | kids | en | Laugh!`
   - `r1d | golu | hi | नाचो!` → `r2d | kids | en | Dance!`
   (t≈ 33.0 / 33.7 / 34.4 / 35.1 / 35.8 / 36.5 / 37.2 / 37.9; each pill pops on the Hindi word and pulses on the English one; Aloo and Bunny act along.)
3. **y1/y2: the card and the voice do not match.** The card says "You dance too!" but the kids say "Dance with us!" Kids reading along will see a different line from the one they hear.
   → Card text: `तुम भी नाचो! / Dance with us!` (keep both voice lines as they are).

## Optional nits
1. h1: for an echo of the rhyme, use **"आलू कहाँ गए?"**, which matches "कहाँ गए थे" and the plural "रहे थे" verbs. The card can stay "आलू कहाँ? / Where is Aloo?".
2. Timing risk: v1 "आलू कचालू बेटा, कहाँ गए थे?" (12 syllables), v2 and the kids' v4 may come back from Fish at ~2.6–2.8 s. Lay the timeline out from the real wav durations, not the 2.5 s grid, and stretch the whole film to ~48 s if needed. Do not speed up the voices.
3. Hat #23: draw the brinjal cap as a clear star-shaped green calyx with a little stem, at least 1.5× size. A plain green blob would read like hat #3 (leaf).
4. Title: to include the exact top search phrase "hindi rhymes for kids", consider **"आलू कचालू बेटा कहाँ गए थे 🥔 | Aloo Kachaloo Hindi Rhymes for Kids | Golu & Dost #shorts"** (87 characters).
5. v3 (Bunny): she could add a fast "ब्र्र्!" shiver SFX/ad-lib after the line, in keeping with her speedy character. This is a Fish tag only, not a new line.
6. e2: the picture should show sleep *then* shiver clearly (2 quick poses), so "shivering too" doesn't look like Aloo shivers while asleep.
