# Ep68 — Character & world sheet (Stage 5)
- **Golu v2** (gen_episode_template GOLU + golu_rig_ep20: pink winter cap, green zig-zag sweater with sleeves, orange scarf + yellow bow-knot,
  Ep63 RED buckled SHOES). Expressions: surprised (wide eyes, double-take, trunk-curl wobble), happy closed eyes (correct answers), squint
  (looking toward the sun), talking (lip-sync g-mouth svgOrigin "-62 -314"). Position 580/1790 scale .8.
- **Bunny v2** (bunny_v2.svg.txt) on her पीढ़ा under the mango tree, LEFT (205/1668, .6) — moved left so the brush never points at her.
  Expressions: happy eyes, ask (right paw up −110 → wiggle), hop, two foot taps; lip-sync b-mouth.
- **Mithu v2** (mithu_src.txt) on the mango BRANCH at 430/1214 (.68), clear of the canopy. **Hat #61: rainbow-striped paper New-Year PARTY HAT**
  (HATG: clipPath cone, 6 stripes violet→red, white rim + pom-pom; Mithu-local translate(10,−246) rotate(−12); scaled via inner #m-hats attr
  transform — a svgOrigin scale on #m-hat left a −247/−460 offset and hid it, QA fix).
- **NEW prop — Golu's MAGIC PAINTBRUSH जादू का ब्रश** (brush_svg(): wooden handle gHandle, red end cap, gold ferrule, cream bristles with a
  clipped 4-band rainbow tip #bb0–#bb3 blue/yellow/green/pink, white shine, spinning star sparkle #brspk). Held in Golu's RIGHT HAND inside
  #g-armR at hand (158,−118), rotate(100), scale 1.3. Painting pose = arm −75 (at −95 the brush hid behind his right ear; in the trunk tip
  it lay across his eye — both rejected). Hold pose −50.
- **Set: Golu's home MEADOW** (src_Ep068 gen_episode.py): sky (template gSky) + 2 drifting clouds, smiling sun top-right (900/800 .82) clear of
  the cards, NEW mango tree LEFT (bark trunk + branch to Mithu, round leaf canopy gLeaf/gLeafD with 26 long mango leaves), Golu's hut
  right-back (hut68(): Ep16 hut at translate(560,170) scale .8, nameplate "गोलू और दोस्त", little paper 2027 bunting under the eave),
  hills + grass, 6 flowers, rainbow arcs (hidden until the finale, faded before the loop).
- **NEW mechanism — colour drain/repaint:** 4 SVG filters fgS (sky) / fgU (sun) / fgT (canopy) / fgR (rest) = feColorMatrix saturate + feComponentTransfer;
  grey = saturate 0, slope .6 / intercept .38 (soft pastel grey, never dark). Each answer tweens its filter back. Characters are never filtered.
  Magic paint TRAILS = pathLength=1 dash tweens from the brush tip (computed tip() from the arm angle) to the target. Swirl dots fly INTO the brush at the drain.
