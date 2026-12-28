# 04 Script Review — Ep059 "दो नन्ही चिड़ियाँ / Two Little Dicky Birds"

Overall: strong and age-appropriate. The hook lands at 0.2 s, beats come every 1.5–2.5 s, there is no subscribe/like, it ends with "कल फिर मिलेंगे!" and loops. The English is exactly the 4 public-domain lines (c.1765) and the Hindi verse is our own. Mithu (twice), Bunny's arc (मेरी बारी? → waits → two nods) and hat #52 are all in place. The twist is kind: Golu says the rule himself, so nobody else corrects him. Fixes:

1. **MUST — v1 grammar (plural feminine verb; teaching register).** With चिड़ियाँ (plural, feminine) the verb must be बैठीं, and "पे" is slang that also shows on screen. Replace:
   `["v1","golu","hi","दो नन्ही चिड़ियाँ, दीवार पर बैठीं!"]` (card: दो नन्ही चिड़ियाँ, दीवार पर बैठीं! / Two little birds on the wall!)

2. **MUST — the moral must be spoken in Hindi then English** (Fixed facts: "lesson/moral line… Hindi then English"). Right now "Speak softly" only appears on screen. Add after g6 (Mithu does the English repeats):
   `["m6","mithu","en-us","Speak softly! Speak softly!"]` at t≈40.8. Shift g7→42.4, k3→44.8, x1→47.2, x2→50.2, x3→51.8 (ends ≈53 s, inside the brief's 45–52 s plus loop tail).

3. **MUST — m2: Mithu echoes in English** (house rule: Golu says the Hindi, Mithu repeats it in English). This also pairs "Fly away" with उड़ जाओ right away, Hindi first:
   `["m2","mithu","en-us","Fly away! Fly away!"]` (card उड़ जाओ! / Fly away!)

4. **MUST — b2: Bunny uses the SAME words softly.** That makes the twist clear: what matters is *how* you call, not *what* you say. It is also one more वापस आओ:
   `["b2","bunny","hi","वापस आओ, नन्ही चिड़िया!"]` (soft, near whisper; card वापस आओ… / Come back, little bird!)

5. **MUST — rooftop safety in action notes and layout.**
   (a) The parapet is drawn at least as tall as Golu's chest. No drop or roof edge is visible, and the parapet is never shown as something to sit or stand on.
   (b) The whole cast stays in the middle foreground, well away from the wall. Bunny's पीढ़ा and Golu's feet never go behind the tank or toward the parapet.
   (c) g4 action changes from "LOUD call, leans" to "**stands in place**, cups trunk, loud call". Nobody leans toward, reaches over or runs toward the wall or the birds.
   (d) When the birds fly off, nobody chases or follows them, only eyes and trunk follow.
   (e) Paul shies away by puffing up and turning his head. No flapping panic, no falling, no feathers lost.

6. **NICE — g6: lesson closer to real bird behaviour** (loud noise scares birds; quiet keeps them calm):
   `["g6","golu","hi","धीरे बोलो, चिड़िया नहीं डरेगी!"]` (card धीरे बोलो! / Speak softly!). If you keep the current line, drop the comma: "धीरे बोलो तो चिड़िया आती है!"

7. **NICE — g3 is more natural with a verb:**
   `["g3","golu","hi","अरे! पीली चिड़िया कहाँ गई?"]`

8. **NICE — no shaming.** After g4, Golu gets a small "oops" (ears droop for 0.3 s, then curious). Nobody laughs at him. Bunny's paw-up is offered as help, not correction. Keep the trumpet-shout SFX ≤ −6 dB under the voice so it does not startle toddlers.

9. **NICE — v2/v3 address two birds** with the singular चिड़िया. That is acceptable (keeps the taught word in its base form), so leave it.

10. **NICE — title is over 60 characters** (ALGORITHM RULES ≤60). Suggest: `दो चिड़िया 🐦 Two Little Dicky Birds | Golu #shorts`.

Checked OK: every line fits in ~2.5 s. e1 (10 syllables, sung) and v3 are the tightest, so keep them sung briskly with no extra words. Counts after the fixes: चिड़िया/Bird, उड़ जाओ/Fly away and वापस आओ/Come back are each said ≥3× in Hindi and ≥3× in English. No known tune is used (own music_gm seed). The birds are never harmed, caught or chased.

---
## 04b Applied (main agent)
- MUST 1–4 applied verbatim (v1 "दो नन्ही चिड़ियाँ, दीवार पर बैठीं!", new m6 "Speak softly! Speak softly!", m2 → "Fly away! Fly away!", b2 → "वापस आओ, नन्ही चिड़िया!").
- MUST 5 applied to layout/storyboard: parapet top above Golu's chest, no roof edge or drop visible (far rooftops seen OVER the wall), cast stays in the foreground on the roof floor, g4 = stands in place, trunk cupped up, loud call; nobody reaches toward the wall/birds; Paul only puffs up + turns his head.
- NICE 6 (g6 "धीरे बोलो, चिड़िया नहीं डरेगी!"), 7 (g3 "…कहाँ गई?"), 8 (ears droop 0.3 s after g4, then curious; shout SFX low) applied. NICE 9 kept as is. NICE 10: title kept in the GROWTH RULES format (≤90 chars, search phrase first), as all recent episodes.
