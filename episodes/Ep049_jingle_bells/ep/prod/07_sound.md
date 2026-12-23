# 07 Music & sound design — Ep049
- Song: music_gm.make_song seed **337**, prog_id 0, 120 bpm (beat 0.5 s), our OWN melody. Seed chosen after checking the xylophone melody for repeated-note runs
  (seed 307 had A-A-A + long note figures, too close to the known Jingle Bells rhythm → rejected; 337 = max run 2, arpeggio shape). Golu theme motif kept by music_gm.
  Chimes at v1, e1, the bell ring, recap, finale (x2). Instrument colours: xylophone/bass (Golu), glockenspiel, kit.
- Ducking: music .55 under the hook dialogue (0–k1), .45 from b1 to the ring, .6 under the twist, .3 during the viewer pause; voices always on top
  (envelope duck 70 %), mix loudnorm −14 LUFS / −1 dBTP.
- SFX (bundled HyperFrames library, Pixabay licence; no bell sample exists → small bells = "ping" at 0.05–0.065 on each beat of v1/v2/e1/e2, big bell = "chime" .3):
  pop@0.54(0.22), click-soft@0.56(0.2), whoosh-short@2.07(0.16), pop@2.54(0.24), sparkle@2.56(0.18), ping@4.65(0.08), whoosh@6.71(0.2), ping@8.5(0.05), ping@9.0(0.065), ping@9.5(0.05), ping@10.0(0.065), ping@10.6(0.05), ping@11.1(0.065), ping@11.6(0.05), ping@12.1(0.065), ping@22.05(0.05), ping@22.55(0.065), ping@23.05(0.05), ping@23.55(0.065), ping@24.05(0.05), ping@24.55(0.065), ping@25.05(0.05), ping@25.55(0.065), sparkle@14.9(0.16), click-soft@16.6(0.14), click-soft@16.82(0.14), click-soft@18.21(0.2), click-soft@18.53(0.18), chime@20.93(0.3), sparkle@20.98(0.16), whoosh@22.2(0.16), whoosh-short@23.0(0.07), whoosh-short@24.6(0.07), whoosh-short@26.2(0.07), whoosh-short@27.8(0.07), whoosh-short@29.4(0.07), pop@30.66(0.16), sparkle@33.93(0.18), pop@35.73(0.2), pop@37.97(0.2), pop@39.74(0.2), click-soft@45.2(0.2), click-soft@45.55(0.2), whoosh-cinematic@47.88(0.22), whoosh-short@48.23(0.14), pop@48.73(0.16)
- Events: plop 0.3, shake 1.92, hat 2.54, go 6.713, V0 8.5, tap 16.598, nod 18.214, ring 20.926, E0 22.0, fast0 21.6, fast1 30.009, look 30.659000000000002, pause 45.003, wipe 47.929, loop 48.929, DUR 49.5

## Cue sheet (real Fish durations)
| id | start | end | role | line |
|---|---|---|---|---|
| h1 | 0.62 | 1.80 | golu | अरे! बर्फ़! |
| m1 | 2.64 | 4.25 | mithu | Snow hat! Snow hat! |
| g1 | 4.40 | 6.61 | golu | बैठो, पकड़ो! चलो… फिसलो! |
| k1 | 6.71 | 8.01 | kids | Hold on! Slide! |
| v1 | 8.50 | 10.40 | golu | टन-टन घंटी, टन-टन घंटी! |
| v2 | 10.60 | 12.36 | kids | बजती जाए, आहा! |
| v3 | 12.50 | 14.45 | golu | बर्फ़ पे फिसलें, हँसते जाएँ! |
| v4 | 14.60 | 16.35 | kids | बर्फ़ की गाड़ी, वाह! |
| b1 | 16.95 | 18.11 | bunny | मेरी बारी? मैं बजाऊँ? |
| g2 | 18.76 | 20.83 | golu | शाबाश, बनी! बजाओ! |
| e1 | 22.05 | 23.97 | kids | Jingle bells, jingle bells, |
| e2 | 24.05 | 25.79 | kids | jingle all the way! |
| e3 | 26.05 | 27.94 | kids | Oh, what fun it is to ride |
| e4 | 28.05 | 30.01 | kids | in a one-horse open sleigh! |
| m2 | 30.36 | 33.58 | mithu | One-elephant open sleigh! One-elephant open sleigh! |
| g3 | 33.73 | 35.43 | golu | घोड़ा नहीं, हाथी! |
| r1 | 35.78 | 36.61 | golu | घंटी! |
| r2 | 36.69 | 37.94 | mithu | Bell! Bell! |
| r3 | 38.02 | 38.51 | golu | बर्फ़! |
| r4 | 38.59 | 39.71 | mithu | Snow! Snow! |
| r5 | 39.79 | 40.40 | golu | फिसलो! |
| r6 | 40.48 | 41.95 | mithu | Slide! Slide! |
| r7 | 42.07 | 43.43 | kids | Bell, snow, slide! |
| x1 | 43.73 | 45.00 | golu | तुमने बर्फ़ देखी है? |
| x2 | 46.00 | 47.09 | golu | चलो, फिर से! |
| x3 | 47.14 | 47.83 | kids | Again! |
