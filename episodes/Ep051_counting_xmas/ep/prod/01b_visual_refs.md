# 01b Visual References: Golu's Living Room, Christmas Eve (EP: Count the Baubles 1-10)

Search results were mostly text listings and tutorials, since image previews could not be viewed. The traits below combine the vector-bauble tutorials (radial ball plus linear metal cap, crescent rim shadow, soft white gloss) with common preschool 3D style conventions. All values are specs for our SVG build. Use the style only: no show's characters or assets.

## STYLE TRAITS TO COPY

**1. Palette (hex)**
- Night window sky, linear top to bottom: `#0B1A4A` → `#1C3F94` → `#3A6FD0` at the horizon. Stars `#FFF6C2` with a 6px blur glow. Moon `#FFE9A0`, centre `#FFF8D6`, with a soft halo of `#FFE9A0` at 25% opacity, 1.6× the moon radius.
- Warm wall: radial from `#FFD9A8` (centre, behind the tree) to `#F2B27A` at the edges. Lower wall/skirting `#E0955E`.
- Floor: `#C9824F`. Rug: oval, `#E8455A` body, `#FFC94A` border, `#FFF1D6` dotted motif.
- Pine greens, 3 tones: light `#5ED37A` (tier tops and highlight side), mid `#2FA956` (body), deep `#167A3E` (under-droop shadow).
- Pot: terracotta `#D9653B` to `#A8442A`, rim band `#F08A55`. Low wooden stool (chowki) `#B8743E`. Brass lota `#F5B83D`.
- 6 bauble colours: red `#FF3B5C`, blue `#2F8CFF`, purple `#A05CFF`, orange `#FF8A1F`, pink `#FF6FB5`, teal `#14C8B8`. Repeat with silver `#DDE6F0` and gold to make 10.
- Gold (star, tinsel, caps): `#FFD23F` → `#F5A623` → `#C77A12`. Specular `#FFF7CC`.
- String-light bulbs: warm `#FFE08A`, `#FFB347`, `#FF7A7A`, `#8FE3FF`. Glow halo uses the same hue at 35% opacity, 3× the bulb radius.
- Toran over the window: marigold `#FF9F1C` and `#FFC300`, mango leaves `#3BB44A`.

**2. Shading (soft 3D)**
- Every solid form gets a radial gradient. Put the focal point at (35%, 30%), up and left toward the key light. Use 3 stops: tint at 0%, base at 55%, shade (base −25% lightness) at 100%.
- Specular: a white ellipse at 30-40% of the form's width and 18-22% of its height, at (30%, 22%), rotated −30°, opacity 0.85, feathered with a 1-2px blur. Add a second tiny dot (6% of width) next to it.
- Add a bounce-light rim along the bottom-right edge: a 6-8% wide crescent in a warmer, lighter tone at 40% opacity.
- No strokes. Edges are defined only by value contrast.

**3. Cartoon pine tree**
- 3 stacked tiers, plus a small 4th tip cone under the star. Silhouette is width:height ≈ 0.72:1 (tree only) and about 0.6:1 including the pot.
- Each tier is a rounded triangle whose bottom edge is scalloped into 3/4/5 soft bumps (top to bottom). Bump radius is about 12% of the tier width. Each bump droops 4-6% below the tier line.
- Tiers overlap by about 25%. Each lower tier is about 1.3× wider. Add a deep-green shadow band under each scallop row so the tiers look stacked.
- Tips are rounded (corner radius 8px+), never sharp needles. Show a short brown trunk stub (`#8A5230`) between the tree and the pot.
- The tree sits in a terracotta pot about 30% of the tree's height. You can wrap the pot in a red cloth with a gold border, Indian style.

**4. Baubles**
- Each is a circle with radius ≈ 5-6% of the tree width, given the radial gradient from trait 2.
- Cap: a gold rounded rectangle 34% of the bauble diameter wide and 14% tall, using a linear gold gradient with 2 thin ridge lines.
- Hook: a 2px gold loop over the cap, plus a thin dark-green string to the branch.
- Rim shadow: a crescent at the lower right (8% thick) in base −35%. Add a small soft contact shadow on the branch below.
- Gloss: a main ellipse at the upper left and a mirrored faint crescent at the lower right at 25% opacity (from the hongkiat tutorial). Baubles pop in with a scale of 0 → 1.15 → 1.

**5. Lighting**
- Warm key light: comes from the lamp/string lights at the left and front. Warm overlay `#FFB86B` at 15% multiply/soft-light over the room.
- Cool fill light: from the window, a `#6E8BFF` rim light 2-3px wide on the characters' window-side edges.
- When the lights switch on at the end, fade the room from 80% brightness to 105%. Pulse the bulb halos (opacity 0.25 ↔ 0.5, 1.2s, staggered 0.15s). Add a large radial glow behind the tree (`#FFD27A`, 0 → 40% opacity, radius 0.8× tree height). The star gets 8 soft rays.

**6. Background detail and blur**
- Keep 3 depth layers. The back wall, window and toran get a 2-3px blur and 10% lower saturation. Midground holds the tree, pot and stool, sharp. Characters in the foreground are sharpest and most saturated.
- Keep it to at most 6 background props: window, toran, wall frame, lamp, stool, brass pot. Use large, simple shapes and no fine texture.

**7. Vertical 9:16 framing (1080×1920)**
- Top 0-18% is the text-safe band for the counting numeral and title. Keep a plain sky/wall here, with nothing busy.
- Window at the upper middle (y 12-45%), with the moon at the upper right.
- Tree centred at x 50%, from y 28% to 78% (star top at about 26%). The tree takes about 55% of the frame width.
- Golu stands to the left of the tree and the friends to the right (y 55-92%), feet on the rug at y ≈ 88%. Characters stand about 40% of the frame height.
- Bottom 92-100% is a margin for the platform UI. The large count numeral (1-10) can pop in the upper band or beside the tree at the newly placed bauble.

**8. Motion feel**
- Bouncy squash and stretch (5-8%). Tinsel draws on with a stroke-dashoffset. Twinkle sparkles are 4-point stars in `#FFF6C2`.

## AVOID
- Copying any specific show's characters, assets, logos, title fonts or signature props. Use other shows for overall style only.
- Grey, dull or desaturated colours. Muddy browns in the foreground. Pure black `#000` anywhere, including outlines; the darkest shade is `#0B1A4A`.
- Realistic needles, photographic textures or sharp spiky branches.
- Fire, candles, diyas with open flame, fireplaces. Santa, religious figures or symbols.
- Clutter or high contrast behind the text band. Tiny props that flicker. Strobe-fast light blinking (keep it under 3 Hz).
- More than 10 baubles on screen, which would confuse the count. Each bauble must be clearly separated.

## SOURCES CONSULTED
- https://www.hongkiat.com/blog/glossy-christmas-bauble-illustrator-tutorial/ (radial ball, crescent shadow, 50% blurred gloss, metal cap and ring hook)
- https://design.tutsplus.com/tutorials/create-a-set-of-realistic-christmas-baubles-in-adobe-illustrator--vector-19942 (cap, hook, highlight ellipses, cap shadow)
- https://www.sitepoint.com/create-a-gorgeous-christmas-ornament-vector-in-illustrator/
- https://creativemarket.com/ModVector/291912992-3D-cartoon-pine-tree-isolated-on (3D cartoon pine listing)
- https://freesvg.org/cartoon-evergreen-fir-tree
- https://etc.usf.edu/clipart/189500/189594/189594-decorated-potted-pine-tree.htm
- https://www.vecteezy.com/vector-art/3667576-cute-tree-shape-collection
- https://www.pakutaso.com/en/20221219354post-44288.html (moonlit window plus tree mood)
- https://mixkit.co/free-stock-art/a-christmas-tree-decorations-and-presents-in-a-cosy-family-510/
- https://design.tutsplus.com/tutorials/how-to-create-a-flat-winter-scene-in-adobe-illustrator--cms-25369
