# 08 Voices — Ep053
- Fish Audio S2.1 Pro via the Drive drop-box: job `tts_job_Ep053_deck_halls.json` (28 lines → 37 takes, kids lines ×2) uploaded to the public folder
  (Drive id 1DJVRYDlf63UTPstY8Jm7gsByJ4NcK6HR) at 14:12 IST; done.txt 37/37 ok, all wavs fetched with buffer_post.fetch_tts in ~3 min. **No Kokoro.**
- Same voice per role as every episode (voices_fish.py ROLE map).
- voices.py (Ep49 method): trim silences, loudnorm, tempo-fit the 8 sung lines to the 2-s bar (1.85–1.92 s), kids = word-matched mix of both takes or best take + pitched double.
  v4 take needed x1.45 → replaced by the v2 take (same refrain words, natural tempo). r7 was cut for length (not used).
- Listen-check by numbers: every line 0.59–2.34 s, none silent. Cue sheet re-timed from the real durations (timing.py → timing.json). DUR 50.75 s.

| id | start | end | role | text |
|---|---|---|---|---|
| h1 | 0.35 | 1.06 | golu | पूं-पूं! |
| m1 | 1.45 | 3.04 | mithu | Holly hat! Holly hat! |
| g1 | 3.19 | 5.52 | golu | क्रिसमस की सुबह! चलो, गाएँ! |
| v1 | 6.05 | 7.95 | golu | घर सजाओ, पेड़ सजाओ! |
| v2 | 8.05 | 9.90 | kids | फ़ा-ला-ला-ला-ला, ला-ला-ला-ला! |
| v3 | 10.05 | 11.94 | golu | चमके तारा, घंटी बोले! |
| v4 | 12.05 | 13.90 | kids | फ़ा-ला-ला-ला-ला, ला-ला-ला-ला! |
| b1 | 14.50 | 15.86 | bunny | मेरी बारी? मेरा तारा लगाऊँ? |
| g2 | 16.81 | 18.45 | golu | हाँ, बनी! लगाओ! |
| g5 | 19.60 | 21.69 | golu | शाबाश, बनी! बत्ती! |
| e1 | 22.55 | 24.46 | kids | Deck the halls with boughs of holly, |
| e2 | 24.55 | 26.40 | kids | Fa-la-la-la-la, la-la-la-la! |
| e3 | 26.55 | 28.46 | kids | 'Tis the season to be jolly, |
| e4 | 28.55 | 30.41 | kids | Fa-la-la-la-la, la-la-la-la! |
| m2 | 30.70 | 32.62 | mithu | Fa-la-la! Fa-la-la! |
| g3 | 32.77 | 34.49 | golu | हा-हा! मिठू भी गा रहा है! |
| r1 | 34.84 | 35.57 | golu | पेड़! |
| r2 | 35.65 | 37.06 | mithu | Tree! Tree! |
| r3 | 37.20 | 37.81 | golu | तारा! |
| r4 | 37.89 | 39.42 | mithu | Star! Star! |
| r5 | 39.56 | 40.15 | golu | बत्ती! |
| r6 | 40.23 | 41.68 | mithu | Lights! Lights! |
| g4 | 41.98 | 43.40 | golu | क्रिसमस मुबारक! |
| k1 | 43.46 | 45.00 | kids | Merry Christmas! |
| x1 | 45.30 | 46.59 | golu | बनी का तारा कहाँ है? |
| x2 | 47.59 | 48.80 | golu | कल फिर मिलेंगे! |
| x3 | 48.88 | 49.48 | kids | Again! |

Event times: spring 0.65, shaft 5.057, V0 6.0, tap 14.096, nod 16.059, hang 18.999, lights 19.449, E0 22.5, pause 46.589, wipe 49.63, DUR 50.75
