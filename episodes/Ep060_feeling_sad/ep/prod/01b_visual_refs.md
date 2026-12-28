## 1b Visual refs: Ep060 feelings story, "it's okay to feel sad" (style only; no characters copied)

**Setting:** a cosy indoor playroom and drawing corner on a winter evening, lit by a lamp. The house style is unchanged: soft-3D plush with the `f3d` filter, no outlines, a soft contact shadow under every character, and a bilingual caption band at the top.

**Sources reviewed:**
- Animation Mentor's "animating sadness" article: start in the eyes, slow down, add a brief "processing" beat in the brows, shrink the posture, don't overact.
- Expression guides (Tuts+ cartoon fundamentals, Bardot Brush, the CUNY expression guide): the inner brows lift, the upper lids lower, the mouth corners go down.
- The Expressive Ears trope: droopy ears read as sad.
- Colour-script references (Blender Studio, WKU colours-in-animation): gradual shifts build a mood without the audience noticing, and colour "bridges" carry from one scene to the next.
- PBS Kids feelings guidance in general: name the feeling, say "it's okay", feelings pass, a squeeze or hug helps, you'll feel better again.
- Kids'-room lighting articles: layered lamps, a focused desk lamp for drawing, a warm dim glow in the evening.

### Style traits for this episode

1. **Palette: warm lamp key (the default for the whole episode).**
   - Lamp glow core #FFD27A, falling off to #FFB45C.
   - Wall #F6E2C4 with a warm shadow #E3B98E.
   - Wooden floor #C98A5A, rug #E86A5A with #F7C548 stripes.
   - Cushions #7FC8C0 and #F49AC1.
   - Window: night-blue sky #2E4A7A, with a few soft stars #FFF3C4 and the tint of falling snow #DCE8F5 outside (cosy contrast, never dark inside).
   - Shadow tint #8C6FA8 at 20–30% opacity.
   - Accents: Golu's scarf #FF8A2A. Crayons in red #F0524F, yellow #FFC93C, blue #4AA3F0 and green #6CC26A.

2. **Palette: "sad" wash (a beat of about 3–5 s, never a whole scene).** Lay a full-frame overlay of #8FA8D8 in *multiply* or *soft-light* at 15–22% opacity over the background only, plus a slight desaturation (about −20%). The lamp core drops to about 70%. Characters keep their own colours, so Golu never turns grey or blue. Fade in over 0.8–1.0 s and fade out over 1.2 s. The room should stay obviously cosy; this is a mood tint, not night.

3. **Lighting.**
   - One warm key from the table or desk lamp (screen left, about 1/3 up), with a soft radial glow (an `feGaussianBlur` blob).
   - A gentle cool fill from the window side (screen right, #BFD3F0 at low opacity).
   - A warm rim on the character edges facing the lamp.
   - Soft, blurred contact shadows only, with no hard cast shadows.
   - Recovery: the key brightens about 15% and warms (shift toward #FFC966), and a soft golden bloom expands from the hug point.

4. **The sad expression on a big-eyed glossy face (gentle, not distressing).**
   - Brows tilt *up in the middle*, with the inner ends raised.
   - Upper lids lower about 25–35% so the eyes look heavy-lidded. A slightly raised, curved lower lid makes the eyes "glisten".
   - Add a second, smaller specular dot so the eye looks wet. Pupils look down and away.
   - The mouth is a small downturned curve or a tiny wobble, never an open wail.
   - Golu's ears droop and fold back slightly, his trunk hangs low and curls inward, his head tilts down about 10–15° and his shoulders round. His scarf knot can sag a little.
   - **Tear:** one single small tear (#BFE6FF with a white highlight) forms at the lower lid, slides a short way and *stays on the upper cheek*. It never drips, streams or pools. Remove it during the hug, wiped by a friend's paw or wing, or fading out.
   - The bunny's long ears flop down. The parrot's head feathers flatten and he tucks his wings.

5. **Motion and timing for the sad beat.**
   - Follow the sequence eyes, then brows (a 6–8 frame "processing" hold, looking at the broken crayon), then mouth, head, shoulders.
   - Slow everything down: eased moves about 1.5× longer than normal, gentle 2–3 s breathing loops (a small chest rise), and no squash-and-stretch bounces.
   - Hold about 1 s on the close-up so a child can read the face.
   - The music drops to a soft, slower solo (a xylophone or celesta line in a minor-ish or suspended key, still sweet) and recovers to the bright major Golu motif.

6. **The friend notices, the hug, the recovery.**
   - The friend's approach is slow and soft, with a head tilt and a concerned look (brows also up-middle, but smaller).
   - Hug: the characters overlap with a slow squeeze (scale 1.0 → 1.04 → 1.0 over 1 s), eyes close in contentment, and a couple of small hearts or sparkles (#FFE08A, #FFB3C7) drift up.
   - At the same time the sad wash lifts, the lamp warms and brightens, and a radial golden bloom appears.
   - Happy twist (the broken crayon makes two crayons, or a new drawing): return to normal bounce timing, a sparkle burst of 4–6 small stars, and the smiles come back. Bright eyes with a full specular highlight and ears perked up.

7. **Framing (9:16, 1080x1920).**
   - The top ~15% (0–290 px) is the caption band: keep it clear of faces and key props, and let it sit on the calm wall area.
   - Keep the bottom ~20% free of key action.
   - The drawing table sits in the middle third. Use a medium two-shot for play, a slow push to a close-up on Golu's face for the sad beat (eyes at about 40% of frame height), a close-up insert of the broken crayon in his trunk, and a wider medium shot for the hug so both characters fit.
   - Use one hero prop at a time: the crayon or the drawing.

8. **Background detail level.**
   - Low to medium detail, slightly less saturated and lower in contrast than the cast, with 3 layers for gentle parallax.
   - Back layer: the wall with the window (snow outside), a toy shelf with simple blocky toys, and a couple of kid drawings pinned up (simple shapes, no text).
   - Mid layer: the lamp, the drawing table and the paper.
   - Front layer: the rug and a soft blurred cushion edge.
   - Room for an optional fairy-light garland as warm dots (static or slow glow, no blinking).

### Avoid
- Copying any show's characters, designs, sets, songs or catchphrases (Daniel Tiger, Bluey, Inside Out and others were researched for *principles only*).
- Harsh crying: open-mouth wailing, streaming or dripping tears, puddles, sobbing shakes or red puffy eyes.
- Darkness: no dimming the room to night, no black vignettes, no grey or blue-tinted characters, and the sad wash never goes above 22%.
- Flashing, strobing or blinking lights. Lamp and fairy-light changes are slow fades only.
- Abrupt cuts or camera shake on the sad beat.
- Lingering on sadness for more than about 5 s.
- Anyone being blamed or scolded for the broken crayon.
- Outlines or cel-shading, harsh plastic specular, cluttered rainbow backgrounds, realistic textures.
- Text inside the background art.

### Sources
- https://animationmentor.com/blog/the-6-basic-emotions-animating-sadness-with-tim-ingersoll
- https://design.tutsplus.com/articles/cartoon-fundamentals-create-emotions-from-simple-changes-in-the-face--vector-16278
- https://bardotbrush.com/how-to-draw-a-sad-expression/
- https://openlab.citytech.cuny.edu/woolley-comd2313fa17/files/2016/12/ExpressionGuide.pdf
- https://tropedia.fandom.com/wiki/Expressive_Ears
- https://la.disneyresearch.com/wp-content/uploads/Designing-Animated-Characters-for-Children-of-Different-Ages-Paper.pdf
- https://studio.blender.org/blog/color-scripting/
- https://people.wku.edu/joon.sung/edu/anim/3d/theory/color_anim.html
- https://www.pbs.org/parents/thrive/daniel-tigers-neighborhood-songs-for-every-kind-of-meltdown
- https://www.pbs.org/video/daniel-tigers-neighborhood-a-hug-helps-when-you-feel-sad
- https://markslojd.com/blogs/lighting-tips-guides/create-a-dreamy-kids-room
- https://www.livingetc.com/us/ideas/how-to-make-a-kids-room-cozier
