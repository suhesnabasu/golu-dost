# 10 QA — Ep057 बारिश, जाओ ना! / Rain Rain Go Away (गोलू की कविता #16)

**Verdict: FAIL** — one MUST-FIX (Golu drifts ~50 px right after 13.5 s and stays there, so the loop jumps). It is a quick fix; everything else passes or is a nit. Re-render and re-check 0 / 13.8 / 53.95 after the fix.

Frames I checked: key_sheet, faces_sheet, plus my own crops in /tmp/claude-0/qa_{mithu,bunny,ears,ears2,ears3,wave,loop,pos,full}.jpg.

## Findings
1. **MUST-FIX — Golu position drift + loop jump (13.5 s → 54 s).** Golu's head centre is at x≈396 from 0 to 5.8 s (matches the storyboard). From 13.7 s on it is at x≈445–450 for the rest of the episode, including 53.7–53.95 s. So the loop cuts from x≈445 back to x≈396, a visible ~50 px pop on the hero. Bunny also differs by ~25 px between 53.95 and 0. Probable cause: the `#lean` rotation tweens with `svgOrigin:"0 0"` (lines 287/320/345/400) leave a translate offset after the sway ends at 13.5 s. The rotation goes back to 0 but the x offset stays. Fix: put the sway on a fresh wrapper using `transformOrigin`, or add `tl.set("#lean",{rotation:0,x:0,y:0,clearProps:"transform"},13.76)` (and the same at 21.76 and 36.9). Then confirm with `gsap.getProperty("#lean","x")` that Golu sits at 396 at 13.8, 30 and 53.95 s. Do the same check on `#rbunny` so Bunny ends where she starts.
2. **NICE — Recap pill धूप/Sun at the right edge (45.5–46.5 s).** When it pulses, its right edge reaches x≈925, right against the Shorts button column (x>930). Shift the 3-pill row 25 px left or cut the pulse scale to 1.05.
3. **NICE — Hindi wording mismatch (20.5–22 s).** The e4 card reads "फिर किसी दिन आना!" but the sung verse at 9.6 s (and the v2 card) is "फिर किसी दिन आओ ना!". Use the same line on both so kids can match it.
4. **NICE — Golu's ear crowds Bunny (19.8–21.6 s, English sway ±5°).** At the rightward peak, his right ear comes within ~20–30 px of Bunny's cheek. They don't overlap, but it is tight, and the drift in #1 causes most of it. Fixing #1 should clear it; otherwise cap the sway at ±4°.
5. **NICE — Mithu's cloud hat sits on his eye line (40.4–40.8 s).** The bottom of the cloud touches the top of his eye. Ep 55 bible rule: hats must clear the eye. Raise the hat 12–15 px (Mithu-local y).
6. **NICE — Sun half-hidden behind the card (35–37.5 s).** The sun's glow starts under the bottom-right corner of the "कोहरा, जाओ ना!" / "बादल टोपी!" cards, so its "start to glow" beat is partly hidden. Move the sun ~40 px down or right in that window.
7. **NICE — Mixed expression on the frame-1 / loop face (0 s and 53.7–53.95 s).** The brows are worried but the mouth is a smile curve, so it reads half-happy. A small flat or "o" mouth would make "Rain! oh no" read faster in the hook. Change both frames together so the loop stays matched.
8. **NICE — Ball beat in the caption zone (46.6–48 s).** The ball and Golu's feet sit at y≈1650–1720, inside the bottom caption/title overlay. The beat still reads from Golu's look and trunk point, so no change is needed unless the floor line moves anyway.

## Passed
- **On-model.** Golu v2 is periwinkle with pink ear insides, the orange scarf and yellow knot, the green zig-zag sweater and the pink striped cap with pom-pom. He is consistent in every frame. Bunny is white v2 with her paper crown, on her पीढ़ा at x≈800, clear of x 930. Mithu is the green v2 parrot, fully inside the left edge.
- **Hindi rendering.** No boxes or broken conjuncts/matras. गाएँ, उछालना, फड़-फड़ (nukta), मिलेंगे and the badge "गोलू की कविता #16 · Golu's Rhymes" all render. #16 is the correct next number after #15. The biggest card ends at x≈896, so nothing is cut off at the edges.
- **Faces stay clear.** Cards never cover a face. The fog is soft and white and stays behind the faces. The cloud is sleepy and cute, not scary. The drop lands on the pom-pom and slides off the cap, never near an eye, so it can't read as a tear.
- **Mouths match the cue sheet.** Golu talks on his lines. Bunny's mouth opens on b1, b2 and b3 (29.3–33.9 s, 46.7 s). Mithu's beak opens on m1, m4, m5 and m6.
- **Ear-fan gag (27.0–28.4 s).** The ears visibly flap ±30°, offset left and right. The fog wobbles.
- **Weather logic.** Rain → the cloud drifts off to the right → the rain stops → fog comes in from the left → Bunny's song, the sun glows and the fog exits right → sun and rainbow. The order is right and screen direction matches the storyboard.
- **Hook.** Frame 1 has rain, a grey sky, the worried face, the falling drop and the big "बारिश! / Rain!" card. The plop beat comes at 0.3 s.
- **Loop content.** Rain, the cloud, the hat off, the ball returned and the drop all come back, matching frame 1. The only mismatch is position (#1).
- **Audio.** The song measures −14.4 LUFS and −1.2 dBTP, within the Shorts target. Voice cues line up with the storyboard beats.
