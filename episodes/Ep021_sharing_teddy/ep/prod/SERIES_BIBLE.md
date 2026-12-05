# गोलू और दोस्त — Golu & Dost · SERIES BIBLE (keep every episode consistent with this)

## Premise
A gentle, glossy preschool cartoon (ages 2–8) in Hindi + English. Every episode Golu and his friends discover or learn
one small thing — a word, a habit, a feeling — through play, music and a little comic mishap. Warm, safe, never scary.

## World
A sunny Indian village meadow: rolling green hills, a big mango tree, Golu's hut with a wooden nameplate "गोलू और दोस्त",
a fence, flowers, a smiling sun, puffy clouds and a faint rainbow. Other settings rotate (kitchen, park, school, bathroom,
market, garden, night sky with stars) but always in the same soft-gradient, rounded, glossy style and bright palette.

## Cast (design details: RUNBOOK "CHARACTER DESIGN SHEET (v2)")
- **Golu** — baby elephant, ~4 yrs. Curious, kind, a bit clumsy; gets excited and trumpets. Orange scarf with a yellow
  knot (always). Catchphrase: "चलो, सीखें! — Let's learn!" and "शाबाश! — Well done!". Gag: his trunk gets tangled/curls when he is excited.
- **Pari** — girl ~4 yrs, pigtail buns with pink bows, pink polka-dot dress. Cheerful, asks "क्यों? — Why?".
- **Chintu** — boy ~5 yrs, yellow T-shirt with orange zig-zag, blue shorts, green shoes. Energetic, loves to count and race.
- **Bunny / बनी** — fast, impatient bunny (to be redrawn in v2 style on first use).
- **Mithu / मिठू** — parrot who repeats everything twice ("Red! Red!") — his running gag; does the English repeats (v2 redraw on first use).
- Voices (Fish Audio, fixed per character): see voices_fish.py ROLE map. Never change a character's voice.

## House styles (chosen by the owner, 21 Nov 2026)
- **Daily learning episodes = "Soft 3D plush" (option B).** Characters keep the v2 designs and get the `f3d` lighting filter
  (soft volume, rim light, specular shine) exactly as gen_episode_template.py applies it to #gwrap / #kidA / #kidB.
  Add a soft contact shadow under every character, gentle depth (blurred far hills), slower camera moves than 2D.
  New characters/props that are "hero" objects also get filter="url(#f3d)". Never apply it to text.
- **"Golu Masti" = weekly silent slapstick (option G), every WEDNESDAY evening slot.** No spoken words at all:
  only giggles, gasps, "uh-oh!", trumpets, kids' laughter (Fish tags like "[giggles]") and lots of SFX (whoosh, pop, boing,
  impact-bass). Story = one physical gag in 25–35 s: setup → mishap → bigger mishap → twist → everyone laughs → loop.
  Bold outlines allowed for the gag moments, takes and double-takes, speed lines, "BONK!"-style impact stars (Hindi + English
  sound words: "धड़ाम! BONK!"). Title: "Golu Masti #N 😂 <Hindi> | <English> #shorts". Still Made for Kids, never mean or violent —
  nobody gets hurt, mishaps are silly (slipping on a banana peel, a ball bouncing back, a cake landing on a head).
- Style references are broad families only (Pixar/Illumination-like soft 3D; Oggy/Mr Bean-like silent comedy) —
  never copy any show's characters, designs, music or gags.

## Music identity
- Golu theme: a bright 2-bar motif (xylophone + glockenspiel, major key, 120 bpm) that opens and closes every episode,
  made with music_gm — keep the same seed for the motif so it is recognisable; the rest of the song changes per episode.
- Character colours: Golu = xylophone + round bass, Pari = glockenspiel, Chintu = woodblock/claps, Bunny = pizzicato strings,
  Mithu = whistle/flute.

## Rules
- Original characters, music and art only. No copyrighted shows, brands or real people.
- Always bilingual on screen (Devanagari big, English below). Kids' chorus says the English repeats.
- Every episode ends with a loop back to the first frame and/or "कल फिर मिलेंगे! — See you tomorrow!".

## Golu's friend gangs (introduced by the owner, 24 Nov 2026 — recurring side characters)
Owner-made intro videos (look reference + reusable footage):
- https://raw.githubusercontent.com/suhesnabasu/golu-dost/media/media/Golu_Friends_Guess_Who.mp4 ("पहचानो कौन? Guess who!" — all five gangs)
- https://raw.githubusercontent.com/suhesnabasu/golu-dost/media/media/Golu_New_Friends_Laddoo_Tower.mp4 ("गोलू मस्ती #0 — लड्डू टावर / Laddoo Tower")
1. 🍡 लड्डू गैंग · The Laddoo Gang — round orange laddoos with faces; sweet, giggly, "masters of running away" (गोल-गोल, मीठे-मीठे… भागने में उस्ताद!). Hide in a steel dabba; love being stacked into a tower.
2. 💗 ब्लॉबू टोली · The Blobbu Gang — soft colourful jelly blobs (pink, purple, teal, orange) with simple dot/line eyes; bouncy, hide behind laundry/clouds ("बादल!"), play hide-and-seek.
3. 🏺 चाक वाले · The Clay Critters — little clay creatures (brown, beige, pink) with antennae; made on the potter's wheel, hide in matkas, spin ("गोल-गोल! Spin!").
4. 🌧️ बारिश वाले · The Rain Critters — tall soft blocks (yellow, pink, green) with antennae/ears and big smiles; love rain, splashing and paper boats ("छपाक! चलो नाव चलाएँ!").
5. 🏏 गली क्रिकेट टीम · The Gully Cricket Team — chunky round-top blobs (blue, orange, teal) with a bat; play behind the brick wall; catchphrase "बल्ला, गेंद… छक्का!" and a running joke "शर्मा जी!".
Use: one gang can guest in an episode (max one gang + Golu + Pari/Chintu/Mithu on screen, no overlaps), especially "पहचानो कौन?" guessing games, counting (count the laddoos!), colours (Blobbu colours) and rain/weather topics. Keep their look exactly as in the videos; never redesign them.

## Open continuity threads
(kept in golu_state.json → `continuity`)


## Golu look (current)
Soft-3D SVG Golu v2 (front-facing, orange scarf). The Lottie test was rejected by the owner.

## Props & sets added by Ep 9 (26 Nov 2026, गोलू की गाड़ियाँ #2)
- Railway crossing (Ep5 set) re-used with the gate UP and the signal green when no train comes.
- Vehicles in src_Ep009 props.py (glossy, no outlines, face RIGHT, enter L exit R): हवाई जहाज़ aeroplane (spinning propeller), एम्बुलेंस ambulance
  (white + red stripe, **heart-with-plus emblem — never the Red Cross emblem**, red/blue beacon), खुदाई मशीन digger (never "JCB"; arm pivots, sand bucket),
  ऑटो रिक्शा auto-rickshaw (yellow canopy, green body, 3 wheels). Ep5 props: train, bus, tractor, fire truck.
- Mithu's hat gag now has two hats (Ep8 toy block, Ep9 sand clump) — a running gag: things land on Mithu's head and he is proud ("मेरी टोपी!").
- Bunny stays OFF roads: on the crossing set she stands on the grass on the children's side (left, x≈215), arriving from the left.

## Props & sets added by Ep 10 (25 Nov 2026, Golu Masti #1 — गोलू की छींक / Golu's Big Sneeze)
- First "Golu Masti" (Wednesday silent slapstick) made by the pipeline: vocal sounds only (Fish: "आ… आ…", sneezes, giggles, "उह-ओह!", laughs), bilingual sound-word cards, music dips under each build-up.
- Winter park = Ep6 park recoloured (autumn trees, haze band, fallen leaves), slide + sandpit removed; leaf pile on the left (215,1440 — Bunny's spot), tree stump on the right (895,1462 — Mithu's perch). Source: src_Ep010 gen_episode.py park().
- Golu rig: #g-elbow = front copy of the right arm drawn AFTER the trunk inside g-head (pivot 128 -226) for covering a sneeze/cough with the elbow; hide #g-armR while it is up. Good-habit rule: always cover sneezes/coughs with the elbow or a tissue, never a scarf/hand.
- Mithu's 3rd hat: a leaf (#m-hat leaf version). Mithu's loose green feather (#feather) is a new prop/trigger.
- Bunny: spin her in a separate #bspin group (svgOrigin "0 -180"); never put rotation+svgOrigin on the same group as her y moves (it offsets her position). Leaf ears #b-leaf after landing in leaves.
- Filter rule: never put filter="url(#f3d)" on a group with a NEGATIVE scale (mirrored Mithu rendered as a black silhouette) — wrap: <g filter><g transform="scale(-…)">.

## Props & sets added by Ep 11 (26 Nov 2026, गोलू की कहानियाँ #3 — अंधेरे से डर / Scared of the Dark)
- Playroom (Ep8) at NIGHT: night window (crescent moon, twinkling stars), wall lamp with bulb + pull string/bead (Mithu tugs it: "क्लिक! क्लिक!"),
  two darkness layers #darkA (background, ≤0.58) / #darkB (characters, ≤0.3) in indigo #141a48 — never pure black; light sources use mix-blend screen.
- Star night-light (smiling star on the shelf, #nlstar + #nlglow), teal toy box with a star (Bunny hides behind it; #clipBun clip keeps her hidden),
  Golu's teddy bear (glossy brown, blue bow; Golu holds it in the hug pose R 38° / L -38° all episode — waves with his TRUNK instead),
  Chintu's torch (#torch inside #kB-armR so it moves with the arm; raise the arm to -100°), goofy long-eared wall shadow (#shadow, floppy right ear).
- Golu rig: #g-worry (worried brows) for scared/sad moments, with #g-frown; trembling = 0.05 s x-jitter on #rgolu.
- Mithu's 4th hat: a red striped SOCK (Ep8 block, Ep9 sand, Ep10 leaf, Ep11 sock). Mithu wrapper #mlean (lean/tug pose).
- Lesson rule (fear episodes): never say "डरो मत / don't be scared" — say "डरना ठीक है / It's okay to be scared", look together with a light, never confirm monsters.

## Props & sets added by Ep 12 (28 Nov 2026, गोलू की कविता #1 — एक मोटा हाथी / One Elephant Went Out to Play)
- NEW series "गोलू की कविता / Golu's Rhymes" (traditional public-domain rhymes, Mon/Wed/Fri/Sun morning slot): our OWN Hindi wording + traditional English text, our OWN music_gm melody (never a channel's tune). Sing once in Hindi, once in English (kids' chorus), then a Golu twist + "तुम?" tease to the viewer.
- Spider-web TRAMPOLINE (src_Ep012 gen_episode.py web()): 4 glossy white sagging strands strung low across the winter park; top strand = Q-bezier M-80,1660 Q540,2056 1160,1660 — everyone's feet sit on it (Golu 540/1858, Pari 140/1779, Chintu 945/1775). Bounce = #webs scaleY about svgOrigin "540 1660" (+ overwrite:"auto"). The web always SPRINGS, never strains or breaks (no weight jokes; "मोटा" only in the rhyme line).
- NEW friendly spider मकड़ी: tiny purple soft-3D, big glossy eyes, pink cheeks, smile, 6 short stubby legs, waves (#sp-legR); dangles on a thread at (300,1010). Keep it cute, never creepy.
- Paper elephant-ear headbands for Pari & Chintu (pretend play "elephant 2 and 3"): periwinkle ears with pink insides + blue band — ears(dx) in src_Ep012.
- Mithu's 5th hat: a fluffy WEB PUFF (block, sand, leaf, sock, web). Mithu can perch on the swing top bar (960,975, scale .6, mirrored) to keep the right side clear.
- Number badges (HTML .nb: coloured circle numeral + "एक · One" pill) above each counted character — reuse for counting.
- Branding: the follow/daily badge from brand.py covered Mithu on the swing; Ep12 used brand12.py (badge 72% wide, left-aligned x=24). If Mithu/anyone sits top-right, do the same.
- QA notes for next time: keep Chintu/right-side faces left of x≈900 (Shorts buttons) and consider lifting the web line ~70 px so feet clear the Shorts title area.

## Props & sets added by Ep 13 (27 Nov 2026, गोलू की पहेली #2 — बताओ कौन? / Guess the Animal)
- Golu's sunny MEADOW reused (sky, rainbow, smiling sun, blurred hills, wooden fence) with a glossy MANGO TREE (left; Mithu perches on its branch at 236,1196 scale .55) and a big round BUSH (8 glossy clumps + pink flowers, shakes + leaf puff) at (810,1560) — the "who's hiding?" set. src_Ep013 gen_episode.py bush()/tree()/fence().
- NEW glossy farm animals (heads only, front-facing, no outlines): बिल्ली cat (ginger, whiskers #whisk), गाय cow (cream + brown spots, pale horns, pink muzzle), बत्तख duck (yellow, orange flat beak, tuft). They live in <g transform=translate(x,y)><g id=aX> so GSAP y is relative; clip them under the bush line (clipAn) so nothing peeks below.
- Whole world group shifted up 170 px (ground filled below) so every face stays above the Shorts caption zone.
- Bunny's patience arc PAYS OFF: on riddle 3 she stops herself, raises a paw "मेरी बारी?", waits, and answers right ("शाबाश, बनी!"). Keep her patient-but-fast from now on.
- Mithu's 6th hat: a yellow DUCK FEATHER (block, sand, leaf, sock, web puff, feather).
- Riddle format (Golu's Riddles): sound from the bush → "बताओ, कौन?" → Bunny's too-fast wrong guess (red ✗ + boing, never a scary image/roar) → a clue part peeks → 1.2 s thinking pause (music dips) → reveal + card → Mithu ×2 → chorus "Hindi — English".

## Props, sets & NEW character added by Ep 14 (29 Nov 2026, गोलू की कविता #2 — मैं-मैं काली भेड़ / Baa Baa Black Sheep)
- **NEW recurring character ऊनी / Oonie the lamb** (golu_pipeline/oonie.py: oonie(), sack(n), puff(), DEFS): soft-3D chibi, front-facing, cloud-ball wool in soft charcoal-indigo (#3f4363 / #6d7299 / #262a42 — never pure black), warm cream face (#f6e4cc), floppy cream ears with pink insides drawn OUTSIDE the wool ring, big plum eyes with two shine dots, pink heart nose, "w" smile; NO scarf (Golu's signature). Rig: #l-head, #l-earL/#l-earR (pivots ∓110 0), #l-smile/#l-mouth (lip-sync svgOrigin "0 82"), #l-eyes/#l-happy, .lpup (look/blink), #l-shake (svgOrigin "0 200"). Voice = Fish role **"nar"** (warm gentle girl) — fixed; never use "nar" as a narrator in an Oonie episode. English spelling **Oonie** (not "Ooni", a kitchen-appliance brand).
- Personality: warm, generous, a little shy (pops up from behind things, says "मैं-मैं!"). Sensitivity rule: "black" is only her wool colour — never a joke, never contrasted with white sheep. Wool is never cut: she shakes ("झट-झट!") and soft puffs float off; she stays fluffy.
- Frosty winter MEADOW = Ep13 meadow re-lit (src_Ep014 gen_episode.py): sky #a9cdee→#f3f7ff, halo sun, haze band, blue-grey blurred hills, frost caps on bush/canopy/fence posts, frost specks, drifting frost motes; no mangos, no rainbow. Oonie hides behind the Ep13 bush (head up y 1240, hidden 1910, clipped).
- Props: cloth wool sacks थैला ×4 with numerals (sack(n)), number-badge row (.nb, y 690, 4 across), Golu's frost-breath puffs (blow forward/right from the trunk tip — never over his eyes), shiver = x-jitter on a #shiv wrapper + arms hugged in.
- Mithu's 7th hat: a dark wool POM-POM (block, sand, leaf, sock, web puff, feather, pom-pom). Hat entrance = y drop-in only (a scale tween with svgOrigin threw the hat off his head).
- Branding: the follow/daily badge (brand.py) would cover the number-badge row → Ep14 used brand14.py (badge at 37% height, shown 4.0–7.5 s and 47.0–48.6 s only).

## Props, sets & rigs added by Ep 15 (28 Nov 2026, गोलू की कहानियाँ #4 — माफ़ करना! / Saying Sorry)
- Golu's KITCHEN on a WINTER EVENING (Ep7 kitchen re-lit, src_Ep015 gen_episode.py kitchen()): dusk window #2d3f8e→#5b6fb8→#f2a89a with crescent moon + twinkling stars + mist, warm pendant lamp with screen-blend glow, walls #f9e6c8, teal counter, floor #f2d3a2/#e4a86a, dark tone #3a2e4a (never black). The tea cup + steam were removed (no hot things).
- NEW props: low round wooden चौकी (chowki) + white plate; Bunny's गाजर का सूरज (carrot slice + 8 glossy carrot sticks; rig #crK = position only, inner #crrK = rotation/scale only) and a pea face (2 pea eyes + 5-pea smile) that appears when it is fixed.
- Golu rig: #g-worry brows + #g-frown inside a #g-rest wrapper (with #g-smile) — lip-sync toggles #g-rest so the smile never pops back while Golu is sad. Bunny: #b-rest wrapper (b-sad + b-smile) for the same reason.
- Mithu's 8th hat: a CARROT STICK (block, sand, leaf, sock, web puff, feather, pom-pom, carrot) — and he GAVE IT BACK to finish the sun ("ये लो! ये लो!"): Mithu can share now.
- Lesson rule (sorry episodes): an accident is not shameful ("ग़लती से हुआ / It was an accident"); name the feeling → breathe (Ep8 "रुको, साँस लो") → "माफ़ करना / I'm sorry" → the other says "कोई बात नहीं / It's okay" right away (forgiveness is not earned by the repair) → "मिलकर ठीक करें / Let's fix it together".
- Render bugs to avoid: rotate(180) inside an f3d-filtered group renders BLACK (put the filter outside the rotation); never rotation+svgOrigin on the same group as x/y moves; scale+svgOrigin on a group inside a translated parent drifted — fade instead.
- Framing: base camera 1.22× (origin 500,1640) makes the cast big in a portrait frame; close-ups 1.6× on Golu with Bunny fully out of frame.

## Props, sets & rigs added by Ep 16 (3 Dec 2026, गोलू की कविता #3 — टिम-टिम नन्हा तारा / Twinkle Twinkle Little Star)
- NEW outdoor NIGHT meadow (src_Ep016 gen_episode.py): indigo sky #24297a→#3a3f9e→#6c6fc9 with a warm #f7b98a horizon blush (never black), seeded twinkling background sparkles (keep them faint; only "hero" stars get faces), lilac night clouds, blurred blue/teal hills with tiny village lights, dark-teal ground with rim-lit grass ticks.
- NEW glossy HUT (Golu's home outside): cream walls, red-tile roof, warm pulsing window glow (screen blend), wooden door, nameplate "गोलू और दोस्त", step + ELECTRIC glow lantern (never a flame). Mithu perches on the roof peak (190,1080, scale .56).
- NEW smiling MOON (#moon: #mo-closed sleepy eyes / #mo-open / #mo-wink) and the hero LITTLE STAR नन्हा तारा (rounded glossy 5-point star, round-join stroke, face with #s-eyeL/#s-eyeR, #s-smile → #s-grin + #s-wink, #glint diamond sparkle). Stars never speak; they smile/wink. Counted side stars + number badges (.nb) for counting.
- Oonie at night behind the night-green bush (head up y 1095); stardust (.dust) can rise from her wool.
- Mithu's 9th hat: a tiny glowing STAR (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star) — draw hats ≥1.5× so they read on a phone.
- Branding: brand.py's default badge (y .395) covers anything in the upper-middle sky → for sky-heavy episodes use a copy with the badge at y .865 (over the grass, below faces); the top-right watermark covers x 587–1050, y 144–276 (1080 coords) — keep faces (moon too) and the series badge out of that box.
- QA note: Golu at scale .74 is small on phones — next episodes try ~.8 when the set allows.

## Props, sets & rigs added by Ep 17 (3 Dec 2026, गोलू की कहानियाँ #5 — मैं मदद करूँ? / Can I Help?)
- Golu's meadow at WINTER GOLDEN HOUR (Ep13/14 set re-lit, src_Ep017 gen_episode.py): sky #9ec3ea→#f6d6c2→#ffe9c7, low smiling sun (905,900) with warm halo (out of the watermark box), lilac blurred hills, cream haze, warm screen glow, drifting motes.
- NEW prop: Oonie's knitted RED MITTENS दस्ताने (mitten(side, sc) in src_Ep017): glossy blob + thumb (never 5 fingers) + cream ribbed cuff, #e8434f (clearly not Golu's scarf orange). Pair = thumb on opposite sides (no negative scale). A flying/rotating mitten must NOT carry f3d (it rendered black while spinning).
- Golu rig: #g-tipmit (mitten held at the trunk tip, inside #g-trunk) and #g-tippuff (Oonie's lilac-grey wool "trunk warmer", gradient gPuffL — lighter than gPuff so it doesn't read as a smudge). Golu's trunk is short: "trunk up" = rotation −50° about 0 −352 (more covers the right eye).
- Camera rule: tween #cam scale + x/y with transform-origin 0 0 (x = ox·(1−s), y = oy·(1−s)); tweening transformOrigin together with scale made one-frame jumps.
- Story beats: Golu NOTICES a feeling ("ऊनी उदास है") before helping; help goes both ways (Oonie then helps Golu). Bunny is still fast but stops and calls for help ("गोलू!").
- Mithu's 10th hat: the RED MITTEN (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten) — he gave it back by bowing so it dropped onto Golu's trunk.

## Props, sets & NEW prop-character added by Ep 18 (4 Dec 2026, गोलू की कविता #4 — मछली जल की रानी है / Little Fish, Queen of the Water)
- NEW set: the village POND गाँव का तालाब, sunny winter late morning (src_Ep018 gen_episode.py + props18.py): sky #9fd3f2→#eef8ff, smiling sun (900,770), blurred green + lilac hills, grassy far bank with reeds/bulrushes, white mist band drifting (never grey), water #7ad6e6→#1c7fa3 with ripple dashes + twinkling sun-glints, lily pads + lotus (bob ±4), PEEPAL tree left with a branch for Mithu (262,792 before the −70 set shift), stone GHAT platform in front + low wooden RAILING at the water's edge — everyone stands on the ghat, nobody leans over or goes in the water. The whole set group sits at translate(0,−70) so faces clear the Shorts caption zone.
- NEW prop-character **मछली रानी / Fish Queen** (props18.fish_queen(), no voice): glossy coral #ff7f8e→#e8435e, cream-pink belly, pink fins/tail, tiny GOLD CROWN with a blue gem, two big glossy eyes with catch-lights, blush; faces RIGHT. Rig: #fq (x/y, relative to her spot, clipped below her waterline), #fq-rot (rotation with transformOrigin "50% 50%" — NOT svgOrigin), #fq-tail wag, faces #fq-eyes/#fq-happy/#fq-wink, #fq-smile/#fq-o (shy O-mouth)/#fq-grin. No f3d on her (she spins). Lives at x≈820 (right, left of the Shorts buttons).
- 3 baby fish (props18.baby: yellow / sky-blue / lilac) for counting; splash crown, bubbles, ripple rings, lotus petal (props18).
- Pari & Chintu stand LEFT holding hands (x 125 / 293, scale .7), Golu x 580 scale .74; kids sing the kids'-chorus lines on screen (kid mouths driven by the kids envelope, Chintu 3 frames late). Kid waves = arm ±115° (±150° hides the arm behind the head).
- Golu's trunk: to point at something on his RIGHT rotate POSITIVE (+28…+40°); negative angles lift it up and don't read as pointing.
- Mithu's 11th hat: a pink LOTUS PETAL (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal).
- Lesson rule (animal episodes): look and wave, never grab; "इसे पानी में रहने दो — Let her stay in the water!"; a shy animal ducks/hides (bubbles), never trembles or looks terrified. Traditional "बाहर निकालो, मर जाएगी" is NEVER used — our line is "दूर से देखो, मुस्काएगी!".
- GSAP bugs (Ep18): scale + svgOrigin given in absolute set coordinates scaled about a wrong point → ripples tween attr rx/ry, splashes move in y only; svgOrigin "0 0" on nested fish wrappers left a residual translate → use transformOrigin "50% 50%"; groups that carry a transform attribute must not be GSAP-animated (wrap them); timeline onUpdate callbacks don't fire on seek.
- Branding: brand.py badge (y .395) would cover Mithu/the sky → Ep18 used brand18.py (BADGE_Y env, default .875 = over the ghat floor).

## Props, sets & NEW animals added by Ep 19 (4 Dec 2026, गोलू की पहेली #3 — किसकी पूँछ? / Whose Tail?)
- NEW set: Golu's frosty winter-morning BACKYARD = Ep13 meadow re-lit (sky #a9cdee→#f3f7ff, low smiling sun RIGHT at (965,440) out of the watermark box, haze band, frost on canopy + fence posts, frost specks, drifting motes) + a golden HAYSTACK पुआल का ढेर (gHay, straw strokes, frost cap) at (790,1560) and a small HAY BALE (x 22–212, y 1700) that Bunny stands on so her face clears the Shorts caption zone. src_Ep019 gen_episode.py haystack().
- NEW glossy animals (heads only, front-facing, no outlines; live in <g translate(790,1840)><g id=aX>, clipped under the hay line): गिलहरी squirrel (warm russet-brown #b9784a, small tufted ears, cream cheeks, two buck teeth — NOT stripes/round ears, which read as a cat; wrap-around "blanket" tail #sqwrap), पिल्ला puppy (cream-tan, floppy brown ears, eye patch, dark nose, #pup-tongue), मोर peacock (royal-blue head/neck, white eye patches, 3-plume crest; 9-feather FAN opened with attr transform "rotate(a) scale(s)" tweens — no svgOrigin).
- Tails rise UP out of the haystack's left shoulder inside clipTail (y<1430) and move in y only; sideways tails were hidden by the hay/collided with Golu. Wag = inner group rotation with transformOrigin "100% 100%".
- Mithu now at scale .7 (was .55 — too small for his lip-sync on phones); whole-bird twist = rotation on #mithu with transformOrigin "50% 100%". Mithu's 12th hat: a PEACOCK FEATHER (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather), tilted −32° on his crown.
- Riddle format v3: tail peeks → Bunny/Mithu guess → Golu's kind clue → 1.0 s pause (music dips) → reveal + card → Mithu ×2 → chorus → a TRUE fact card (squirrel tail = blanket, happy puppy wags, feathers open like a fan) → kindness line "पूँछ देखो, खींचो मत — Look, don't pull!" → bilingual recap (Golu Hindi, kids English).
- Word cards: max 700 px wide and centred at x≈450 when the sun sits top-right. brand.py now takes BADGE_Y (env, default .395) and a 250k bitrate floor (a 58.75 s episode needs ~291k to stay < 3 MB).
- Rendering note: run the render via the cached CLI binary under setsid and poll in ≤5-min steps — `npx … render &` was cancelled twice ("parent_exited").

## Props, sets & rigs added by Ep 20 (5 Dec 2026, गोलू सीखो #1 — सर्दी के कपड़े / Winter Clothes)
- NEW series "गोलू सीखो / Learn with Golu" (vocabulary episodes with a tiny story frame; badge "गोलू सीखो #N · Learn with Golu").
- Golu's HUT by DAY in winter (src_Ep020 gen_episode.py hut()): Ep16 hut re-lit — cream walls, frost line + frost drips on the red-tile roof, softly lit window with a glint, no lantern glow; pale winter sky #a9cdee→#f3f7ff, small smiling sun TOP-RIGHT (985,428, scale .82 — below the watermark box), blurred blue-lilac hills, haze band, frosty ground + specks, drifting snowflakes (#snow, seeded). Frosty day bush (Oonie behind it at x 805).
- NEW Golu WINTER CLOTHES rig (Golu-local, inserted into the template GOLU in gen_episode.py): #g-cap pink knitted cap (white stripes, cream ribbed band, pink-white pom-pom; sits above the brows, between the ears), #g-sweat green knitted sweater (white zig-zag, dark-green ribbed hem) drawn UNDER the arms and the orange scarf + .sleeve overlays inside #g-armL/#g-armR, .gmit YELLOW mittens at the arm ends (Oonie's are RED), #g-socks red-white striped socks. Golu now OWNS these clothes — reuse in winter episodes (scarf always stays on top, his signature). Frost-breath puff #g-breath inside #g-trunk.
- Arm direction rule: Golu's LEFT arm rises with POSITIVE rotation (+100…+120° about -138 -170), the RIGHT arm with NEGATIVE (−100…−120° about 138 -170); the opposite signs only tuck the arms in.
- Mithu at scale .7 on the hut roof (190,1062). Mithu's 13th hat: a glossy SNOWFLAKE (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake) — next: a paper boat? a pine cone? a kite?
- Camera rule (Ep20 QA): a push-in on a character near the frame edge must TRANSLATE toward him (e.g. scale 1.45, x 0, y −450 for Mithu on the roof), not just scale about his point — scaling about Mithu pushed Oonie's face into the Shorts-button zone.
- Wool sensitivity: the clothes are a ready-knitted gift; never say/show they are cut from Oonie's wool.
- Branding: the default badge (y .395) covered Mithu on the roof → Ep20 used brand20.py (BADGE_Y .905 over the ground below Golu's feet, BADGE_T2 env to move the 2nd badge off the close-up).
- Rendering: `setsid nohup bash -c 'hyperframes render …'` still got "parent_exited" once; a FOREGROUND render with `timeout 590` (≈7 min for 44 s) worked.

## Props, sets & rigs added by Ep 21 (5 Dec 2026, गोलू की कहानियाँ #6 — मिलकर खेलो / Sharing the Teddy)
- Golu's PLAYROOM on a WINTER EVENING (Ep8/Ep11 set, src_Ep021 gen_episode.py room()): dusk window #2d3f8e→#5b6fb8→#f2a89a with crescent moon + faint stars, warm wall lamp ON (glow .75), star night-light pulsing softly on the shelf, bunting, toy blocks, teal rug; no darkness layers. Layout: Pari/Chintu x 78/196 (.46), Golu x 455 (.68), teddy x 676 on the rug (.82), Bunny x 862 (.5), Mithu on the shelf x 712 (.62, mirrored).
- Teddy rig: #tedi (tug/squeeze/sway), #tedr (topple −78° about 0 70 and back), separate #tbow (blue bow). NEW props: glossy carrot (Bunny's), white plate with 3 plain round biscuits, lightbulb "idea" icon, hearts.
- Story beats: both reach for one toy → accident (bow pops) → name the feeling (उदास / Sad) → Bunny ASKS "मैं भी खेलूँ?" and waits (patience arc) → Golu chooses to share his own toy "चलो, बाँटें!" → picnic for three. No hot drinks/tea props (picnic = carrot + biscuits).
- Mithu's 14th hat: the teddy's BLUE BOW (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow) — he bowed and GAVE IT BACK onto the teddy ("ये लो! ये लो!"). Next hat ideas: a paper boat, a pine cone, a kite.
- Layout rule (Ep21 QA): word cards start at top 428 px and are drawn ABOVE the series badge (badge first in the overlay DOM, 34 px) — at top 380 the badge clipped the matras/anusvara (बाँटना, खेलें). Push-ins must keep Bunny/right-side faces at x ≤ 930.
- GSAP rule reconfirmed: scale/rotation with svgOrigin on a prop group inside a translated parent drifts → use transformOrigin "50% 50%"; never GSAP-animate a group that carries a transform attribute (hearts are wrapped).
- Branding: brand.py with BADGE_Y=.905 (badge over the floor; default .395 covers Mithu on the shelf).
