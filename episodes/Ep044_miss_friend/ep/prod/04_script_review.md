# Script review — Ep 44 याद आती है / I Miss My Friend (Stage 4)

Overall: warm, age-appropriate, the Hindi is correct (gender agreement गया है / चमकता तारा fine, nukta in फ़ोन fine), the hook is strong, Chunmun stays silent and Mummy is an arm only. Fixes:

1. **MUST: lesson incomplete.** The brief says "Missing someone is okay, friends come back", but no line says it. Add after b6 (≈2.3 s, Golu, warm smile):
   `g6b | golu | hi | याद आना ठीक है। चुनमुन जल्दी आएगा!`
   (Runtime is still within 44–50 s.)
2. **MUST: the English in k4 is wrong.** "I miss you? Make something, talk!" is awkward and gets an odd question intonation from TTS. Make it match the card:
   `k4 | kids | en-us | Miss someone? Make something! Talk!`
3. **MUST: "I miss you" is said fewer than 3 times.** Once fix 2 is in, it is said only in k1, and m2 says just "Miss you". Change m2:
   `m2 | mithu | en-us | I miss you! I miss you!`
4. **MUST: night-safety stop is too weak.** "अभी तो रात है" never says why we don't go. Change g3:
   `g3 | golu | hi | रुको, बनी! रात में बाहर नहीं जाते!`
   Action: Bunny zooms only to the edge of the bed or quilt (not to the door, window or screen edge), skids back at Golu's trunk-"stop", and never leaves the room.
5. **MUST: hat number is wrong.** Ep 43 already used hat #36 (the cupcake case). The paper cup is **hat #37**. Fix the script beat line and the m1 action.
6. **NICE: "बात करो / Talk" is said only twice in each language** (k3, g7 / k3, k4). Change g5:
   `g5 | golu | hi | अरे, चुनमुन का फ़ोन! चलो, बात करें!`
   (This also brings "Talk" in on the same beat as the 📞 card.)
7. **NICE: g7 prosody.** Commas make TTS run the line together. Change to:
   `g7 | golu | hi | याद आए? तो कुछ बनाओ! बात करो!`
8. **NICE: bilingual goodbye** (runbook wording):
   `g9 | golu | hi | कल फिर मिलेंगे! See you tomorrow!`
9. **NICE: k1 pairing.** Make the Hindi match the English more closely and give a clear pause between languages for the chorus TTS:
   `k1 | kids | hi | तुम्हारी याद आती है! — I miss you!`
   If this runs over ~2.5 s, keep the original. Either way, align the two kids' takes word by word and tighten pauses (Ep 42 CHORUS rule, kids.py/tight.py) for k1–k3.
10. **NICE: keep the sadness short.** Golu should start to brighten (ears half-up) at b3, smile fully at g4, and not droop again when Chunmun waves bye. He hugs the drawing and smiles during the screen shrink.
11. **NICE: hook timing.** The cup "pop" onto Mithu's head must land at or before 3.0 s. m1 starts at 2.0, so trim g1's tail if needed.
12. **NICE: props safety for the storyboard.** The string-phone string never crosses Golu's neck or trunk. The phone stays in Mummy's hand the whole call, and the kids never hold it.

Checked and OK: Hindi spelling, matras and gender throughout. Bunny's patience beat (मेरी बारी? → nod → star). Mithu says everything twice. Golu is kind and curious. Viewer question with a 1 s pause. Loop. No copyrighted names, music or designs. No "subscribe" or "like". Every other line is ≤~2.5 s.
