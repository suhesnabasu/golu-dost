# Ep16 — Visual refs (Stage 1b): outdoor winter night sky over Golu's hut

Searched: "preschool 3D cartoon night sky stars", "kids cartoon starry night lullaby animation", "glossy soft 3D cartoon moon
and stars". Top results were stock and illustration pages, not openable as images: Adobe Stock "cute 3D smiling moon resting on clouds with
soft stars in pastel blue sky (nursery)", Unsplash "nighttime scene with moon, stars and fluffy clouds", Icons8 moonlight/crescent
sets, Super Simple "Lullaby Forest: Twinkle Twinkle bedtime", TVOkids "Hushabye Lullabye: Moon and Stars", and several starry-night palette pages
(Filmora, media.io, eggradients). The common conventions below are generic genre traits. Nothing here is copied from one work.

## Style traits to use
1. **Palette: indigo night, never black.** It's a vertical gradient. Don't add anything darker than #1E2466.
   - Sky top #24297A, mid #3A3F9E, horizon glow #6C6FC9 → a thin warm band #F7B98A just above the hills (the last sunset blush, so it isn't scary)
   - Hills (night-graded meadow) #2F6B5E (front) and #3C7F70 (back); grass rim-light #7FD1B9
   - Moon #FFE9A8 with a soft halo #FFF6D6 at 35%; stars #FFE680 core / #FFFFFF highlight / glow #FFD84D at 40%
   - Hut window warm #FFB347 → #FFD27A; lantern #FFC85C; picnic mat #E85D75 with #FFD6A0 stripes
   - Clouds (night) #5B5FB8 body with a #8E92E0 top rim. Golu's orange scarf stays true (#FF8A1F) for brand pop.
2. **Lighting: two sources.** Cool moonlight rim from the top-left (#BFC6FF rim on characters) + warm key light from the hut window/lantern
   at lower-left (#FFC27A, soft). Faces must stay clearly lit: keep character fills at ≥85% of their day brightness, and lift them with a warm ambient.
3. **Glow:** additive soft radial gradients (feGaussianBlur stdDeviation 8–14) behind the moon, the hero star and the window. Small stars use
   a 2-frame twinkle (scale 0.85↔1.1 + opacity 0.6↔1, staggered 0.3–1.2 s). Add a gentle sparkle "ting" particle when each star pops.
4. **Star shapes:** chubby ROUNDED 5-point stars (stroke-linejoin round, inner radius ~0.55 of outer) with a glossy top-left
   highlight ellipse. Background stars are tiny 4-point sparkles and dots in 3 sizes (2/4/7 px). The single HERO "little star" is ~120 px with a face.
5. **Moon face convention:** a fat crescent (or a 3/4 moon) with closed happy-arc eyes OR big friendly dot eyes, rosy cheeks
   #FFB3A7, a small smile, and a soft nightcap only if it's cute. It never has a sharp crescent point aimed at characters, and it never has a sly or sleepy-creepy face.
   Hero star face: two dot eyes with a white catchlight, a tiny open smile, and a blush. The wink is the twist beat.
6. **Background detail level: low/medium.** Silhouette of the mango tree and Golu's hut (nameplate readable in the window light), the fence,
   2–3 night clouds, one distant hill with a couple of tiny village lights. Keep it uncluttered behind the faces so stars read as the main thing.
   No fireflies (not December). Optional: soft breath puffs to show winter, scarves and blankets.
7. **Glossy soft-3D finish:** keep the series look. Rounded volumes, 2-stop gradients, a specular highlight on top-left, and soft contact
   shadows (#141A4A at 30%, not black) under characters on the mat.
8. **Framing for 1080x1920:** sky takes the top ~45% (y 0–860). The hero star and moon sit at y 260–600, x 200–860. The hills/hut horizon is
   at y ≈ 1050–1200. Characters sit on the mat with faces between y 1150–1500 (all faces above y 1550). Keep everyone and the hero star inside
   x ≤ 960 (stay out of the right 120 px UI strip). Captions go in the band at y 1580–1760, so nothing important sits there except feet and the mat.
9. **Camera:** a slow 4–6% push-in during the verses. A tilt-up from the friends to the sky on "up above the world" (a pan on the background group,
   characters stay in frame). A quick zoom on Golu's trunk reaching up for the twist. No fast whip pans at night.

## Avoid
- Pure black (#000) or near-black skies; heavy vignette; harsh contrast.
- Scary motifs: owls with glowing eyes, bats, bare spooky trees, deep shadows, a dark forest edge, lightning, a moon with an eerie face.
- Copying any specific character, mascot star/moon, channel logo, or artwork (e.g. Cocomelon/ChuChu/Super Simple/Pinkfong designs,
  "Goodnight Moon"-style rooms, Van Gogh swirls). Build all shapes ourselves in SVG.
- Realistic astronomy clutter, shooting-star "wish" tropes needing explanation, rockets/space suits (off-concept).
- Fire/bonfire, roof-climbing, or kids alone outdoors: a grown-up's lantern on the hut step implies safety.
- Elements in the right 120 px or below y 1550 that carry meaning.
