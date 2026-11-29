# Ep 14 — Stage 4 Script Review: मैं-मैं काली भेड़ / Baa Baa Black Sheep

Reviewer: Stage 4, fresh eyes. Checked against SERIES_BIBLE, RUNBOOK (language rules, 1b, COPYRIGHT, GROWTH §4), 02_brief, 01_research §3.

## Verdict
**APPROVE WITH FIXES.** The structure is strong: a hook in the first 0.2 s, a comic POP at 1.6 s, Hindi pass then English pass, a kind twist, manners, a recap and the "कल फिर मिलेंगे" loop. "Black sheep" is handled respectfully: the colour is never a joke, there is no contrast with white sheep and no shearing. The Hindi rhyme reads naturally to an Indian parent. Spelling is correct (ख़ास has its nuqta, धन्यवाद, मिलेंगे). The English is the correct traditional text, and the Hindi wording is our own.

Problems found:
- With Fish at about 1.3× slower than written, four lines overrun their slots (v1, v4, e1/e3, e4). The written t≈ grid would make lines overlap.
- ऊन/Wool is spoken only twice.
- The recap has no English pass, and the kids' chorus sings Hindi there, which breaks the rule.
- The bleat "मैं-ऐं" and the shiver "ब्र्र्र" spellings are awkward for TTS and for Baloo2.

After the fixes below, the episode runs about 45 s, inside the 40–46 s target.

**Name "ऊनी / Ooni":** it works well for kids. It has two open syllables, means "woolly", so it teaches the theme, and is easy for toddlers to say. One caveat: "Ooni" is a well-known pizza-oven brand, which clashes with the no-brands rule and with search. Keep **ऊनी** in Devanagari and spell the English as **"Oonie"** on cards and in metadata. The sound stays the same.

## Fixes (numbered)

1. **h1 / t1: "ब्र्र्र" spelling.** The stacked र्र्र renders as reph clutter in Baloo2, and Fish may spell it out letter by letter. Replace it with **"ब्ररर… सर्दी!"** and use the card **"ब्ररर! सर्दी! / Brrr! So cold!"**.
2. **h2: "मैं-ऐं!" is odd.** It is not standard Hindi onomatopoeia. Replace it with **"मैं-मैं!"** and use the card **"मैं-मैं! / Baa!"**. This matches the rhyme.
3. **v1 (about 2.9 s chanted): slightly long.** Keep the text. Start it at 2.6 s and give it a 3.0 s slot.
4. **v4 (about 3.3 s chanted): too long.** Replace it with **"एक मुन्ने को, जो रहता पास!"**. Dropping है is natural in a rhyme. Add a visual: bag 3 rolls toward the camera, Golu points at the viewer, and a card reads **"तुम? / You?"**. This is the rhyme-series viewer tease, and it adds no time.
5. **m0: ऊन/Wool is spoken only twice (v1, e1).** Replace the line with **mithu en-us "Wool! Wool!"**. Bag/थैला is still said three times (v2, e2, t2), and the line is shorter.
6. **e1–e4: traditional text, fixed words, so they cannot be shortened.** e4 runs about 3.6 s. Split it for Fish pacing: **e4a "and one for the little boy"** and **e4b "who lives down the lane!"**. Give e1 and e3 3.0 s each and e4 3.7 s. Add a new visual on each line, because a sway or a nod is not a new beat: e1 = a wool puff flies, e2 = the bags hop.
7. **t1: trim.** Replace it with **"और मेरे लिए?"**. Keep the shiver as animation plus a "brrr" SFX.
8. **d1: the chorus sings Hindi and there is no English.** Change it to **golu hi "एक, दो, तीन, चार!"** and add **d2 kids en-us "One, two, three, four!"**.
9. **t4 / cards: "Ooni" brand clash.** Replace the line with **"Thank you, Oonie!"** (the pronunciation does not change).
10. **Retime the t≈ column.** Use: h1 0.2 · h2 1.6 · v1 2.6 · v2 5.6 · v3 8.3 · v4 11.0 · m0 14.0 · e1 15.1 · e2 18.0 · e3 20.4 · e4 23.3 · t1 27.1 · t2 28.7 · m1 30.7 · t3 33.2 · t4 34.9 · d1 36.3 · d2 38.8 · g1 40.9 · g2 42.5 · loop 44.5–45.0.
11. **Taught-words note: fix the claim.** Replace it with: "ऊन/Wool: v1, m0, e1 + card · थैला/Bag: v2, e2, t2 · numbers: v3/v4, e3/e4, t2, d1, d2 · धन्यवाद/Thank you: t3, t4, card."
12. **Continuity (no script text change).** Ooni now permanently uses the "nar" voice. Record this in the bible's cast section so the voice is never changed. Avoid using "nar" as a narrator in any episode where Ooni appears.
