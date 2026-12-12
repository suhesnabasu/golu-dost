# Ep33 — Stage 1b Visual references (style traits only)

Chosen idea: "आओ, साथ खेलो! / Come, Play With Us!" — the Ep28 LANE (brick wall + Humpty, charpai + rajai, haystack)
re-lit at WINTER GOLDEN HOUR, 1080x1920 vertical.
Searched families: soft-3D preschool cartoon lighting (pastel, rim light), soft winter kids' scenes, Hindi kids
cartoon Shorts (3D, vertical). Findings confirm the bible's direction: big-headed chibi forms, soft subsurface-like
gradients, one warm key + cool fill, rim light separating characters from pastel backgrounds, low-contrast blurred
backgrounds, eye-level camera, big readable faces. Broad family only — no specific show, character, logo or artwork.

## Traits to keep (8)
1. **Soft-3D "plush" shading** — every character/hero prop = radial gradient light-top-left → mid → shadow-bottom-right,
   plus the existing `f3d` filter (soft volume, rim, specular dot). No outlines. Specular highlight = one soft white
   ellipse (opacity .55–.7) top-left on heads, ball and Humpty's shell. Never f3d on text, on negative-scale groups or
   on spinning flying props (the ball while airborne and the crown in flight: plain gradients only).
2. **Golden-hour palette (consistent with Ep17/Ep23 + Ep28 lane)**
   - Sky #9ec3ea → #f6d6c2 → #ffe9c7; low smiling sun with warm halo #ffd9a0 (keep it below the watermark box).
   - Blurred hills lilac #c7b8e0 / #b0a6d6; warm haze band #fff1dc at .5.
   - Lane ground #e6dcb8 → #cdbf94, warmed at golden hour by a #ffcf9a screen overlay (.25); path band #d8c79c.
   - Bricks #e9a27c → #c96f4a, cream coping #f6e8cf; haystack straw #f2c35a → #c98f2a.
   - Characters: Golu #a6c0f7 → #6688dd + orange scarf; Humpty #fffdf6 → #fff1dc → #e2bf92, red muffler #e84a5f.
   - New props: ball bands #ff6b6b / #ffd23f / #4fc3f7 on cream #fff7e8; paper crown #ffe27a → #f5b400 with pink/teal
     sticker dots #ff7fb0 / #2ec4b6 (clearly paper: flat fold line, no gems, no metal shine).
   - Darkest tone #3a2e4a (never pure black); shadows tinted plum/lilac, not grey.
3. **Lighting for the set** — warm key from the low sun (screen-right, behind) → warm rim on the right edges of heads
   (#ffd9a0 stroke-glow at .5), cool lilac fill on the left; soft elliptical contact shadow under every character
   (#7a5f6a at .22, blur 6). Long, soft shadows leaning left fit the golden hour; keep them faint.
4. **Eyes** — large glossy plum/dark-brown irises with TWO catch-lights (big top-left, small bottom-right), blinks every
   2–4 s, lashes only where the design has them. Emotions are carried by brows + eye shape: Humpty "left out" =
   inner brows up, eyes looking down, slower blink; joy = squint-smile arcs.
5. **Mouths** — small, rounded, set low; talking = 3-shape lip-sync (closed smile / open oval / wide); sad = soft
   downturned arc (never tears/crying for this lesson); cheer = big open "D" with a pink tongue hint. Blush cheeks
   always on (stronger blush #ff9fb2 on the happy payoff).
6. **Background detail level** — mid-ground (wall, charpai, haystack) crisp but simple; far hills/hut blurred
   (feGaussianBlur 4–6) and desaturated; few small details (3–5 frost specks, a couple of drifting warm motes) so faces
   stay the brightest, most saturated thing. No busy textures behind word cards.
7. **Vertical framing (1080x1920)** — faces between y ≈ 700 and 1500; title/word cards top band (≤ y 404 + pill);
   nothing important below y ≈ 1600 (Shorts caption/buttons) or right of x ≈ 930 (Shorts buttons). Humpty on the wall
   is a key face — keep him left/centre-left of the button column. Eye-level camera, slow push-ins (≤1.25x, clamped),
   never push in if Mithu sits on the hut roof.
8. **Motion feel** — squash-and-stretch on the ball bounce and Humpty's wobble (scaleY .92/1.06), anticipation before
   tosses, offset ears/arms, everything gently on the 120 bpm beat; the loop returns to the frame-1 pose (ball on the trunk).

## Avoid
- Copying any existing show's character, logo, egg/potato design or famous poses; Humpty stays OUR egg (red muffler,
  teal shoes) — never a crown, bow-tie, suit or belt; never cracked.
- Pure black, harsh grey shadows, hard cel outlines (outside Golu Masti), neon saturation, photoreal textures.
- Cold blue night palette (this is golden hour, not night); mist so heavy it greys the faces.
- Tiny faces / wide establishing shots longer than 1 s; text over faces; props crossing the right button column.
- Sad beat that looks like crying or punishment — "left out" is a droop and a sigh, resolved within ~6 s.
- f3d on flying/rotating props (renders black), on text, or on mirrored groups.

Search sources (style family only): studio.blender.org Sprite Fright lighting master class; llamagen.ai "whimsical
winter children's illustration" template; blenderartists.org winter scenes; awn.com on 3D lighting in 2D animation;
freelancer listings for Hindi kids-rhyme 3D Shorts (format expectations: vertical, bright, big faces).
