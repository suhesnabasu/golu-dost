# Ep054 script review — गरम या ठंडा? / Hot or Cold?

**Verdict: APPROVE WITH FIXES.** The structure is good: hook at 0.4 s, four rounds, a recap, the ending, and the loop. Hindi gender agreement is correct (दूध/पानी → ठंडा, आइसक्रीम → ठंडी, गरम does not change). Six MUST fixes cover safety modelling, the bilingual rule and TTS. Runtime after the fixes is about 47–48 s.

## Fixes

1. **MUST — the loop frame models reaching for hot milk.** Right after "Don't touch — ask!", the loop goes back to the trunk reaching for the cup, so the reach repeats on every replay. Change both frame 1 and the last frame: Golu **leans in to LOOK**, with his trunk raised and bent back about a hand-width away from the cup. The steam puff *tickles* the trunk tip and it curls (warm, not a burn). In the payoff the trunk stops and points from a distance.
   `g1 · golu · hi · ऊह! गरम या ठंडा?` (text unchanged; the action note changes only)

2. **MUST — b2: Bunny blowing "फूँक-फूँक" teaches "cool it and eat it" and points air at the roti in front of Golu's face.** She should model the rule instead.
   `b2 · bunny · hi · भाप है… तो गरम! मैं रुकूँगी!` with action: paws in her lap, she leans back and waits. On-screen text: गरम / Hot.

3. **MUST — the rule must name the grown-up**, as in Ep43's "बड़ों का काम". Asking just anyone is too vague for a 2-year-old.
   `g9 · golu · hi · गरम चीज़? छूना नहीं — बड़ों से पूछो!`
   `k5 · kids · en-us · Don't touch — ask a grown-up!`
   Card: छूना नहीं, बड़ों से पूछो! / Don't touch — ask a grown-up!

4. **MUST — "Steam" is spoken in English only once (r2).** Every taught word must be said in both languages, Hindi first, with Mithu doing the English. Split g3, which also runs 2.8 s:
   `g3 · golu · hi · दूध! देखो… भाप!`
   `m0 · mithu · en-us · Steam! Steam!`
   `g3b · golu · hi · गरम या ठंडा?`

5. **MUST — mixed-language lines tagged "hi"** will make the TTS mispronounce the English. Split them:
   `m2 · mithu · hi · मेरी टोपी! मेरी टोपी!`
   `m2e · mithu · en-us · Warm hat! Warm hat!`
   `g7 · golu · hi · शाबाश, बनी! गरम रोटी!`
   `g7e · kids · en-us · Hot!`

6. **MUST — "ब्र्र्र" (g5).** The chain ब ् र ् र ् र shapes badly in Baloo 2 (stacked or broken conjuncts, possibly dotted circles), and a hi-voice TTS has no clear way to read it. Use a plain form and keep the English under it on screen:
   `g5 · golu · hi · ब्ररर! ठंडी-ठंडी!` with action: shiver, ears tremble. Card: ब्ररर! / Brrr!
   Check that the `[shivers]` tag works in Fish S2.1 Pro. If it doesn't, keep the shiver as SFX and animation only.

7. **MUST — r1 runs 3.0 s (over the ~2.5 s limit).** Split it:
   `r1 · golu · hi · चलो फिर से! भाप — गरम!`
   `r1b · golu · hi · बर्फ़ — ठंडा!`
   (r2 stays the same.)

8. **NICE — बर्फ़/Ice first appears in the recap.** The ice cream's clue was frost and mist, not ice. Name it in round 4, right after k4e:
   `g8b · golu · hi · बर्फ़ — Ice!` → split it like fix 5: `g8b · golu · hi · देखो, बर्फ़!` + `m4 · mithu · en-us · Ice! Ice!`
   Give the ice cream recap pill a frost-sparkle icon so "cold" still matches it.

9. **NICE — the roti appears only in g6, but Bunny reaches for it in b1.** Pop the roti up (with steam) at about 20.6 s, *before* b1, so she has something to reach for and stop at.

10. **NICE — the viewer pauses are 1.0 s, short for ages 2–4.** Make them 1.3–1.5 s. Ep42 used "तुम बताओ!" with a longer beat. If you need the time, take it from the trimmed lines.

11. **NICE — riddle logic.** Each answer can be guessed from its visual clue, and no question gives the answer away, except round 1, where naming भाप is fine because it teaches the clue. The order hot→cold→hot→cold lets kids guess from the pattern. Optionally swap rounds 3 and 4 so the order is H, C, C, H. But Bunny's steam-reading round works better 3rd, so keeping the order is acceptable.

12. **NICE — science caveat.** "भाप = गरम" is true, but *no steam ≠ safe* (a hot pan may not steam). The "छूना नहीं — बड़ों से पूछो" line covers this. Keep it as the last lesson line, as it is now.

13. **NICE — where the hot food comes from.** One beat of Mummy's Ep43 arm with the red oven mitt setting the cup down before frame 1 (or a card icon) would show that a grown-up handled the hot things. It's optional because the loop has to stay clean.

14. **NICE — "अब यह!"** → "अब ये!" sounds more natural when spoken.

15. **NICE (outside the script) — the brief's YT title is about 80 characters.** Runbook 1b says ≤60. Example: `गरम या ठंडा? 🥛 Hot or Cold | Golu #shorts`.

The pause rows (`—`) have no lang tag. Make sure they are not passed into the TTS LINES list. Copyright is clean (original cast, no carols or brands). Bunny's "मेरी बारी? मैं बताऊँ?" with two nods and Mithu's repeat-twice gag are both in character. The Ep43 kitchen reuse is fine: the coral oven should stay closed and dark (no glow), with no stove on screen.
