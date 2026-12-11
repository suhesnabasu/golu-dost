# Ep31 — Stage 1b VISUAL RESEARCH (style traits only — never copy characters, logos or specific artwork)

## References viewed (searches 10 Dec 2026)
- "preschool 3D cartoon winter scene frost soft lighting pastel":
  - ArtStation "Cartoonish Winter Wonders — frost-kissed miniature landscapes" (stylized reference pack): https://www.artstation.com/marketplace/p/yARje/cartoonish-winter-landscape-elements-2k-stylized-reference-images
  - Sketchfab "Winter wonderland in the heart of winter" (low-poly soft-lit diorama): https://www.sketchfab.com/3d-models/image-winter-wonderland-in-the-heart-of-winter-143c71eff223453e962da1c41ff13b93
  - Adobe Stock "cute character in cold weather": https://stock.adobe.com/ge/images/cute-character-in-cold-weather/1175737013
  - icons8 winter-scene illustrations: https://icons8.com/illustrations/t/winter-scene
- "cute animal footprints illustration kids":
  - icons8 footprint illustrations: https://icons8.com/illustrations/footprint
  - Alamy duck foot-print path (trail spacing/alternation): https://www.alamy.com/footpath-trail-of-duck-bird-foot-print-path-steps-image436700602.html
  - Alamy bunny footprint vector: https://www.alamy.com/bunny-footprint-vector-illustration-image646959366.html
  - BioKIDS tracks key (true track shapes for accuracy): https://biokids.umich.edu/guides/tracks_and_sign/tracks_key/tracks_o1/
  - Sussex Wildlife Trust wildlife tracks: https://sussexwildlifetrust.org.uk/discover/good-stuff/wildlife-tracks
  - Countryfile winter animal tracks: https://www.countryfile.com/wildlife/winter-animal-tracks/
  - a-z-animals match-the-footprints worksheet (kid-readable simplification): https://a-z-animals.com/education/az-kids-match-the-animal-footprints-worksheet/

## STYLE TRAITS TO KEEP (consistent with the bible's soft-3D glossy look)
1. Palette — winter morning: sky #a9cdee → #f3f7ff (top→bottom), haze band #eef4ff at 60% opacity, blurred hills blue-lilac #b9c3e6 / #c9bfe3, frosty grass #d6ebc4 → #9ccc80 with frost specks #ffffff at 70–90%. Warm accents only on characters/props (Golu's orange scarf #f28c28 + yellow knot, cap pink, mittens yellow) so the eye goes to the cast.
2. Shading — radial gradients with the main highlight top-left (soft sky fill) plus a warm rim on the right edge (low sun TOP-RIGHT, series rule). No thick outlines; separation by value + soft contact shadow (#7d8bb5 at 25%, blurred ellipse) under every character.
3. Eyes — big glossy plum/dark-brown eyes (#3a2e4a, never pure black) with TWO catch-lights (large upper-left, small lower-right), blinks every 3–4 s; pink blush cheeks #ff9fb2 at 45%.
4. Lighting — cool ambient + warm key: a faint warm screen-blend glow #ffe9c7 near the sun, everything else cool. Specular "f3d" shine only on hero objects (characters, animal heads). Frost sparkles = tiny 4-point twinkles that pulse, max 8 on screen.
5. Background detail — low and blurred: 2 hill layers (blur 6–10 px), haze band, a few drifting frost motes; NO clutter behind faces. Depth = blur + desaturation, not detail.
6. Shapes — everything round and chubby: rounded rects, blobs, no sharp corners; props slightly squashed (wider than tall) for cuteness.
7. Framing — portrait 1080×1920; faces between y 700 and y 1650 (clear of top watermark box x 587–1050 y 144–276 and the bottom Shorts caption zone); Golu ~.78–.8 scale; word card top ~404 px on a cream pill rgba(255,246,232,.85); nothing important right of x 930.
8. Motion feel — squash/stretch pops (back.out / elastic), gentle 2–3 px idle bob, frost sparkle on every print appearance.
9. Text — Devanagari big (≥66 px) above English (≥46 px), both on the cream pill; never over faces.

## AVOID
- Pure black/grey shadows or outlines; harsh white "snow" drifts (North India = frost/dew on grass, not snowfields — keep green grass visible).
- Realistic or gory tracks (no claws drawn sharp, no blood, no predator tracks — no tiger/lion/wolf/fox).
- Copying specific characters, show logos, stock-illustration layouts, or "Paw Patrol"-style paw-print badges/emblems.
- Dark/foggy mood, scary "something is following us" framing — the trail is playful (sparkles, pops), animals are friendly.
- Over-busy frost textures that flicker on phone compression; more than ~12 prints on screen at once.
- f3d filter on rotating props (renders black) — prints are flat decals, no f3d.

## HOW FOOTPRINTS + FROST SHOULD LOOK (Idea A)
- Ground: frosty grass with a pale frost sheen — a soft white overlay (#ffffff 35–45%) in an irregular blob covering the foreground "path" where prints show. Prints are PRESSED-IN darker-green dents: fill #8fbf76 → #6fa85c radial (darker centre), with a thin bright rim #ffffff 60% on the lower-right edge (frost pushed up) — reads as "stepped in frost", not ink stamps.
- Perspective: prints get smaller (scale 1.0 → 0.55) and slightly squashed vertically (scaleY .7) as the trail recedes toward the bush; alternate left/right offset (zig-zag) for walkers, paired for hoppers.
- Shapes (simplified but true to life, 50–80 px near the camera):
  - Duck / बत्तख: 3 forward toes in a fan joined by webbing = a rounded triangle with 3 scalloped tips; tiny dew-claw dot at the heel optional. Waddle trail: toes point slightly inward, close zig-zag.
  - Cow / गाय: cloven hoof = two fat half-moons (beans) side by side with a gap, bigger (90–110 px); slow wide steps.
  - Puppy / पिल्ला: one round/heart-shaped pad + 4 oval toe beans in an arc (NO claw marks); trotting zig-zag.
  - Golu (twist): huge round pad prints (130–150 px) with 3–4 small toenail crescents at the front edge — elephants' feet are round; trail leads back to Golu's own feet.
  - (Optional extra) Bunny: long hind oval + small round front pair, in hop groups of 4 — only if a 4th riddle fits.
- Appearance animation: each print "plips" in (scale 0 → 1.08 → 1, 0.18 s, back.out) with a 4-point frost sparkle + soft "tik" SFX, sequentially along the trail every 0.12–0.2 s; the next print in line pulses (opacity .7↔1) to lead the eye to the hiding spot.
- Clue card per riddle: a cream pill showing the single print big (inline SVG) + "तीन उँगलियाँ / Three toes" etc., left/centre (x ≈ 450), never over the bush reveal.
- Frost breath puffs from Golu's trunk tip (existing #g-breath) and the low smiling sun top-right sell "cold winter morning"; at the end the sun warms (glow up) — no melting of the prints needed before the loop.
