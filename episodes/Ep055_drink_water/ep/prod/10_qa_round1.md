# Ep055 पानी पियो / Drink Water — Stage 10 QA (independent)

**Verdict: FAIL** (3 must-fix items; everything else is close to publishable)

Checked: storyboard, cue sheet, characters, bible rules, vet_full / vet_chars_1-2, 12 key frames, audio numbers.

## What works
- Devanagari is clean on every card (घूँट, बैठो, मिलेंगे, पियो, गिलास टोपी): no broken matras, no boxes. Cards sit at y≈390–600, inside the frame, and read well on a phone.
- On model: Golu is periwinkle with an orange scarf, yellow knot and green sweater; Bunny is white with her paper crown; Mithu is the green parrot. No glitches in limbs or eyes in any sampled frame.
- Every storyboard beat is visible. Safety holds: Bunny fills the glass at the tap and drinks from the glass, and nothing looks like choking.
- Loop: 46.9 s matches 0.1 s almost exactly (card, sweat drop, full glasses).
- Audio: −14.5 LUFS, LRA 2.4 and music ducked under speech are on spec.

## MUST-FIX
1. **Mithu's face is covered by the glass hat (5.1–18.0 s; key_6.8, key_12.5).** The upturned glass comes down past his eye and only the beak shows. The bible says no prop may cover a face, glasses especially. Raise the hat so his eye and brow stay fully visible (Mithu-local y about −260, or scale 1.1), or tilt it back as earlier hats were.
2. **Bunny's face is in the Shorts button column for the whole film (0–47 s).** On the 1080 frame her face spans x≈852–996 and her right eye sits at x≈940, past the 930 limit. Move her stool or rig about 60–70 px left (face right edge ≤ 930). The tap/glass-A layout may need to shift with her.
3. **Golu does not read as seated (whole film, worst at 0.1, 12.5 and 24.3 s).** His feet are planted on top of the पीढ़ा and his body is upright, so he looks like he is standing on the bench. The lesson is "बैठकर पियो / Sit first", and standing on furniture is a bad model for kids. Seat him with his bottom on the stool and his feet in front at floor level, or lower his body about 40 px with his feet down past the front edge.

## NITS
1. 0.0–0.5 s: the hook is weak. The storyboard says trunk up (−46°) with a thirsty face, but frame 1 shows a curled trunk and a smiling mouth. Open the mouth into a pant and lift the trunk so "प्यास लगी!" reads at a glance.
2. 37.0 s: the recap pills and the winter card cross-fade over each other, and the two Devanagari lines overlap for about 0.3 s. Fade the pills out before the card comes in.
3. 43.9–46.4 s: the wave barely shows because Golu's raised arm hides behind his head (known framing issue). Add a hop or head tilt, or use a lower side-wave.
4. 2.1–2.4 s: Bunny's snatch is very fast. One extra frame of the streak would help small kids follow it.
5. 32.5–41 s: Bunny holds her glass through the recap. That is fine, but the storyboard returns it to the shelf at 41 s, so check it is back on the shelf before the loop (it is at 46.9 s).
