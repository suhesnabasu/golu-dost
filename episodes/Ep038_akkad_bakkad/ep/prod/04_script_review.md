# 04 Script review — Ep038

**Spoken lines: NO changes. Every line in lines.json can stay; no re-recording.** All fixes below are action, on-screen card or brief text.

Recount (P = Pari, B = Bunny, C = Chintu, M = Mithu)
- Round 1, circle P→B→C→M: 4+4+4+4 = 16 words. Word 16 "भागा" = Mithu. CORRECT.
- Round 2, circle B→C→P: the lines have 4+5+7+5 = **21 words, not 16**. At one friend per word it ends on **Pari, not Bunny**. At one friend per strong beat it is 16 beats and beat 16 "knows" = Bunny. See fix 1.

## MUST
1. **Round 2 count claim is wrong as written** (no spoken change). Replace the e1–e4 action with:
   "ball hops once per STRONG BEAT (4 per line, 16 in all); only the beat word lights up on the card:
   अक्कड़ B · बक्कड़ C · बम्बे P · बो B | Eighty C · ninety P · (one) hundred B · go C | Round P · (and) round B · (the) red C · (thread) goes P | Who B · (is) next C · Nobody P · knows B (stays on Bunny)".
   In 02_brief.md replace "exactly ONE friend per word (16 words)" with "one friend per beat: round 1 = 16 words, round 2 = 16 strong beats". Do not claim "one friend per word" for round 2 in captions.
2. **"चोर" lands on Pari (word 13), and "भागा" lands on Mithu, who then flies off with the ball: reads as Mithu = thief** (no spoken change). Replace the v4 action with:
   "the BALL is the चोर: on 'चोर' it grows two cheeky eyes and little feet and tiptoes by itself, Pari giggles and points at the ball; same order, same tempo; on 'भागा' it jumps onto Mithu's head by itself. Mithu is surprised and does not grab it."
   Replace the m1 action with: "1 beat hold: Golu points to the swing, all cheer, card pops; THEN Mithu flies down to the seat with the ball-hat and swings." No mask, sack, chase or guilty face, and no 'चोर' text while Mithu is the focus.
3. **Thread safety** (no spoken change). Add to v3 and e3:
   "thread tail is short (max 1 ball-width), curls in the air behind the ball, never circles or touches a friend, neck, beak or the swing ropes; it tucks in when the ball is on Mithu's head. On 'Round and round' the BALL spins; the thread does not wrap round the children."
   Before b2's swing: "ball hops back to Golu's trunk first; nobody swings holding it."

## SHOULD
4. **Golu never gets a turn, so "सबकी बारी" is not true for him** (no spoken change). Replace the r1/r2 action with: "Golu sits on the swing (ball on his trunk), the friends cheer from the side; three pills pop above."
5. **Chintu's and Pari's turns are 1.5 s each under one line and easy to miss** (no spoken change). Give each a visible turn and a small card: "चिंटू की बारी! / Chintu's turn!" at 28.0, "परी की बारी! / Pari's turn!" at 29.5. Show "बारी-बारी, सबकी बारी! / Take turns!" once, after Pari.
6. **Swing safety** (no spoken change). Add to every swing shot: "one at a time, seated, holding both ropes (Mithu: feet on the seat, wings out), gentle arc; friends wait at the SIDE, never in front or behind."
7. **First 3 s has only a bouncing ball, no comic surprise** (no spoken change). Add to h1 at 0.8 s: "ball boings off Golu's trunk onto his head, his eyes cross, squeak SFX; he flips it back to the trunk by 1.6."
8. **Loop is not closed** (no spoken change). Replace the g9/m9 action with: "wave; ball shrinks back to the trunk; by the last 0.5 s the swing is empty and swaying, Mithu is on the top bar without the hat, the friends are in frame-1 places with hands going up = frame 1." The brief's "everyone calls मेरी बारी! again" then happens on the replay, so do not add a line.
9. **Hops must match the voice** (no spoken change). Time each hop from the measured word onset in the final WAVs, not an even grid. fit_lines.py speeds lines by different amounts, and kids will check the count.
10. **Two 8 s counts can feel the same** (no spoken change). For round 2: push in closer, ball glows, Bunny's ears rise a little each time it lands on her, big hop on beat 16.

## NIT
11. g1/k1 card: match the spoken line. Replace "सबकी बारी / Everyone gets a turn" with "सबकी बारी आएगी! / Everyone gets a turn!" (card only).
12. m1: Mithu swings with a yarn hat. Keep the ball fixed on his crown, clear of his eyes and beak (action only).
13. x2: ball grows toward the viewer softly (about 0.4 s ease, smile on the ball, pop not boom) so it does not startle 2-year-olds (action only).
14. Upload title (RUNBOOK growth format): "अक्कड़ बक्कड़ बम्बे बो | Hindi Rhymes for Kids | Golu & Dost #shorts". Use this instead of the brief's title; it has the search phrase.

## Checked, OK
- Hindi: spelling, gender (मेरी/सबकी/तुम्हारी/किसकी बारी, एक झूला) and wording are correct and natural. अस्सी 80, नब्बे 90, सौ 100 are correct.
- Voices: all four roles are in the ROLE map; Mithu's doubles and Bunny's "मेरी बारी?" are in character.
- Bilingual: every card has Hindi + English. Age fit OK; बारी / turn is heard well over 3 times. Treat 80/90/100 as bonus words only.
- Copyright: 4 core folk lines only, own English lines, own melody. Research found no known author, but also no dated early printing.
- Length: ~42 s, under 45 s. Fixes 4–8 and 10 fit inside existing beats; if it runs over, trim the r1/r2 gap, not the x1 pause.

## Applied by main agent
MUST 1–3: applied (round 2 = 16 strong beats; the ball itself is the चोर with eyes + feet; tail ≤ one ball width, ball back on Golu's trunk before Bunny swings). SHOULD 4–10 applied (Golu swings during r1/r2; own cards for Chintu/Pari). NITs 11–14 applied.
