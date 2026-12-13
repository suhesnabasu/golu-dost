# Ep034 — Script review (Stage 4)

**Verdict: APPROVE WITH FIXES.** The idea is strong and fits ages 2–8: four farm animals, each with a name and a sound in both languages, plus the "the same cow sounds different in Hindi and English" twist. The Hindi is mostly correct: बत्तख बोली, पिल्ला बोला, वहाँ मिली प्यारी गाय and गाएँ all agree in gender and are spelled right. The English lines are the traditional PD text. The script has no "subscribe" and no MacDonald character or branding, and Oonie is voiced by role "nar". The problems are:
- the "तुम भी बोलो" viewer beat from the beat sheet is missing from the table;
- a single "मैं" (and "भौं") reads as a different word;
- three cards are English-only;
- the sung lines are longer than their slots, so the real runtime is about 51–52 s;
- some spellings are TTS risks.

Estimated length as written: the slots add up to about 48.5 s, but the sung lines (v1, v2, v3, e1, e2) really take about 3.0–3.3 s each, not 2.5 s. That gives about 51 s, and about 52 s once the viewer pause is added. Fixes 1 and 6 bring it back to about 49.5 s.

## Fixes

1. **MUST: add the viewer-participation pause, which the table leaves out (beat 7).** Replace x1 with three lines:
   - x1 (≈44.5) golu/hi: `और हाथी? तुम बोलो!`. Card: `तुम बोलो! ? / You say it!`. Show a big "?" and 2 ticks, and dip the music.
   - **1.0 s pause** (the viewer answers).
   - x2 (≈47.1) golu/hi: `पूँ-पूँ!`. Golu trumpets with his trunk and everyone laughs. Card: `हाथी · पूँ-पूँ! / Elephant · toot!`

   The extra kids' line "You say it too!" is left out to save time.

2. **MUST: when the sheep sound is said alone, it reads as the pronoun "मैं" (= "I"),** so "भेड़ — मैं!" sounds like "Sheep — I!". Always double it:
   - r1d: `भेड़ — मैं-मैं!`
   - o1 card: `भेड़ · मैं-मैं / Sheep · baa`

   o1's spoken line "मैं-मैं! मैं भी!" stays as it is. The pun works because the sound comes first and is doubled.

3. **MUST: double the dog sound on the cards for the same reason (a single "भौं" also means "eyebrow").**
   - v5 card: `पिल्ला · भौं-भौं / Puppy · woof`
   - v4 card: `बत्तख · क्वैक-क्वैक / Duck · quack` (for consistency)

4. **MUST: make the on-screen text bilingual everywhere (Bible rule: "Always bilingual on screen").**
   - e2 card: `गाय · म्बाँ / Cow · moo` (not just "Cow · moo")
   - e4: three quick pills, one per pop: `क्वैक / Quack` · `भौं-भौं / Woof` · `मैं-मैं / Baa`
   - Recap pills should carry the sound too: `गाय · म्बाँ / Cow · moo`, `बत्तख · क्वैक / Duck · quack`, `पिल्ला · भौं / Puppy · woof`, `भेड़ · मैं-मैं / Sheep · baa`
   - Never put an "Old MacDonald" text card on screen. The words stay in the audio and the title only.

5. **MUST: fix the TTS spelling of the cow sound "म्बाँ".** It opens with a म्ब cluster, which Fish S2.1 often drops (giving "बाँ", which sounds like the English sheep "baa", the very confusion this episode must avoid) or splits into "em-baan".
   - TTS text: `म्म्बाँ` (hum first). If a listen-check still sounds wrong, try `म्-बाँ`.
   - Keep `म्बाँ` on screen.
   - Do a listen-check on h1, v3, t1 and r1a. The cow sound must be clearly long, low and nasal, so it doesn't sound like Oonie's "मैं-मैं" or the English "baa".

6. **MUST: cut the length to ≤ 50 s and re-time it to real sung durations.**
   - Drop the spoken r0 "चलो फिर से! कौन क्या बोले?" and keep only a card with a whoosh: `किसकी क्या आवाज़? / Who says what?`. This saves about 1.4 s. It also fixes the stilted "कौन क्या बोले" and repeats the title keyword "जानवरों की आवाज़".
   - If a spoken line is preferred, use golu/hi `किसकी क्या आवाज़?` (about 1.2 s), not the current line.
   - Suggested cues:

     | Cue | Start (s) | Cue | Start (s) |
     |---|---|---|---|
     | h1 | 0.1 | e2 | 23.8 |
     | h2 | 1.6 | e3 | 27.0 |
     | c1 | 3.0 | e4 | 29.6 |
     | v1 | 4.8 | t1 | 32.2 |
     | v2 | 7.8 | r1a…r2d | 34.8–42.2 (1.05 s each) |
     | v3 | 10.8 | x1 | 43.2 |
     | v4 | 13.8 | pause | 44.6 |
     | v5 | 15.6 | x2 | 45.6 |
     | m1 | 17.4 | g1 | 46.6 |
     | o1 | 19.0 | m2 | 48.0 |
     | e1 | 20.8 | end | ≈49.5 |

   - The sung lines get 3.0–3.2 s each. fish_prep can only speed a line up to 1.3×, so a 3.3 s line squeezed into a 2.5 s slot would rush.

7. **MUST (for the music/voice stages): keep the copyright guardrails.** The "E-I-E-I-O" / "ई-आई-ई-आई-ओ" refrain must NOT be sung as five notes falling down the scale or in the famous rhythm. Give it our own contour from music_gm seed 131. The "खेत · Farm" sign and the props get no red-and-yellow "M" or arch shapes.

8. **NICE: TTS spelling of the refrain inside Hindi lines.** Fish may read the Devanagari "ई-आई-ई-आई-ओ" with long hyphen pauses. In the TTS text of v1 and v2, write it in Latin as `E-I-E-I-O` (Fish reads it as letter names, "ee-eye-ee-eye-oh", which is exactly right). Keep the Devanagari on screen.

9. **NICE: TTS spelling of "पूँ-पूँ".** Fish sometimes reads the chandrabindu as "poon". TTS text: `पूं… पूं!` (anusvara, with a short gap). Layer Golu's trumpet SFX under it. Keep `पूँ-पूँ` on screen.

10. **NICE: a stronger hook in the first second.** Right now Golu says "म्बाँ" himself before the viewer has heard anything. Better: at 0.0 s the hay shakes and a deep hidden `म्बाँ!` plays from behind it (a pitched-down kids take; no new role). Then Golu says `अरे! कौन बोला?` (shorter h1, about 1.0 s, card unchanged) and Mithu says "Moo! Moo!". This is the surprise in the first 3 s, and it mirrors the loop.

11. **NICE: Mithu's hat line should keep his English-repeat role.**
    - m1: `मेरी टोपी! My hat! My hat!`, with card `मेरी टोपी! / My hat!`
    - If that runs over 1.6 s, keep `मेरी टोपी! मेरी टोपी!`. It is already doubled.

12. **NICE: more natural Hindi in v1.** Use `चलो चलें खेत पर, ई-आई-ई-आई-ओ!` ("खेत पर जाना" is the usual idiom; "खेत में" means "into the field"). It also flows better when sung.

13. **NICE: make the twist line clearer.** t1 card: `हिंदी: म्बाँ · English: Moo` instead of "म्बाँ = Moo". The "=" sign means nothing to 2–4-year-olds. The spoken line is fine. Have the cow nod on "म्बाँ" and wink on "Moo".

14. **NICE: keep a new visual beat every 2–3 s through the English verse.** e1 (3 s) is only "everyone sways". Add the "खेत · Farm" sign bouncing on the downbeat and Bunny's dholak hit with a hay puff. In e3, the cow turns left/right on each "moo-moo".

15. **NICE: animal continuity.** The cow pops up at h2 (1.6 s) and again at v2 ("cow up"). She must duck back down by c1 (≈3.5 s) so that v2 reads as a fresh reveal.

16. **NICE: Oonie's acting.** Keep her shy and warm. On o1 she peeks up slowly with her ears drooping and a blush (#l-blush), then perks up on "मैं भी!" with a right-ear wave. Do not use "nar" for anything else in this episode.

## Points checked and OK (no change)
- **Sheep vs. lamb.** Keep **भेड़ / Sheep**. It is the general animal name kids should learn, it matches the traditional English "sheep … baa" and Ep14 ("मैं-मैं काली भेड़"), and it is what people search for. Adding मेमना would make a fifth new word in a 50 s Short. Oonie is still a lamb in the story.
- **Puppy.** पिल्ला / Puppy is right for the Ep19 puppy head, and "woof" is a fine English sound.
- **Sound words.** म्बाँ (traditional Hindi; मू is the English-influenced one), क्वैक-क्वैक, भौं-भौं and मैं-मैं are all natural Hindi kids' sounds. The difference between म्बाँ and Moo is a real, accurate learning point.
- **Gender agreement and spelling.** All correct: बत्तख बोली (f), पिल्ला बोला (m), मिली प्यारी गाय (f), गाएँ, मिलेंगे, भेड़ (nukta), हिंदी, बत्तख.
- **Characters.**
  - Golu never sings about himself in the 3rd person (the kids sing the verses).
  - Mithu says everything twice.
  - Bunny drums her dholak and sings v4. She has no impatience beat here, which is fine.
  - Golu ends with "कल फिर मिलेंगे!" and Mithu answers "Tomorrow! Tomorrow!".
- **Copyright and safety.**
  - e1–e3 are the traditional PD text.
  - e4 is only sound words.
  - The Hindi verse is our own.
  - Nothing is scary, and the script has no "subscribe", "like" or "share".
- **Loop.** The last frame (hay shakes, Golu leans in) matches frame 1.

## 04b — Fixes applied (main agent)
- Applied MUST 1–7: x1 "और हाथी? तुम बोलो!" + 1.0 s pause + x2 "पूं… पूं!" (card हाथी · पूँ-पूँ / Elephant · toot); r1d "भेड़ — मैं-मैं!"; doubled sounds on cards; every card bilingual (no "Old MacDonald" card; e4 three bilingual pills); TTS spelling म्म्बाँ (screen म्बाँ); spoken r0 dropped → card "किसकी क्या आवाज़? / Who says what?"; music = own contour (seed 131), no M/arch shapes.
- Applied NICE 8, 9, 11, 12, 13 (t1 card "हिंदी: म्बाँ · English: Moo"), 14 (sign bounce / hay puff / cow turns), 15 (cow ducks after h2), 16 (Oonie shy peek → perks up). Skipped 10 (hidden moo voice) — the hay shake + Golu's question already hook in 0.3 s.
