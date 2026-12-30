# Ep64 — Golu Masti #3 "The Seesaw Garland" — Visual references (Stage 1b)

Target look: **glossy soft-3D preschool** (house style option G on top of the `f3d` soft-3D base): rounded volumes, soft gradients, a specular highlight, soft contact shadows, candy colours, and bold outlines only on gag moments. These are broad style-family traits only, with no character, design or gag copied from any show. All values assume **30 fps**, 1080×1920 vertical. This reuses the Ep50 timing table, adjusted for a hanging/drooping prop instead of a bouncing one.

## Style traits

1. **Palette — dusk front yard, New Year eve-eve (warm prop on a cool set)**
   | Use | Hex |
   |---|---|
   | Dusk sky gradient | top `#3B3F8F` → mid `#7A5CC7` → horizon `#FFB38A` |
   | Teal gate (existing) | `#2BB3A8`, highlight `#6FE0D4`, shade `#1D8077` |
   | Marigold flowers (alternate) | orange `#FF8C1A` / saffron `#FFB020` / yellow `#FFD23F`; petal-edge shade `#E06A00` |
   | Garland string + mango-leaf accents | string `#8A5A2B`, leaves `#3FA34D` / `#2E7D3A` |
   | Golu body / scarf | `#8E9BEF` (hl `#B9C2FF`, shade `#6A77D1`) / scarf `#FF8A3D`. Give the scarf a deeper `#E8662A` edge so it doesn't merge with the marigolds |
   | Bunny / Mithu | per character sheet; Mithu green `#3CCB6B`; hat #57 = the same marigold hexes |
   | String-light bulbs | `#FFE066`, `#FF8FA3`, `#7FE7FF` (glow 30%, blur 8, twinkle ≤2 Hz) |
   | Ground | `#C9A98A` / shade `#A88468`; contact shadow `#1B1F3B` @ 20% |
   | Cards | fill `#FFFFFF`, outline `#2B2A5E` 6–8 px, accent word `#FFD23F` |
   Keep the background mid-dark and slightly desaturated. The orange garland is the brightest thing on screen, with at least 3:1 contrast against the gate and sky.

2. **Lighting**
   - One warm key light from the upper-left (sunset / string lights) plus a cool **rim light** (`#9FB4FF` at 40%) on the right edges of characters so they separate from the dusk sky.
   - Each marigold is a radial gradient (light centre `#FFE08A` → base → darker edge) plus a tiny white specular dot. This "pom-pom ball" read is cheap and looks 3D.
   - Contact shadows scale with height (Golu on tiptoe = a smaller, lighter shadow). Never apply `f3d` to text.

3. **Eye conventions (the main silent-acting tool)**
   - Big glossy eyes: a dark pupil `#2B2A5E` (not black), 2 white catchlights (large upper-left, small lower-right).
   - Surprise: pupils shrink by 20% and the whites grow 1.2× (3 f). Happy laugh: closed upturned arcs. "Uh-oh": eyes slide sideways to camera, brows tilted up in the middle.
   - Look to camera: a 20–30 f hold with one slow blink at frame ~10, which invites the kid into the joke.

4. **Framing (9:16)**
   - Frame 1: a **medium close-up** of Golu's head, trunk and garland end in the upper-middle 60%. Keep it clear of the bottom ~20% (Shorts UI) and the right-side button column.
   - Gag beats: a **medium-wide** with the gate posts at left/right thirds and the garland's sagging curve as the central "smile/frown" shape. The silhouette must read at thumbnail size.
   - Beat 3 sling-off: a quick push-in (scale 1.0 → 1.12 over 10 f) on the draped Golu, then hold. The twist uses a gentle tilt-up to the gate-arch hook as Mithu flies up.
   - Cards go in the upper third, tilted ±6°, never over faces.

5. **Timing of takes (30 fps)**
   - Anticipation 6–10 f (tiptoe stretch, cheeks puff) → action 3–6 f (flop / slip / swoosh) → **hold 12–20 f** so 2–4-year-olds register it.
   - Garland flop: the end falls with ease-in over 6 f, then **swings like a pendulum** with 2 decaying overshoots (±14°, ±6°) over 14 f, with secondary-action flowers lagging 2 f behind.
   - Bunny's "skipping-rope" garland: a sine bob that speeds up from a 20 f period to 10 f over 3 cycles, then both ends slip on a beat.
   - Double-take on the draped Golu: glance (6 f) → away (6 f) → snap back with a 1.1× head stretch (3 f) → eyes pop 1.3× (2 f) → hold 15 f.
   - A new beat every 2–3 s. No silent hold over 1 s without motion or SFX.

6. **Squash & stretch / soft physics**
   - Golu on tiptoe: body stretch scaleY 1.08 / scaleX 0.95 with a ±3° wobble at a 12 f period. On the drape landing: a light squash of 0.94 / 1.05 for 3 f, plus a petal puff (5–6 orange dots that pop out and settle).
   - Garland droop: animate the quadratic **control point**; re-place flower circles at precomputed t-values (0, 1/13 … 1) each frame. Don't simulate cloth.

7. **Gag graphics**
   - Speed lines: 3–5 rounded tapered strokes (6–10 px, round caps, 50% opacity, 4–6 f life) on flops and the swoosh.
   - Impact accent: a soft white puff ring (60% → 0% over 8 f). Use small rounded yellow stars `#FFE45C` only on the "ता-दा!" pose (celebration stars, not dizzy stars).
   - Card pop: scale 0 → 1.15 (3 f) → 1.0 (3 f), hold 20–24 f, pop out over 4 f. Hindi on top, English below.

8. **Group laugh ending**
   - Every character does a 2-pose bounce (up 8 px every 6 f) with squint-closed eyes and open "D" mouths. Golu still wears petals and Mithu wears his hat #57 marigold ring, so the joke is shared.

## Avoid
- Fire, diyas, sparklers, firecrackers, loud bangs or flashes (and any strobing over 3 Hz from the string lights).
- Ladders, stools, climbing the gate or swinging on the gate. Golu only reaches on tiptoe.
- A garland or strands around any **neck**, or covering faces for more than a few frames. The drape goes over the back and ears only. Hat #57 sits on top of the head.
- Pain cues: tears, bumps, dizzy circling stars, flattened-pancake squash. No laughing *at* anyone.
- Religious puja framing (no idols, aarti or kalash); the toran is shown as simple home décor.
- Pure black `#000` outlines/shadows, neon oversaturation over large areas, busy backgrounds behind the gag.
- Copying any existing show's characters, designs, signature poses or music.

## Sources
- [Blender Studio – Sprite Fright: the illusion of simplicity](https://studio.blender.org/blog/sprite-fright-the-illusion-of-simplicity)
- [Blender Studio – Pets expression sculpting](https://studio.blender.org/blog/pets-expression-sculpting/)
- [Animation Magazine – Designing stand-out animated characters](https://animationmagazine.net/2023/01/the-art-of-designing-stand-out-animated-characters)
- [Buck – Cartoonito Beepers (preschool soft-3D)](https://buck.co/work/cartoonitos-beepers)
- [Buck – Snap Holidays (soft-3D winter)](https://buck.co/work/snap-holidays)
- [Maxon – Making of "Short and Sweet" (furry winter character)](https://www.maxon.net/en/article/making-of-short-and-sweet)
- [CGTrader – cozy winter animal characters collection](https://www.cgtrader.com/3d-model-collections/cozy-winter-animal-characters-3d-collection)
- [Studio Matrx – festive front-door toran ideas](https://www.studiomatrx.org/decoration-ideas/festive-decor/festive-front-door-toran)
- [StudyRaid – Boarding for comedy and timing gags](https://app.studyraid.com/en/read/103627/4638250/boarding-for-comedy-and-timing-gags)
