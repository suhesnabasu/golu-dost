# Ep26 Visual Refs — गोलू के रंग #2 / Golu's Colours #2 (winter flower garden, sunny morning)

These are generic style traits only. They are distilled from browsing soft-3D / "3D kindy" / "3D plush" preschool
illustration galleries (icons8 3D cutie / playful / plush styles, soft-focus-3D samples, pastel 3D cartoon kid renders).
No character, logo or layout is copied, and Golu & Dost keep their own design sheet (RUNBOOK "CHARACTER DESIGN SHEET v2").

## Style traits (apply to this episode)
1. **Palette (garden by day, December sun):**
   | role | hex |
   |---|---|
   | sky top → horizon (soft winter blue → haze) | `#9FD3F5` → `#E6F4FF` |
   | low sun glow / warm rim | `#FFE3A3` |
   | lawn (cool winter green, 2 tones) | `#7BC86C` / `#5AAE55` |
   | flower-bed soil (warm, not muddy) | `#9A6A45` |
   | **teach-colour heroes** (must stay the most saturated things on screen) | Orange marigold `#FF8A1F` · Pink rose `#FF7FB0` · Purple petunia `#7B4FC9` · Brown clay pot `#A0612F` |
   | hut wall / fence (muted cream & wood) | `#F6E7CF` / `#C9935F` |
   | soft shadow tint (never grey-black) | `#5B6FA8` at 25–35 % |
   | outline (wobbly, dark warm) | `#3B2A2A` |
   The scene stays slightly desaturated so the 4 teaching colours (and Golu's orange scarf) pop. Each colour card uses the
   exact hero hex.
2. **Lighting:** a low winter sun from the upper-left gives a warm key, a cool sky fill from the right and a thin warm rim on the
   character edges. Add a faint morning haze band at the horizon and a few floating dust and pollen sparkles. No hard noon light.
3. **Shading:** this is soft-3D "plush". Use one smooth radial gradient per form (lighter top-left), a soft ambient-occlusion
   blob under every character and pot, and a single glossy specular highlight (an ellipse, white at 60–80 %) on round
   surfaces: Golu's head, the pot rim and the petals. No cel-banding and no texture noise on characters. A light paper grain on
   the background only.
4. **Eyes and faces:** big glossy eyes with 2 catch-lights (one big, one small) and a pastel blush on the cheeks. Mouths are
   simple and open for vowels (lip-sync visemes). Happy = closed "^ ^" eyes. Faces must stay readable at 360 px wide (a phone
   thumbnail), so keep eye whites large and the pupils dark `#2A1E2E`.
5. **Shapes:** everything is rounded (petals are fat teardrops, the pot is a squashed cylinder, the fence posts have rounded tops).
   Characters are chunky, with oversized heads (about 1:1.3 head:body), and props are scaled up about 1.5× so they read on phones
   (marigold ≈ Golu's head size when it sticks on his trunk).
6. **Background detail:** keep 3 depth layers. The FAR layer is pale sky, a blurred hut corner and a faint tree line. The MID layer
   is the fence plus a hint of the neem tree. The NEAR layer is the flower beds. Use a slight blur on the far layer (2–3 px) and no
   clutter behind faces. At most about 6 distinct props in a frame.
7. **Camera / 9:16 framing:** the main action sits in the middle band (y 450–1500 of 1920). Faces stay above y≈1550 and out of
   the right 120 px (Shorts UI). Word cards top ≥ 428 px, drawn above the series badge, ≤ 760 px wide. Wrap the world in one zoom group
   (Z≈1.22). Push in to about 1.3× on each colour reveal using scale + x/y tweens with origin 0 0 (no transformOrigin tweens),
   with a quick "pop" scale (1 → 1.08 → 1) on the flower being named.
8. **Colour-reveal language:** each new colour gets a radial splash burst in its hero hex behind the object, plus 3–5 confetti
   petals and a bilingual card ("नारंगी / Orange") in that colour with a white outline for contrast. Brown gets a gold sparkle so it
   still feels exciting.
9. **Motion feel:** squash-and-stretch on pops and hops, with a gentle idle sway on the flowers (±3°) so the frame is never static.
   The frame-1 pose equals the last-0.5 s pose (marigold on the trunk) for the seamless loop.

## Avoid
- Any recognisable character, logo, mascot or brand-coloured product (no branded paint tubes, crayons or watering cans).
- Pure black shadows, grey murky soil and a dark or blown-out white sky (winter ≠ gloomy).
- Pink and purple placed side by side at similar value. Keep purple deep and pink light, and never put the two on adjacent cards.
- Busy backgrounds behind faces, text over faces, and tiny props that vanish at phone size.
- Photoreal textures, realistic bees or thorns (use thornless cartoon roses), and anything that looks like eating flowers.
- Frost or snow so heavy it reads as a "snow" episode (that is the weather extra). Just a touch of morning dew sparkle.

## Sources browsed
- icons8 3D styles: [3D cutie](https://icons8.com/clipart/3d/cutie), [3D playful](https://icons8.com/illustrations/styles/3d-playful),
  [3D kindy](https://icons8.com/illustrations/styles/3d-kindy), [3D plush](https://icons8.com/illustrations/styles/3d-plush-icons)
- [Soft Focus 3D model card](https://huggingface.co/alvdansen/soft-focus-3d) (soft lighting/pastel trait reference)
- [Pastel 3D cartoon kids example](https://www.piclumen.com/de/explore/694cc85871c4ed6888920c68/) (big-eye and blush conventions)
