# Ep17 — Stage 1b Visual references (style traits only — no characters copied)

Searches: "preschool 3D cartoon winter scene soft lighting pastel snow", "soft 3D cartoon lamb mittens cute character",
"cute 3D clay style winter illustration palette soft shading rim light". Results were stylised-3D winter dioramas
(Sketchfab/ArtStation/CGTrader "cartoonish winter" sets), Icons8 "3D kindy"/cute-lamb illustration packs, clay-3D render
style guides and plush-toy lamb references. Common traits extracted below, mapped to our SVG + f3d pipeline.

## Style traits to keep (Ep17: frosty meadow at winter golden hour)
1. **Palette — warm-cool split.** Sky gradient top→horizon `#9ec3ea → #f6d6c2 → #ffe9c7` (blue to peach, golden hour);
   frost/ground highlights `#f3f7ff`; grass mid `#8fc28a`, shadow grass `#5f9a7a` (cool teal shadows, never grey-black);
   hero accent = mitten red `#e8434f` with highlight `#ff8a8f` and cuff cream `#fff4e6`. Golu's orange scarf `#ff8a2a`
   stays the second warm accent — keep the mitten red clearly different from the scarf orange.
2. **One low key light from the left-back (sun), warm `#ffd9a0`; cool fill from the sky `#b9d2f5`.** Characters get the f3d
   filter (soft volume + rim + specular); add a warm rim on the sun side and a faint blue bounce on the shadow side.
3. **Big, soft, round specular highlights** (one oval glint top-left on every hero object: mittens, Oonie's wool balls,
   Golu's head) — "vinyl toy / plush" sheen, never sharp chrome.
4. **Soft contact shadows** — blurred ellipses `#3a4a6a` at 25–30% opacity under each character and the fallen mitten;
   long golden-hour shadows only as a very light skewed ellipse, not hard silhouettes.
5. **Atmospheric depth in 3 layers:** crisp foreground (cast, fence, bush), mid haze band (cream `#fff3e0` at 35%),
   far hills blurred (stdDeviation 6–8) and desaturated blue-lilac `#a7b4d8`. Floating frost motes / sparkle specks drift slowly.
6. **Rounded chunky shapes, no thin lines:** wool = clustered spheres, mittens = one fat blob + thumb blob + ribbed cuff
   (3 soft stripes), tree canopy = 5–8 glossy clumps with frost caps. No outlines on 3D objects (outlines only on gag stars/text).
7. **Wind made visible softly:** 3–4 curved white gust ribbons (40% → 0% opacity), a few spinning leaves — reads as
   playful, not stormy.
8. **Framing:** portrait 1080×1920, cast big (base camera ~1.2×, Golu scale ~.8), faces between y 700–1550, right 120 px
   and the watermark box (x 587–1050, y 144–276) kept clear; the mitten-in-tree shot uses a vertical tilt-up (tree top →
   Oonie below) — vertical framing sells "too high".
9. **Expressions read at thumbnail size:** big glossy eyes with two shine dots, pink cheeks, droopy ears = sad, ears up +
   wide smile = happy; change silhouette (ear angle), not just mouth.
10. **Warm finish at the end:** last 5 s the sun glow warms a little (+5% peach overlay) for the cosy evening feel.

## Avoid
- Pure black anywhere (use indigo/charcoal `#262a42`), harsh noon light, grey dead snow, blizzard/storm darkness.
- Photoreal textures, knitted-texture noise or fur strands (keep smooth plush gradients).
- Copying any show/brand look (no Jan Brett "The Mitten" imagery, no known plush-toy brand lamb design, no Pixar/Bluey characters).
- Text with f3d filter; f3d on negatively scaled or rotate(180) groups (renders black — see Bible Ep10/Ep15 notes).
- Mitten colour clashing with the orange scarf, or a mitten that looks like a glove with 5 fingers (always mitten + thumb).
- Too many sparkles/snow particles (keeps the frame clean on a phone).

Sources:
- https://www.sketchfab.com/3d-models/image-winter-wonderland-in-the-heart-of-winter-143c71eff223453e962da1c41ff13b93
- https://www.artstation.com/a/46633962
- https://www.cgtrader.com/gallery/project/ideal-winter
- https://icons8.com/illustrations/winter-scene
- https://icons8.com/illustrations/cute-lamb
- https://icons8.com/illustrations/styles/3d-kindy
- https://www.cgtrader.com/3d-print-models/games-toys/toy/kawaii-lamb-figurine-3d-print-model
- https://digitalheroes.co.in/styles/clay-3d-illustration/
- https://prompted-photos.pages.dev/clay-3d-render/
- https://blenderartists.org/t/winter-sun/1583527
