# 08 Voices — Ep059 (Fish Audio S2.1 Pro via the Drive drop-box)
- Job tts_job_Ep059_dicky_birds.json (public folder file 105KNi3ePNTKkw8YxLSZspyNaqnahxmf8) uploaded 08:41 UTC, voices committed to branch tts 08:53 UTC; done.txt: 33/33 takes ok, no failures, NO Kokoro.
- Voices fixed per role (voices_fish.py ROLE): golu = KID "[cheerful, excited little child]", bunny = KID2, mithu = KID squeaky, kids = 2 takes (KID + KID2) merged by kids2.py (trim to voiced span, stretch both to a common length).
- fish_prep.py → lines/ (cleaned, levelled); tight.py → tl/ (inner pauses > 0.16 s → 0.13 s; tempo ≤1.15× on long lines); raw total 66 s → 54.8 s.
- g2 "चलो, गाएँ!" was CUT for length after voicing (song starts straight after k0; the arms-up action moved to the song start). Final DUR 57.75 s.
- Cue sheet (start ≥ previous end + 0.05–0.15 s; song + English verse snapped to the 0.5 s beat):

| id | start | dur | role | line |
|---|---|---|---|---|
| h1 | 0.20 | 2.69 | mithu | आज सोमवार! Monday! Monday! |
| g1 | 3.01 | 1.54 | golu | अरे वाह! दो चिड़ियाँ! |
| k0 | 4.63 | 1.12 | kids | Two little birds! |
| v1 | 6.00 | 2.67 | golu | दो नन्ही चिड़ियाँ, दीवार पर बैठीं! |
| v2 | 8.75 | 2.04 | golu | उड़ जाओ, चिड़िया! उड़ जाओ! |
| m2 | 10.84 | 2.17 | mithu | Fly away! Fly away! |
| v3 | 13.09 | 2.76 | golu | वापस आओ, चिड़िया! वापस आओ! |
| e1 | 16.50 | 2.32 | kids | Two little dicky birds sitting on a wall, |
| e2 | 18.92 | 2.31 | kids | One named Peter, one named Paul. |
| e3 | 21.35 | 2.25 | kids | Fly away, Peter! Fly away, Paul! |
| e4 | 23.72 | 2.51 | kids | Come back, Peter! Come back, Paul! |
| g3 | 26.58 | 2.28 | golu | अरे! पीली चिड़िया कहाँ गई? |
| m3 | 28.94 | 1.22 | mithu | Paul! Paul! |
| g4 | 30.31 | 1.04 | golu | वापस आओ! |
| b1 | 32.15 | 1.20 | bunny | मेरी बारी? मैं बुलाऊँ? |
| g5 | 34.45 | 2.15 | golu | हाँ, बनी! धीरे से! |
| b2 | 36.75 | 1.23 | bunny | वापस आओ, नन्ही चिड़िया! |
| m5 | 38.98 | 1.64 | mithu | Flower hat! Flower hat! |
| g6 | 40.77 | 2.39 | golu | धीरे बोलो, चिड़िया नहीं डरेगी! |
| m6 | 43.24 | 2.39 | mithu | Speak softly! Speak softly! |
| g7 | 45.83 | 2.47 | golu | चिड़िया… उड़ जाओ… वापस आओ! |
| k3 | 48.40 | 2.75 | kids | Bird… fly away… come back! |
| x1 | 51.40 | 2.82 | golu | अब तुम करो! उड़ जाओ… वापस आओ! |
| x2 | 55.07 | 1.12 | golu | कल फिर मिलेंगे! |
| x3 | 56.25 | 0.90 | kids | See you tomorrow! |

Key event times: {k: round(v,2) for k,v in T.items() if isinstance(v,float)} = {"song": 6.0, "eng": 16.5, "tank": 26.28, "shy": 30.93, "taps": 31.7, "perk": 37.43, "grab": 37.98, "hat": 38.88, "home": 39.68, "pause": 54.27, "DUR": 57.75}
Mix: song.mp3 integrated −14.6 LUFS (target −14).
