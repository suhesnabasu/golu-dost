# Ep68 — Voices (Stage 8)
Engine: **Fish Audio S2.1 Pro** via the Drive drop-box (job `tts_job_Ep068_guess_colour.json`, Drive 1K-qC7zxq_m-5LHQfYTLXV7FA8nbAxc0b); all 33 clips arrived (no failures, no Kokoro).
Voices per voices_fish.py ROLE map (unchanged: golu/mithu = "Girl kid" with role tags, bunny = "indian girl", kids = 2 takes).
Processing: fish_prep.py (trim + level) → tight.py (inner pauses >0.16 s → 0.13 s; tempo g2 1.12, c1 1.1, c2 1.08, c3 1.12, g3 1.15, s3 1.12, g4 1.12, g5 1.1, m1 1.12, m2 1.15, m4 1.1, m5 1.12)
→ kids68.py: Fish kids take B dropped words (k4 1.16 s vs A 2.6 s), so every kids line = take A + 25 ms doubled copy (−4 dB).
"तुम बताओ!" (p1) is one take re-used 3× (p1, p1b, p1c). Total voice 43.6 s; film 54.25 s (3 answer pauses of 1.2 s + Bunny's visible wait).
All lines 0.5–2.9 s, none silent. Cue sheet re-timed from the real durations (timing.py → cue_sheet_timing.json).
| id | seconds | role | line |
|---|---|---|---|
| g0 | 0.05–1.26 | golu | जादू का ब्रश! |
| g1 | 1.86–3.78 | golu | अरे! रंग कहाँ गए? |
| m1 | 3.88–6.15 | mithu | Colours gone! Colours gone! |
| g2 | 6.27–8.99 | golu | पहेली बूझो, रंग वापस लाओ! |
| c1 | 9.17–11.12 | golu | ऊपर देखो! आसमान का रंग? |
| p1 | 11.22–12.12 | golu | तुम बताओ! |
| a1 | 13.32–14.09 | golu | नीला! |
| e1 | 14.14–15.03 | kids | Blue! |
| s1 | 15.15–16.34 | golu | नीला आसमान! |
| m2 | 16.42–17.88 | mithu | Blue! Blue! |
| c2 | 18.06–20.21 | golu | गोल-गोल सूरज! इसका रंग? |
| p1b | 20.31–21.21 | golu | तुम बताओ! |
| a2 | 22.41–22.90 | golu | पीला! |
| e2 | 22.95–23.75 | kids | Yellow! |
| s2 | 23.87–24.87 | golu | पीला सूरज! |
| m3 | 24.95–26.33 | mithu | Yellow! Yellow! |
| c3 | 26.51–28.65 | golu | आम के पत्ते! इनका रंग? |
| p1c | 28.75–29.65 | golu | तुम बताओ! |
| b1 | 30.90–32.20 | bunny | मेरी बारी? मैं बताऊँ? |
| g3 | 33.00–34.81 | golu | हाँ, बनी! बताओ! |
| b2 | 34.93–35.44 | bunny | हरा! |
| e3 | 35.49–36.34 | kids | Green! |
| s3 | 36.46–38.79 | golu | हरे पत्ते! शाबाश, बनी! |
| m4 | 38.87–40.35 | mithu | Green! Green! |
| g4 | 40.55–43.38 | golu | सारे रंग वापस! रंग-बिरंगी टोपी! |
| m5 | 43.53–45.39 | mithu | Rainbow hat! Rainbow hat! |
| g5 | 45.59–48.40 | golu | चलो फिर से! नीला, पीला, हरा! |
| k4 | 48.46–50.63 | kids | Blue, yellow, green! |
| x1 | 50.83–52.07 | golu | कल फिर मिलेंगे! |
| k5 | 52.13–53.33 | kids | See you tomorrow! |
