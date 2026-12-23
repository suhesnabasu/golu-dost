# Ep50 — Visual references for slapstick (Stage 1b)

Target look: **glossy soft-3D preschool**, meaning rounded volumes, soft gradients, a big specular highlight, soft contact shadows and candy colours. These are style traits only. Nothing is copied from any existing show's characters. All values assume **30 fps**, 1080×1920 vertical.

## Style traits

1. **Squash & stretch (soft, never rubbery-gross)**
   - Balloon impact: squash to **scaleY 0.70 / scaleX 1.25** for 2 frames, rebound stretch **scaleY 1.15 / scaleX 0.90** for 2 frames, settle with 1–2 small overshoots over ~6 frames. Keep the volume roughly constant (sx·sy ≈ 0.9–1.0).
   - Golu's head on a BOING: a light squash **0.92 / 1.06** for 3 frames. The ears flap outward (rotate ±18°) and settle with overshoot over 8 frames.
   - Bunny's zip: stretch along the motion direction **1.3×** for 2–3 frames, then a hard stop with squash **0.85**.
   - Pivot squash at the contact point (the bottom of the balloon, the top of the head), not the centre.

2. **Anticipation → action → hold (timing at 30 fps)**
   - Anticipation: **6–10 frames** (a crouch or inhale; Golu's cheeks puff on a 10-frame ease-in).
   - Action: **3–6 frames** (fast; the balloon launch uses 4 frames of travel with speed lines).
   - Hold after the payoff: **12–20 frames** so 2–4-year-olds can register it.

3. **Take / double-take**
   - Simple take: freeze **8 frames** → eyes widen (pupils shrink by 20%) over 3 frames → hold **10 frames**.
   - Double-take: glance at the object (6 f) → look away (6 f) → snap back with a head stretch upward 1.1× (3 f) → eyes pop to 1.3× size (2 f) → hold 12–15 f. Add a "boing" SFX on the snap.
   - Look to camera (shared joke): **20–30 frames** hold, with a slow blink at frame 10.

4. **Impact stars & bonk graphics**
   - 4–6 small **rounded 5-point stars** (soft corners, radius ≈ 30% of the point length) in yellow/white that burst out radially over 6 frames, then fade and shrink over 8 frames. Keep them **friendly, not dizzy**: no circling-stars "concussion" halo.
   - A soft white **"puff" ring** (an expanding circle stroke, 60% → 0% opacity over 8 f) at the contact point.
   - Sound-word card pops in **with the impact frame**: scale 0 → 1.15 (3 f) → 1.0 (3 f), slight tilt ±6°, held 20–24 f, then pop out over 4 f. Hindi on top, English below, both in chunky rounded type with a 6–8 px dark outline and a soft drop shadow.

5. **Speed lines & motion trails**
   - 3–5 rounded tapered lines (stroke 6–10 px, round caps) behind fast objects, 40–60% opacity, life **4–6 frames**.
   - For the pinball beat, add a faint **ghost trail** (2–3 copies at 30% / 15% opacity, 2 f apart) instead of motion blur.
   - Bunny's zip leaves a small dust or leaf-swirl puff (2–3 soft circles).

6. **Easing**
   - Floating balloon: slow sine bob (±12 px, 60-frame period) plus a gentle 3° rotation sway. The string follows with a 4-frame lag (secondary action).
   - Gravity and falls: ease-in. Rebounds: ease-out with **back/elastic overshoot** (overshoot about 10–15%).
   - Never linear, except speed-line travel.

7. **Soft-3D rendering in SVG**
   - Each body is a radial gradient from a light top-left (+25% lightness) to the base colour to a slightly darker rim (−15%), plus a **white specular blob** (ellipse, 70% opacity, blur 2–4 px) at 10–11 o'clock.
   - Soft **contact shadow** under each character and the balloon: an ellipse in #1B1F3B at 18–25% opacity, blurred 6–10 px. It scales with height, so a higher balloon gives a smaller, lighter shadow. This sells the bounce.
   - Thin or no outlines; when used, darker same-hue outlines (not black) at 3–4 px.

8. **Colour palette (bright soft-3D, dusk New Year lane)**
   | Use | Hex |
   |---|---|
   | Golu body (periwinkle) | `#8E9BEF`, highlight `#B9C2FF`, shade `#6A77D1` |
   | Golu scarf (orange) | `#FF8A3D` |
   | Balloon hero (orange-coral, contrasts with periwinkle) | `#FF6B4A`, highlight `#FFB199` |
   | Extra balloons | pink `#FF7EB6`, lime `#9BE15D`, sunny `#FFD23F` |
   | Dusk sky gradient | top `#3B3F8F` → mid `#7A5CC7` → horizon `#FFB38A` |
   | String-light bulbs | `#FFE066`, `#FF8FA3`, `#7FE7FF`, `#B4F27A` (with a soft glow, 30% opacity, blur 8) |
   | Ground/lane | `#C9A98A` with a warm shade of `#A88468` |
   | Impact stars | `#FFE45C` with a `#FFFFFF` core |
   | Card text fill / outline | `#FFFFFF` / `#2B2A5E`; accent word in `#FFD23F` |
   | Chunmun lilac / mittens | `#C9B6F2` / `#E63946` |
   | Mithu green / party hat | `#3CCB6B` / hat stripes `#FF7EB6` + `#FFD23F` |
   Keep the background mid-dark and slightly desaturated so characters and the balloon pop out. Contrast between the hero prop and the background should be at least 3:1.

9. **Camera framing (vertical 9:16)**
   - Frame 1 hook: a **medium close-up** of Golu's head plus the balloon, filling the upper-middle 60% (above the Shorts UI zone at the bottom ~20% and clear of the right-side buttons).
   - Gag beats: a **medium-wide** with all actors in a single horizontal band at mid-height. The pinball path should read as a clear zig-zag.
   - Upward launch: a quick **tilt-up / push** (camera y-shift of 300–400 px over 12 frames, ease-in-out), then a hold on the empty sky for 15 f. That silence is the comedy beat.
   - A small camera shake on impacts: **±6 px, 4 frames**, decaying. No big shakes.
   - Keep sound-word cards in the upper third and away from faces.

10. **Reaction acting (silent clarity)**
    - Big readable mouths: an "O" gasp, a wide open-mouth laugh, a squiggle "uh-oh" mouth. The eyes do most of the work.
    - Laugh cycle: a 2-pose bounce (body up 8 px / down) every 6 frames with a closed-eye happy squint.
    - The ending group laugh should include **every** character, so nobody is the butt of the joke.

## Avoid
- Pain cues: no tears, no bumps or bruises, no dizzy circling stars, no "ouch" faces, no flattened-pancake squash of a character.
- **Balloon popping**: no loud bangs or burst shards, which are startling and model a choking hazard.
- Strings or yarn near necks. Faces covered for more than a few frames.
- Mean laughter or pointing at a friend. Hitting a friend (swats go to the object only).
- Strobing or flashing lights faster than 3 Hz (the string lights should twinkle slowly, at most about 2 blinks per second).
- Harsh pure black (#000) shadows or outlines, neon oversaturation across large areas, and busy backgrounds behind gags.
- Gross-out humour, scary sudden darkness, very long silent holds (>1 s) without any motion or sound.
- Copying any existing show's character designs, logos or signature poses; Santa or religious Christmas iconography (left to the morning slot).
- Complex cloth simulation. Fake it with rigid shapes plus scale and skew.
