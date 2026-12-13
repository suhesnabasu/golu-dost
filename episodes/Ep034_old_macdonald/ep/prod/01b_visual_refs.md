# Ep034 visual references (Stage 1b): Old MacDonald / Golu's Farm, animal sounds

References looked at (broad style families only; no character, logo or channel design to be copied):
- Stylised chibi farm/pet 3D packs: big heads, chunky readable silhouettes, opaque "soft clay / low-gloss plastic" materials, simple colour blocking. [cgtrader chibi pet collection](https://www.cgtrader.com/3d-model-packs/whimsical-wildlife-and-chibi-pet-collection), [stylised farmyard packs](https://www.cgtrader.com/3d-models/animal/mammal/10-stylized-low-poly-farmyard-animals-pack)
- Toddler 3D farm series design notes: rounded shapes, expressive eyes, warm palettes, soft edges, slow and predictable motion, no harsh contrast or busy backgrounds; sets = field, barn, pond, garden. [Whizzy Studios – Teddy's TV](https://www.whizzystudios.com/teddys-tv)
- Our own bible: the Ep13/19/31 glossy heads, the Ep19/31 frosty backyard, and Oonie (oonie.py). These are the main reference, because continuity beats novelty.

## Style traits to apply
1. **Soft-3D by gradients, not outlines.** Every animal head and the haystack uses a 3-stop radial gradient (light at top-left 30%/25%, base, deep shade at the rim), plus `f3d` on hero characters only. No strokes, except that animals may take a 2 px darker same-hue edge at 30% opacity when they sit against the hay.
2. **One specular "candy" highlight per form:** a white ellipse at 55–70% opacity, top-left, ~18% of the form width, plus a tiny secondary dot. Muzzles, beaks and noses get their own small highlight so they read as glossy toys.
3. **Palette (winter-farm, saturated but soft):**
   - Sky #a9cdee → #f3f7ff · haze band #ffffff @ 35% · hills #c6d3ec / #a7b6dc (blurred 6–8 px)
   - Grass #cfe3b0 → #a9c98a, frost specks #ffffff @ 70%
   - Haystack gold #ffe08a → #f2b843 → #c98a2b, straw strokes #fff1b8, frost cap #f4f9ff
   - Cow cream #fff6e6 / spots #8a5a3c / muzzle #ffc2c2 → #f19aa5 / horns #f3e6c8 / bell #e9b949 on ribbon #e8434f
   - Duck #ffe66b → #ffc928 / beak #ffa53a → #f07b1c · Puppy #f2d3a2 / ears #9a6438 / nose #3b2a2a
   - Oonie wool #6d7299 / #3f4363 (never black), face #f6e4cc
   - **Per-animal sound-bubble colours** (same hue family as the animal): cow #ff9db0, duck #ffcf3a, puppy #c98a52, sheep #9aa3e0. Text white with a #3b2f63 stroke (Baloo 2).
4. **Eyes:** large ovals in deep plum #2b2340 (never pure black) with 2 catch-lights (big top-left, small bottom-right). Eyes sit low on the face (baby proportions: eye line at ~55% of head height). Blink every 3–4 s, and squint-happy closed eyes (∩) on each "sound" beat.
5. **Mouths are the "sound shapes":** the open mouth matches the sound. Cow "म्बाँ/moo" = round O, duck "quack" = beak opens wide (upper + lower halves), puppy "भौं/woof" = square-ish open with pink tongue, Oonie "मैं" = small wide oval. Each sound pops with the head squashing 0.92 / stretching 1.08 on the beat.
6. **Lighting:** a low warm winter sun at top-right (keep it out of the watermark box), key light warm #fff2d6 from upper-right, cool rim #cfe0ff on the left edges, and a soft contact shadow under every body (ellipse rgba(60,70,90,.18), blur 6). No hard cast shadows.
7. **Background detail is low and Indian-village specific:** haystack (पुआल), hay bale, wooden fence, a clay water trough (नाँद), a charpai at the edge and a small hand-painted "खेत / Farm" board. Far layer blurred, mid layer soft, characters sharp (3 depth planes). At most 2 hero props on screen besides the characters. This identity (no red Western barn or silo) keeps us distinct from big-channel farm looks.
8. **Framing for 9:16 (1080×1920):** keep faces inside y 560–1480. The top 0–400 px is for the series badge, watermark and word card. Keep the bottom 1500+ px and the right column x > 930 (y 1000–1700) free of faces and text (Shorts UI). One animal pops up at a time from behind the haystack crest (head centre ~y 1305, clip y < 1440, as in the bible). Sound bubbles go above and left of the speaker, max 700 px wide, centred near x 450.
9. **Motion = rhythm:** each animal enters on a downbeat (y-pop with overshoot 1.06 → 1.0), its sound word bubbles out on the next beat, and Mithu echoes on the following two beats. Everything idles with a gentle 2-beat bounce, there are no fast cuts, and the camera stays fixed or pulses only (no push-ins if Mithu sits on a roof edge).
10. **Recap layout:** 4 pills in a 2×2 grid, each with the animal's mini head, Hindi word over English word, and the sound in that animal's colour. All icons are inline SVG (no emoji glyphs in Baloo 2).

## Avoid
- Any look-alike of Cocomelon (JJ-style baby, its farm/family designs), ChuChu TV, Little Baby Bum, Peppa, Bluey or Super Simple characters. No copying of a specific channel's farmer, barn, tractor, or animal designs.
- McDonald's associations: no red + yellow "M", no golden arches, no burger/fries props. Spell it "MacDonald" and don't show a farmer character named on screen.
- Realistic fur/feather textures, uncanny realistic eyes, scary or loud animal faces (no bared teeth; the puppy smiles with its tongue out).
- Pure black (#000) anywhere, neon saturation, busy patterned backgrounds, more than 5 characters on screen.
- Holding or grabbing animals. Kindness rule: look and wave, "प्यार से बोलो".
