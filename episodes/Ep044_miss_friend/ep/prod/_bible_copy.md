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

## Props, sets & NEW character added by Ep 22 (6 Dec 2026, गोलू की कविता #5 — टिक-टिक घड़ी / Hickory Dickory Dock)
- Golu's KITCHEN on a SUNNY WINTER LATE MORNING (src_Ep022 gen_episode.py kitchen()): Ep7/Ep15 kitchen re-lit — window sky #a9cdee→#f3f7ff with a small smiling sun + drifting white mist, cream walls #fff6e4→#ffe2bd with faint peach dots, teal counter + tiles on the LEFT only (x 0–610), small jar shelf, checked floor #f6c9a0/#e9a877, soft screen-blend sun shaft. No stove/hot drinks.
- NEW hero prop: tall pendulum CLOCK बड़ी घड़ी (golu_pipeline/props22.py clock(cx, base_y)): glossy wood case #b86b3c, round dome head + brass knob, brass rim, cream face with chubby 12/3/6/9, dark hour hand #hHour + red minute hand #hMin (rotate about the face centre), brass pendulum #pend inside a clipped glass window (±12° on the beat about its pivot), plinth with an arch MOUSE-HOLE, 2 red chime dots (#dot0/#dot1), chime burst (#chime/#chring attr r). Used at cx 800, base 1720 (scene, −200 shift).
- **NEW recurring friend चुनमुन / Chunmun the mouse** (props22.mouse()): tiny round lilac-grey (#b9a9d6), big lilac ears with pink insides, white belly, glossy plum eyes with 2 catch-lights, pink nose, whiskers, curly pink tail, pink feet; NO scarf. Silent (squeaks = pop SFX). Lives in the mouse-hole of the clock. Giggly and brave, never a "pest", never scary/realistic. Rig: outer #mz moved ONLY by attr-transform tweens; inner #mzi = squash (svgOrigin "0 0"), scurry wobble, sway; #mo-eyes/#mo-happy, #mo-smile/#mo-o, #mo-armR wave (svgOrigin "36 -50"), #mo-tail. Scale .9 on the clock, .78 on Golu, .66 on Mithu.
- Golu is NOT scared of mice (no elephant-fears-mouse trope): Chunmun slid down Golu's head + trunk like a slide → "हा-हा! गुदगुदी!" — the trunk-slide can return as a gag.
- Mithu's 15th hat: CHUNMUN HIMSELF — a living hat (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, mouse) — next: a paper boat? a pine cone? a kite?
- Camera rule reconfirmed (Ep22 QA): a push on Mithu at the left window must translate up-left (scale 1.2, x −150, y −300) so kids' faces stay above y 1550 and the clock stays left of x 960. Mouse arcs must peak below y ≈ 600 screen (the series badge sits at 296–350).
- Branding: BADGE_Y=.905 (badge over the floor).

## Props, sets & rigs added by Ep 23 (6 Dec 2026, गोलू की पहेली #4 — सब्ज़ियों की पहेली / Guess the Vegetable)
- NEW set: Golu's winter VEGETABLE PATCH सब्ज़ी की क्यारी at golden dusk (src_Ep023 gen_episode.py): Ep20 hut re-lit (moved right, Mithu on its roof peak), sky #9ec3ea→#f6d6c2→#ffe9c7, small smiling sun (world 888,708), lilac blurred hills, warm haze, motes, light frost specks; raised brown SOIL BED (front lip drawn over hidden roots so veg rise out of it), wooden fence, upturned wooden CRATE that Bunny stands on (face clears the caption zone).
- WORLD ZOOM rule (Ep23): wrap the whole world in one group translate(−X0·Z,−Y0·Z) scale(Z) (Ep23: Z 1.22, X0 110, Y0 292) — the cast reads big on a phone instead of a half-empty sky; camera helper takes WORLD points and converts them.
- NEW glossy vegetables (no outlines): गाजर carrot (orange root + feathery 4-frond top), मूली radish (white→lilac shading + lilac stroke + pale-green shoulder — pure white vanished against the sky), PEA PLANT on a bamboo stick (twining stem, tendrils, small pod + hero pod #podw closed/open with 5 peas inside; peas grow in pods on a plant, never underground), 5 peas + number badges 1–5, "?" bubbles.
- Golu wears his Ep20 cap + sweater + yellow mittens outdoors in winter (scarf on top). Hook = tug a leafy top → slip → flop on his bottom ("धम!") with #lean/#gsq wrappers.
- Bunny now holds a CARROT (#bcar inside her group) — she waited her turn ("मेरी बारी?") and was praised ("शाबाश, बनी!").
- Mithu answered a riddle for the first time ("मूली! मूली!"). Mithu's 16th hat: a RADISH (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish) — only its white top + leaves show (clipped; never over his eyes; a sideways radish looked like a blade). Next hat ideas: a paper boat, a pine cone, a kite.
- Riddle format v4: clue → "तुम बताओ! / You tell!" card + "?" + 2 ticks + music dip for 1.0 s → answer (a different character each time: Bunny, kids, Mithu) → reveal + card → Mithu ×2 English → kids chorus.
- Branding: BADGE_Y=.905 (badge over the ground).

## Props, sets & rigs added by Ep 24 (7 Dec 2026, गोलू की कविता #6 — सिर, कंधे, घुटने, पंजे / Head, Shoulders, Knees and Toes)
- NEW set: the आंगनवाड़ी / school COURTYARD on a sunny winter morning (src_Ep024 gen_episode.py school()/tree()/yard()): sky #8fd3ff→#eef9ff, small smiling sun (985,735 — below the watermark box), cream school wall + terracotta roof slab, green sign board "आंगनवाड़ी" (540,935), two windows with blue shutters (x 300 / 800), painted handprints, brass school BELL (swings, top-right), brick plinth, NEEM tree LEFT with a branch (Mithu at 268,1062 scale .7, facing right), sandy yard with a chalk RANGOLI circle around Golu, two potted plants. No decorative letters on the wall (they failed the contrast check).
- Layout: Golu 540/1702 scale .8 (Ep20 winter clothes), Pari 168/1712 + Chintu 902/1716 scale .62 — kids' faces ~y 1500, everyone stands on the ground.
- NEW POSE RIG for action songs (pose()): Golu #lean (tilt) → #gsq (squash, feet planted) → #gdip (dip) wrappers; kids wrapped in #ksqA/#ksqB. Poses head/shoulders/knees/toes/eyes/ears/mouth/nose; Golu's head pose arms ±100° max (beyond that the arms vanish behind his head). Golu leads, Pari +.05 s, Chintu +.1 s (never in unison).
- NEW learning devices: coloured GLOW RINGS on Golu's body parts (pop with attr r on the circles — a scale+transformOrigin tween drifted the big head ring ~80 px up-left) and CAPTION-PILL KARAOKE cards (white pill, Hindi row + English row in the same part colours: head #e0282e, shoulders #b85c00, knees #1e64d0, toes #16853a, eyes #8e24aa, ears #d84a00, mouth #c2185b, nose #00788a; active word pops + underline). Word onsets come from the Fish wav (timing.py onsets(): text position snapped to the energy valley). Card ids must not clash with rig ids (#kA/#kB are the kids!).
- Golu gag: his NOSE is his TRUNK — "मेरी नाक… इतनी लम्बी!" (trunk scale 1.22 about svgOrigin "0 -352"), trumpet gust "पू-पू!". Never "सबसे लम्बी" (no body comparisons).
- Mithu's 17th hat: Chintu's PAPER BOAT (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat) — blown off the window sill by Golu's trumpet. For the loop it glides back to the sill in the last 0.42 s. Next hat ideas: a pine cone, a kite, a school bell ribbon.
- Fast round: lines re-used at 1.35× (ffmpeg atempo) with 0.12 s poses + sunburst + confetti.
- Length: a two-verse action rhyme ran 71 s at first → cut repeats to 55 s; plan ~22 lines max for rhymes.
- Loudness: the HyperFrames render's AAC came out −11.5 LUFS → remux the video with assets/song.mp3 (−14.5 LUFS) before branding.
- Branding: BADGE_Y=.905 (badge over the yard).

## Props, sets & rigs added by Ep 25 (7 Dec 2026, गोलू की कहानियाँ #7 — शर्माना ठीक है / It's Okay to Feel Shy)
- Golu's KITCHEN on a WINTER EVENING with the Ep22 pendulum clock (src_Ep025 gen_episode.py kitchen()): dusk window #2d3f8e→#5b6fb8→#f2a89a with crescent moon + twinkling stars and LILAC curtains, warm walls #fbe9cc→#f2d6ae, floor #f2d3a2/#e4a86a, NEW warm PENDANT LAMP (glossy orange shade, electric bulb, screen-blend glow + floor pool), cool lilac haze around the mouse-hole. World zoom 1.1 (translate(−48,−370) scale(1.1)). Layout L→R: Oonie 140 (.4) · Golu 410 (.72) · plate 548 · Bunny 652 (.5) · clock cx 830; Mithu on the window sill.
- Chunmun rig additions: #mo-shy (paws over the eyes), #mo-blush (strong blush), #mo-bisc (biscuit in his left paw). He hides INSIDE the mouse-hole with clipPath clipMz (removes only the column x hole±80 below the plinth line) + #mzi y 200; wrappers #mz (attr transform) → #mzi (y) → #mzw (rotation) → #mzs (squash).
- Oonie has NO arms: she "waves" with her RIGHT EAR (#l-earR rotation −48° about 96 −8). Shy pose = ears droop + head tilt + eyes down.
- NEW prop: lacy PAPER DOILY (doily(): white scalloped disc, pink dashed ring, lilac holes) under 3 plain biscuits on a white plate. Mithu's 18th hat = the DOILY (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily) — he bowed and gave it back ("ये लो! ये लो!"). Next hat ideas: a pine cone, a kite, a school bell ribbon.
- Lesson rule (shy episodes): never "शर्माओ मत / don't be shy"; say "शर्माना ठीक है / It's okay to feel shy"; friends give space, wait and smile; the shy friend takes ONE small step himself ("जब मन करे… बस एक छोटा सा हाय! / Say hi when you're ready!"). Avoid "X शर्मा रहा है" right after a name (sounds like the surname Sharma) → "X थोड़ा शर्मा रहा है".
- Camera rule (Ep25 QA): cam() now CLAMPS x ∈ [1080(1−s), 0], y ∈ [1920(1−s), 0] — un-clamped pushes showed blank wall; pushes must keep Oonie's face (far left) at x ≥ 60.
- Golu's scarf: always add the YELLOW bow-knot left of the collar (Ep21 FLAP replacement) — the template alone renders an orange knot (QA must-fix in Ep25).
- Chunmun's trunk-slide now goes down the SIDE of Golu's head/ear (gp(150,−480) → gp(205,−400) → gp(180,−250)); down the trunk centre covered Golu's eyes.
- Branding: BADGE_Y=.905 (badge over the floor).

## Props, sets & rigs added by Ep 26 (8 Dec 2026, गोलू के रंग #2 — फूलों के रंग / Golu's Colours #2: Flower Colours)
- Golu's winter FLOWER GARDEN beside the hut on a sunny MORNING (src_Ep026 gen_episode.py): Ep23 hut set re-lit by day — sky #a9cdee→#dcebfa→#f3f7ff, small smiling sun world (915,800) scale .5, blue-lilac blurred hills, white haze, frost specks, grass tufts; flower bed with white edging stones (x 500–780); fence behind.
- WORLD ZOOM now Z 1.3, X0 125, Y0 423 (cast bigger than Ep23's 1.22). Layout (world): Golu 300/1720 (.74, Ep20 winter clothes), FRONT marigold bush 480/1790 (in front of Golu, closer to camera), rose bush 590 (bed), clay pot 700/1665, Bunny on the crate 830/1612 (.5), Mithu on the roof 290/1122 (.7).
- NEW flowers (glossy, no outlines): marigold() गेंदा ruffled deep-orange pompom (#ffb347→#ff8a1a→#e8590c — never yellow), rose() clear pink spiral (#ffc4dc→#ff7fb0→#e6508e — never red), petunia() true purple 5-lobe trumpet with dark throat + white star lines (#b48cf0→#7b4fc9→#5a2fa8), plain mid-brown CLAY POT (#b07a52→#8a5a36→#653e22 — not terracotta, which reads orange).
- Golu rig: NEW orange SCARF TAIL with fringe down his left chest (gScarfT) so the scarf reads on phones (keep it in future episodes); #scarfglow pulse; #g-tipflower = a marigold on the OUTSIDE of the trunk tip at trunk-local (40,−238), r32 — keep trunk ≥ −40° when something sits on the tip, or it covers his right eye. Trunk-is-my-nose gag continues ("फूल मेरी नाक पर!").
- Mithu's 19th hat: a purple PETUNIA bloom (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia) — he bowed and it dropped back into the pot. Next hat ideas: a pine cone, a kite, a school bell ribbon.
- Lesson rule (flower/plant episodes): flowers are sniffed and looked at, never plucked — only FALLEN blooms move ("फूल देखो, तोड़ो मत! — Look, don't pick!").
- Recap device: ONE row of four narrow pills (colour dot + Hindi + English, y 420–560) popping one per word — a 2×2 grid covered Mithu on the roof (Ep26 QA).
- Camera (Ep26 QA): pushes on Golu = 1.3 anchored left so Bunny leaves frame entirely; pushes on the bed/pot = 1.1 about world x≈1000 so Bunny's face stays ≤ x 930; flight arcs use explicit mid points so they pass BELOW the word cards.

## Props, sets & rigs added by Ep 27 (8 Dec 2026, गोलू की पहेली #5 — परछाईं पहचानो / Guess the Shadow)
- Golu's PLAYROOM at winter evening re-laid (src_Ep027 gen_episode.py room()/sheet()/pouf()): teal TOY CUPBOARD left (x 30–266, top 1000; Mithu perches on it at 148/1006 scale .62), small dusk window right (x 896–1080), wall lamp left, rug; NEW bedsheet SHADOW THEATRE: cream sheet x 232–868, y 700–1500 on a rope with orange pegs, warm #sheetglow (a torch behind it), gentle sway (skewX). Layout: Oonie 132/1722 (.5) · Golu 430/1792 (.78) · Bunny on a NEW pink POUF 792/1652 (.55).
- Shadow look: filter fshadow (flood #5e557a ∩ SourceAlpha, blur 3) at opacity .72 on id-free copies of props/characters — soft violet-grey, NEVER black; bigger + softer when closer to the light. Golu's own shadow = live `<use href="#gwrap">` (copies every pose, waves with him).
- NEW props: kite() पतंग (pink/sky/yellow quarters, bowed tail), bell() घंटी (glossy gold, clapper), umb_closed()/umb_open() छाता (purple, scalloped, brown hook), torch_prop() blue ELECTRIC torch (lens drawn at +x; rotate −145° to point up-left), screen-blend beam.
- Chunmun is the "shadow-maker": back rig #mz hides behind the sheet (z-order), peeks at the sheet's right edge (916/1496); a FRONT copy #mz2 (ids mo2-*) stands on the pouf rim (708/1654) in front of everyone.
- Mithu's 20th hat: a paper KITE (no tail on the hat version; tilted −14° at local 6,−292) — bowed back behind the sheet for the loop. Next hat ideas: a pine cone, a school bell ribbon, a paper crown.
- Oonie gave her first solo answer ("घंटी!") → "शाबाश, ऊनी!".
- Word cards now sit on a cream backing pill (rgba(255,246,232,.85), radius 48) so ropes/props behind never cut the text.
- GSAP rule (Ep27): prop pop/scale reveals via ATTR transform tweens on inner wrappers (`<g id="xz" transform="scale(1)">`) — a scale+transformOrigin tween moved the umbrella ~250 px off centre.
- Branding: BADGE_Y=.905 (badge over the rug).

## Props, sets & NEW prop-character added by Ep 28 (10 Dec 2026, गोलू की कविता #7 — हम्प्टी डम्प्टी / Humpty Dumpty: Up & Down)
- NEW set: the LANE beside Golu's hut on a sunny winter morning (src_Ep028 gen_episode.py wall()/charpai()/haystack()): Ep26 sky + zoom (Z 1.3, X0 125, Y0 423) re-used, sandy lane ground #e6dcb8→#cdbf94 with a worn path band, drifting MIST band (#mist, lifts in the first 8 s), haystack right (930,1520), knee-high BRICK WALL मुंडेर x 600–800 top 1500 (bricks #e9a27c→#c96f4a, cream coping), CHARPAI चारपाई with a patchwork RAJAI रजाई (red/yellow/teal/purple/orange/blue, dashed stitching) — #cp moves by attr transform, #qsq = quilt squash wrapper (scale(1.04,.72) → elastic back). Layout: Golu 300/1730 (.74, Ep20 winter clothes), Bunny on the crate 505/1640 (.5), Humpty on the wall 700/1500, Mithu on the hut roof 290/1122 (.7).
- **NEW recurring prop-character हम्प्टी / Humpty** (humpty() in src_Ep028): OUR OWN glossy cream egg (#fffdf6→#fff1dc→#e2bf92, f3d), plum eyes with 2 catch-lights, light-brown brows, pink cheeks, small smile, TINY RED MUFFLER (#e84a5f, knot + fringed tail), short peach arms, peach legs with TEAL shoes. Never a bow-tie/suit/crown/belt (known designs), NEVER cracked — falls always land soft (quilt squash + sparkle, whoosh→pop "boing", no thud). Silent. Rig: ONE #hd group moved only by attr-transform tweens (hd_to/hd_arc/hd_land track translate/rotate/scale in Python; origin = his bottom so wobble pivots on the seat); faces smile / wow / happy / whee (#hd-eyes/#hd-happy/#hd-smile/#hd-o); arms #hd-armL/R svgOrigin ∓58 −74 (up = L +130 / R −130).
- Story beat: Bunny's SPEED now helps — she spots the quilt ("रजाई! जल्दी!"), zooms off and pushes the charpai under the wall in time (#dbunny wrapper: x/y in local units = world ÷ 0.5).
- Lesson rule (heights): nobody jumps or climbs on purpose; falls are accidents caught softly; "ऊँचाई पर, ध्यान से! — Be careful up high!". Golu's hook = tiptoe trunk-reach → flop on his bottom (धम! star kept at x ≥ 40 px — QA must-fix: the first version clipped "ध").
- Mithu's 21st hat: Humpty's RED MUFFLER (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia, kite, muffler) — bowed back to Humpty for the loop. Next hat ideas: a pine cone, a school bell ribbon, a paper crown.
- Cards: arrows are inline SVG (ARR()) — the fonts have no arrow glyphs. Recap = 4 pills ⬆ऊपर ⬇नीचे ⬆ऊपर ⬇नीचे (Hindi 66 px, English 46 px).
- Rhymes note: The Wheels on the Bus has a known author (Verna Hills, 1937) — NOT public domain, removed from the candidate idea list; next rhyme idea आलू कचालू (Hindi folk, gentle rewrite of the "लात मारी" line) to rebalance toward Hindi rhymes.
- Branding: BADGE_Y=.905 (badge over the lane).

## Props, sets & rigs added by Ep 29 (10 Dec 2026, गोलू की कहानियाँ #8 — फिर से कोशिश करो / Try Again)
- NEW set: Golu's frosty winter MEADOW for kite flying (src_Ep029 gen_episode.py mango_tree()/fence()/stump()): sky #a9cdee→#f3f7ff, small smiling sun
  top-right (world 912,630 scale .42 — below the watermark box), blurred lilac hills, haze, grass #cfe8b4→#8cc070 with frost specks/flowers/tufts (.tuft sway
  in the breeze), glossy MANGO TREE left with frosted canopy + branch (Mithu 300/1176 scale .7), wooden FENCE right (x 560–1010, top 1628) with Oonie behind it
  (765/1725 scale .5, clipped below y 1664 so she pops up), tree STUMP for Bunny (640/1658 scale .5). World zoom Z 1.2, X0 100, Y0 330. Open meadow — no roads/wires/roofs.
- Golu's KITE पतंग now FLIES: #kite moved only by attr-transform tweens (k_to with an arc mid point), inner #ksway for flight sway, yellow tail bow #kbow;
  string #kstring = quadratic path tween from the spool to the kite centre (same timing/eases as the kite arc). Kite flies RIGHT, away from the tree and sun.
- Golu rig: #g-spool wooden फिरकी with WHITE cotton string inside #g-trunk (translate(80,−256) scale .72); hold the trunk at −35° while flying (−50° put the
  spool over his right eye). QA nit: on a phone it reads a little like a cheek patch — next time hold the spool in the RIGHT mitten instead.
- Oonie: NEW #l-blush (strong blush) inserted before #l-smile; first time she ENCOURAGES a friend ("मुश्किल लग रहा है ना? … फिर से कोशिश करो!") — braver now.
- Bunny: asks AND waits for a nod before zooming ("मैं उड़ाऊँ?"), then helps in a team launch (holds the kite, waits for "अब!").
- Mithu's 22nd hat: the kite's YELLOW TAIL BOW ("kite tail bow" — not the teddy bow #14 / kite #20) — bowed back to the kite for the loop. Next hat ideas: a pine cone,
  a school bell ribbon, a paper crown. QA nit: draw flying hat props ≥ 30 px on screen (the bow flight was ~15 px).
- Lesson rule (perseverance episodes): name the feeling first ("मुश्किल लग रहा है ना?"), never "रोओ मत"; try again slowly WITH help; the lesson line is about the
  attempt, not the child ("नहीं हुआ? फिर से कोशिश करो! / Didn't work? Try again!").
- Layout notes: flying props must stay left of x≈930 screen (the kite at x 960–1030 sat in the Shorts button column — fine but avoid); no camera push while
  something sits at the frame edge (a viewer push cut the kite).
- Branding: BADGE_Y=.905 (badge over the grass).

## Props, sets & NEW prop-character added by Ep 30 (11 Dec 2026, गोलू की कविता #8 — आलू कचालू बेटा कहाँ गए थे / Aloo Kachaloo: action words)
- First HINDI folk rhyme since Ep18 (anonymous oral folk; UT Austin Hindi nursery-rhyme collection, no author; no film/label). Kept traditional lines 1–2; OUR rewrites: "…ने लात मारी, रो रहे थे" → "ठंडी हवा आई, तो काँप रहे थे"; "मम्मी ने प्यार किया" → "गोलू ने गले लगाया, हँस रहे थे" (sung by the KIDS — Golu never sings about himself in the 3rd person); "पापा ने पैसे दिए" → "ढोलक बजी, तो नाच रहे थे". Never kicking/crying/money.
- NEW set: Golu's winter VEGETABLE PATCH beside the hut by day (src_Ep030 gen_episode.py bed()/fence()/basket_back()/basket_front()/brinjal()): Ep26/28 sky + hut + zoom (Z 1.3, X0 125, Y0 423), grass ground #cfe3b0→#a9c98a, raised soil bed with leafy tops (x 620–1010, y 1590, tops sway .lf), fence, wicker BASKET टोकरी (gWicker + weave) at 540/1752 (rim y 1668) with glossy purple BRINJALS बैंगन (gBrinjal #c9a3f0→#8a55c8→#5c2f96→#3e1d6e, star calyx) LYING on the rim (standing brinjals hid Aloo's face) + one on the ground.
- **NEW recurring prop-character आलू कचालू / Aloo Kachaloo** (aloo()): our own glossy golden potato (gAloo #fbe2ae→#e8bd78→#d29e5a→#b07a3e, f3d), lumpy oval, brown potato-eye speckles, big plum eyes with 2 catch-lights, brown brows, rosy cheeks, smile/O mouth, tiny tan arms + legs with brown shoes. NEVER a hat, detachable parts, ears, nose or moustache (not like any potato toy). Silent; sleepy and giggly. Rig: ONE #hd group moved only by attr-transform tweens (hd_to, scale AS 1.0, origin = his bottom), clipped below the basket rim (aClip); faces smile / wow / happy / laugh / SLEEP (#hd-sleep ∪ eyes); arms svgOrigin ∓82 −70.
- Bunny now owns a little ढोलक DHOLAK (#dhol inside her rig BEFORE her arms; b_drum = 0.09 s alternating paw strokes) — her speed is music now.
- Action-word acting kit (reuse for verbs episodes): g_sleep / g_shiver / g_laugh / g_dance / hug for Golu, a_sleep / a_shiver / a_dance for Aloo, Z z z letters (zz_group), white wind gust (gust()).
- Mithu's 23rd hat: a star-shaped green BRINJAL CALYX (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia, kite, muffler, kite tail bow, brinjal calyx) — bowed back onto its brinjal for the loop. Next hat ideas: a pine cone, a school bell ribbon, a paper crown.
- Layout/QA (Ep30): with Mithu on the hut roof, NO camera push-ins — any push lifts Mithu into the word card (QA must-fix); word cards now top 404 px with padding 6/8. Recap pills: no coloured dot above the Devanagari (it merged with the chandrabindu).
- Rendering: 2-CPU workspace renders ~2 frames/s (≈12 min for 48 s) — use `setsid -f bash -c 'npx … render -q looks …'` and poll (foreground timeout 590 was too short).
- Branding: BADGE_Y=.905 (badge over the grass).

## Props, sets & rigs added by Ep 31 (11 Dec 2026, गोलू की पहेली #6 — किसके पैरों के निशान? / Whose Footprints?)
- Golu's frosty winter MEADOW (Ep29 set: mango tree LEFT + Mithu 300/1176 .7, Bunny on the stump 566/1660 .5; zoom Z 1.2 X0 100 Y0 330) with the Ep13 round BUSH (frost caps + frost dots, centre 792/1545, scale .78) on the RIGHT instead of the fence; white frost SHEEN blobs on the grass where trails show. src_Ep031 gen_episode.py.
- NEW FOOTPRINT decals FP{} (flat, never f3d; fill gPrint #5e9a4c→#93c47a + white frost rim): duck = 3-toe webbed fan, cow = cloven hoof (two beans), puppy = trilobed pad + 4 toe ovals + tiny claw dots (dog, not cat), Golu = big round pad + 3 pale toenail crescents. Ground trails are perspective-squashed (scaleY .62), plip in by ATTR transform "scale(0)"→"scale(1)" on inner wrappers, smaller toward the bush.
- NEW MAGNIFIER BUBBLE आवर्धक लेंस in SCREEN coords (566/880 r175, outside the world zoom group): periwinkle ring #7f9fd6, frosty lens, glint arc, short handle pointing DOWN-RIGHT (pointing down-left crossed Golu's cap). Shows the big print or a purple "?" (hook + loop). Print pops = attr transform tween (a GSAP scale+transformOrigin pop drifted the print off-centre). Note: props flying behind it are hidden — route flight arcs around it.
- Animals behind the bush: head centre y 1305 (world) with clip y<1440 → face + mouth show, chin hides behind the crest (1378 hid the mouths, 1292 floated whole heads above the bush). Duck/cow from Ep13, puppy from Ep19 (+ #pEarL/#pEarR flaps, tongue). Cow: NEW #cw-happy closed eyes + a little brass BELL on a red ribbon tied to her right horn (#cowbell).
- Mithu's 24th hat: the cow's BELL (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia, kite, muffler, kite tail bow, brinjal calyx, bell) — bowed back at the end. Next hat ideas: a pine cone, a school bell ribbon, a paper crown.
- Riddle format v5: trail plips toward the hiding spot + lens shows the print → clue → "तुम बताओ! ? / You tell!" card + 2 ticks + music dip 1.0 s → answer (Mithu / kids / Bunny after "मेरी बारी?" + Golu's nod) → reveal + card → twist on Golu himself → kindness line "निशान देखो, पीछा मत करो! / Look, don't chase!" → recap pills with each animal peeking up.
- Bunny's patience arc: asked "मेरी बारी?", waited for two nods during the viewer pause, answered right ("शाबाश, बनी!").
- Branding: BADGE_Y=.905 (badge over the grass).

## Props, sets & rigs added by Ep 32 (13 Dec 2026, गोलू के आकार #2 — तारा, दिल, आयत / Golu's Shapes #2: Star, Heart, Rectangle)
- Ep24 आंगनवाड़ी COURTYARD re-used on a misty winter morning (src_Ep032 gen_episode.py): sky #a9d8f5→#eef8ff, drifting white mist band over the yard edge, sun (990,740) scale .5 (below the watermark box). Windows REDRAWN as clearly TALL rectangles (150×250 glass, no cross bars, shutters kept) — the old 184×190 windows with cross bars read as squares (script-review fix). Handprints + wall letters removed. No world zoom; layout Pari 130 (.6) · Golu 420/1722 (.76, Ep20 winter clothes + Ep26 scarf tail) · Bunny on a NEW low wooden stool पीढ़ा 735/1648 (.55) · Chintu 912 (.6); Mithu on the neem branch (268,1062, .7).
- NEW paper GARLAND बंदनवार: cotton string Q(150,1000)→(600,1120)→(1100,1000) with small bunting triangles and 3 hero paper shapes on threads (sway): STAR x 392 (5 rounded points, #fff7b8→#ffd23f→#f0a000), RECTANGLE x 615 (green 2:1, 220×110), HEART x 812 (#ffb3c8→#ff4d6d→#d81b45). Keep hero shapes ≥ 220 px apart and their bottoms above Golu's cap (y ≈ 1220).
- SHOWCASE device (screen centre 540,910): soft glow disc + big flying shape (scale 1.8; rectangle 1.6 at x 625 so it clears Mithu), number pops 1–5 on the star tips, rectangle LONG sides (orange, "लम्बी · long") / SHORT sides (blue, "छोटी · short") highlight bars, window glow outline with the same colours. Icons in cards/pills are inline SVG (no emoji glyphs in Baloo 2).
- Golu rig: #g-tipstar = paper star on the OUTSIDE of the trunk tip (trunk-local 132,−300, scale .66) with the trunk at +22° (pointing right/down) — at −30° the star covered his right eye (QA must-fix).
- Mithu's 25th hat: the paper HEART (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia, kite, muffler, kite tail bow, brinjal calyx, bell, heart) — it beats on "धक-धक", bowed back to the garland for the loop. Next hat ideas: a pine cone, a school bell ribbon, a paper crown.
- Bunny's patience arc: "मेरी बारी?" → waited for Golu's two nods → "आयत!" → "शाबाश, बनी!". QA nit: her paw raise reads weakly — use a bigger arm angle next time.
- Branding: BADGE_Y=.905 (badge over the yard).

## Props, sets & rigs added by Ep 33 (13 Dec 2026, गोलू की कहानियाँ #9 — आओ, साथ खेलो! / Come, Play With Us!)
- Ep28 LANE re-lit at WINTER GOLDEN HOUR (src_Ep033 gen_episode.py): sky #9ec3ea→#f6d6c2→#ffe9c7, warm low sun (world 905,860 scale .5), lilac hills #d9c6e6/#b59fd0, warm haze, warm window glow on the hut, sunlit motes drifting up; charpai + rajai static on the right (airing), no mist. Same zoom/layout as Ep28 (Z 1.3, X0 125, Y0 423; Golu 300/1730 .74, Bunny on the crate 505/1640 .5, Humpty on the wall 700/1500, Mithu on the roof 290/1122 .7).
- Humpty's FIRST story: rig additions #hd-brow / #hd-sadb (sad brows) + #hd-frown; faces smile/wow/happy/sad/worry; hold (arms −50/+50 inward, ball in his lap at HY−22 — higher covered his mouth), throw from his SEAT (arms up → release; he never leaves the wall), nod = attr scaleY .9, "no-no" head shake ±5°. Rule kept: he can't come down → the game comes to him.
- NEW props: Bunny's PAPER CROWN (crown_svg(): yellow folded paper #fff7b8→#ffd23f→#f0a000, 5 rounded points, pink/blue/green sticker dots) — Bunny now owns it (#b-crown inside #b-head at 0,−318); striped BALL (ball_svg(): glossy red #ff5a4e with yellow + blue bands, no logo, no f3d — it spins). Ball on Golu's trunk = on the OUTSIDE of the trunk curl, right of his right eye (trunk −52°, tip_world()+46/−18 world) — at the tip itself it covered his eye. Idea BULB icon.
- Mithu's 26th hat: Bunny's PAPER CROWN (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia, kite, muffler, kite tail bow, brinjal calyx, bell, heart, crown) — bowed back onto Bunny. Next hat ideas: a pine cone, a school bell ribbon, a woolly mitten-string.
- Lesson rule (left-out episodes): show the feeling gently (sad brows, arms drop, slight slump, cool tint — no tears); Golu NOTICES first ("अरे… हम्प्टी अकेला रह गया!"), asks the viewer ("तुम्हें कभी ऐसा लगा?") with a 1 s pause, invites ("आओ, साथ खेलो! / Come, play with us!"), and the friends CHANGE THE GAME so everyone can join.
- QA rule (Ep33): with Mithu on the roof NO world punch either — the 1.04 #punch on every card and a 1.05 punch on the viewer question lifted his crown hat behind the card (QA must-fix). Emphasis = scale on the character's own rig (#rgolu 1.06, svgOrigin "0 0"). Cards top 384 px; 2-line lesson card top 364 px at 60/40 px.
- Pari was planned but dropped: the zoomed lane has no free spot for a 5th character without covering the wall or the Shorts button column.
- Branding: BADGE_Y=.905 (badge over the lane).

## Props, sets & rigs added by Ep 34 (14 Dec 2026, गोलू की कविता #9 — Old MacDonald Had a Farm / जानवरों की आवाज़)
- Traditional PD rhyme (anonymous folk; d'Urfey 1706 ancestor, E-I-E-I-O form 1917, recordings 1925/27): English verse = traditional text; Hindi verse OUR OWN ("चलो चलें खेत पर, ई-आई-ई-आई-ओ! वहाँ मिली प्यारी गाय…"); own music_gm melody (seed 131 prog 2) — never the famous tune; no "Old MacDonald" text card, no McDonald's colours/arches.
- Set: Golu's frosty winter BACKYARD FARM corner = Ep31 meadow (mango tree + Mithu 300/1176 .7, Bunny + dholak on the stump 566/1660 .5, Golu 360/1730 .74; zoom Z 1.2 X0 100 Y0 330) with the Ep19 golden HAYSTACK on the right (local-coords haystack(), translate(810,1575) scale .8) + NEW wooden sign "खेत · Farm" (700/1812, drawn AFTER the stump) (src_Ep034 gen_episode.py).
- Animals pop up BEHIND the haystack one at a time (y only, clip y<1450): cow head centre 1332 (Ep31 bell rings), duck 1318, puppy 1330, Oonie scale .5 at 1300 (shy peek = +70 y, ears droop −22/+22 → perk up). Animal "turn" on each sound = rotation ±9° transformOrigin "50% 80%".
- Hindi vs English animal sounds taught: गाय म्बाँ / Cow moo · बत्तख क्वैक-क्वैक / Duck quack · पिल्ला भौं-भौं / Puppy woof · भेड़ मैं-मैं / Sheep baa (always doubled — single "मैं" = "I", single "भौं" = eyebrow). TTS spelling म्म्बाँ (screen म्बाँ); "E-I-E-I-O" in Latin inside Hindi lines; Golu's elephant sound "पूँ-पूँ!" (TTS "पूं… पूं!").
- Mithu's 27th hat: a golden STRAW TUFT with a red tie from the haystack (… bell, heart, crown, straw) — bowed back onto the hay's right shoulder. Next hat ideas: a pine cone, a school bell ribbon, a woolly mitten-string.
- QA rules (Ep34): props on the hay crest go OFF-centre (a centre straw tuft covered the animals' mouths); Mithu's pupil look offsets must stay within ±5 px (mlook now scales ×0.3 and clamps — bigger offsets pushed the pupil under the beak = blank white eye); Golu's laugh/trumpet trunk max −46° (−70/−78° folded over his right eye).
- Sequel idea "जानवरों की आवाज़ भाग 2 / Animal Sounds Part 2": बिल्ली म्याऊँ, मुर्गा कुकड़ूँ-कूँ, घोड़ा हिन-हिन, बकरी में-में.
- Branding: BADGE_Y=.905 (badge over the grass).

## Props, sets & NEW pond friends added by Ep 35 (13 Dec 2026, गोलू की पहेली #7 — पानी में कौन? / Who's in the Pond?)
- Ep18 village POND re-lit at WINTER GOLDEN HOUR (src_Ep035 gen_episode.py, golu_pipeline/props35.py): sky #9ec3ea→#f6d6c2→#ffe9c7, low smiling sun (520,1000, .62) half behind lilac hills #d9c6e6/#b59fd0, warm sun-path + golden glints on water #a9d6e2→#2f7fa6, cream mist; peepal left (Mithu 262/796 .62), stone ghat + railing; world translate(0,−70), no zoom. Layout: Golu 330/1712 (.78, Ep20 winter clothes) · animals surface at x 600–720 (waterline 1302, clipped) · Bunny on a NEW cream stone block 840/1624 (.52). Everyone stays behind the railing; Golu never leans toward the water.
- **NEW recurring silent friends:** मेंढक / Frog (props35.frog(): lime-green glossy #d9ffa8→#7fd65a→#3c9a3a, two eye bumps with big white eyes, cream belly, wide smile, pink cheeks, 3-toe front feet; throat sac #fr-sac puffs on "टर्र"; lives on a lily pad 676/1306 .62; hop = squash .72 → stretch 1.1 → land squash + splash) and कछुआ / Turtle (props35.turtle(): POND turtle, green dome shell #a6ecc0→#43b07e→#24744f with soft hex plates + cream-gold rim, small pale-green head that pops out RIGHT via attr scale #tu-headz, flipper paddle #tu-flip; drifts slowly like a "moving stone"). Never touched or picked up.
- Fish Queen (Ep18) returns: leaps (rotation −30→30, peak 240) and WINKS at Golu — she remembers him.
- Magnifier bubble (Ep31) at screen 790/880 r150 with icons: "?" / bubbles + tail fin / lily pad + green sound arcs / shell plates. CLOSE the lens for any leap or flight that crosses it (QA must-fix: the fish leap was hidden behind it). SVG <text> Devanagari in the lens shaped "टर्र" badly → use drawn icons; Devanagari only in HTML cards.
- Mithu's 28th hat: a small LILY PAD (… bell, heart, crown, straw, lily pad) flipped by the frog's hop, bowed back to the pond for the loop. Next hat ideas: a pine cone, a school bell ribbon, a woolly mitten-string.
- Cards: .word left 270 px (centre right of Mithu on the top-left branch so his hat stays clear); recap pills left 190, 262 px wide; recap animals peek ONE AT A TIME when they share a spot (fish + frog overlapped otherwise).
- Branding: BADGE_Y=.905 (badge over the ghat).

## Props, sets & rigs added by Ep 36 (15 Dec 2026, अच्छी आदतें #2 — खिलौने समेटो / Tidy Up Toys)
- Golu's PLAYROOM on a sunny WINTER MORNING (Ep27 room re-lit, src_Ep036 gen_episode.py room()): day window (sky #a9cdee→#f3f7ff, small smiling sun 1000/830 + cloud, white→lilac curtain), lamp OFF, bunting sways, warm screen-blend sun patch on the rug; bedsheet theatre removed. No world zoom. Layout: Mithu on the teal cupboard 148/1006 (.62), toy BOX 150/1820, Golu 410/1792 (.78, no winter clothes indoors), teddy 692/1786 (.9), Bunny on her pink pouf 880/1652 (.55).
- The cupboard's lower door is now an open CUBBY (inside #2a7a70, cream shelf lip y 1452) = the toys' home (अलमारी). NEW glossy TOY BOX खिलौनों का डिब्बा (yellow #ffe98f→#ffc51c→#e09400, cream rim, pink star, handles; #boxs squash on each landing; toys drop in BEHIND its front face).
- NEW toys (glossy, no letters/logos): 3 rounded BLOCKS (red star / blue dot / yellow heart), sky-blue TOY CAR, red-yellow-blue spinning TOP लट्टू, Ep21 teddy (blue bow), Ep33-style striped BALL. Every toy = <g id=tX transform> moved only by attr-transform tweens (tmove() tracks state; arcs via mid points); spins on inner wrappers without a transform attr. A front copy #tBallB (drawn over Bunny) holds the ball in her paws.
- Mithu's 29th hat: the spinning TOP (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia, kite, muffler, kite tail bow, brinjal calyx, bell, heart, crown, straw, lily pad, top) — top_svg(1.0) in Mithu-local (.62 read too small); he TIDIED it into the box himself ("ये भी! ये भी!"). Next hat ideas: a pine cone, a school bell ribbon, a woolly mitten-string.
- Bunny's patience arc: "मेरी बारी?" → waited for Golu's nod → her ZOOM (off-frame right, white streak along the back wall above everyone, "ज़ूम!" word) now helps tidy; "शाबाश! / Well done!" card.
- Lesson rule (tidy-up episodes): toys are carried/placed, never thrown (teddy lifted by the trunk and set down); clutter makes Golu wobble but nobody falls or gets hurt; lesson line "खेलो, फिर समेटो! — Play, then tidy up!". The loop reset is a magic sparkle "boing", not anyone's fault.
- QA rules (Ep36): carried props pass RIGHT of / ABOVE Golu's head (teddy held at the trunk tip covered his eye in the first draft); objects parked behind the pouf vanish (pouf is drawn after the rug toys); a falling hat must leave Mithu's head to the back (left) so it doesn't cross his face.
- Branding: BADGE_Y=.905 (badge over the rug).

## Props, sets & rigs added by Ep 37 (14 Dec 2026, गोलू की कहानियाँ #10 — जलन होना ठीक है / It's Okay to Feel Jealous)
- Ep28/33 LANE re-lit at WINTER DUSK (src_Ep037 gen_episode.py): sky #2d3f8e→#5b6fb8→#f2a89a→#ffd6b0, smiling MOON (world 860/930 scale .55, gold halo — out of the watermark box), 8 twinkling sky stars (#tw0–7), lilac hills #a99cd0/#b7a3d0, peach haze, darker sand #dcc5a2→#bca07c; NEW electric STRING-LIGHTS (yellow/pink/sky/green bulbs, alternating on-beat blink, .bulbA/.bulbB) along the hut eaves for the holiday season (no flames). Same zoom/layout as Ep33 (Golu 300/1730 .74, Bunny crate 505/1640 .5, Humpty on the wall 700/1500 as a silent cameo, Mithu roof 290/1122 .7).
- NEW prop: Golu's GOLD PAPER STAR (star_svg(): 5 rounded points, crease lines, #fff7b8→#ffd23f→#f0a000 like the Ep33 crown / Ep32 garland star). On Golu's trunk = outside the curl (TIP, scale .55); flights via attr-transform fly().
- Bunny rig additions: #b-brow pouty jealous brows, #b-rest wrapper (b-sad + b-smile) so lip-sync keeps the sad mouth, #cglow gold halo behind her crown (NO screen blend — invisible on the pale sky), #b-stars twinkle reused as a glow burst. Jealous acting = look up at own crown → ears droop (L −34 / R +28) + brows + sad mouth + cool tint → arms tuck (±42) + hop → turn away (#rbunny 7°).
- Mithu's 30th hat: the GOLD PAPER STAR (… lily pad, top, star) — he KEEPS it and shares its SHINE (5 sparkle-dust stars fly to Bunny's crown) — never "sulk → get the thing" (script-review rule for jealousy). For the loop the star sparkles off his head back to Golu's trunk.
- Lesson rule (jealousy episodes): name it ("क्या तुम्हें जलन हो रही है?"), "जलन होना ठीक है / It's okay to feel jealous", deep breath together, say something kind first; the friend's sharing is his own idea afterwards. Mithu's "Jealous! Jealous!" = soft head tilt, mixed −3 dB (never teasing). Humpty worried (not smiling) while someone is upset.
- QA rule (Ep37): with Mithu on the roof the star hat top must clear the card bottom — hat at Mithu-local y −252 and cards top 374 px (2-line 360 px) leave a visible gap.
- Next hat ideas: a pine cone, a school bell ribbon, a woolly mitten-string.
- Branding: BADGE_Y=.905 (badge over the lane).

## Props, sets & rigs added by Ep 38 (16 Dec 2026, गोलू की कविता #10 — अक्कड़ बक्कड़ बम्बे बो: किसकी बारी? / Whose Turn?)
- Traditional Hindi counting-out rhyme (oral folk, no known author; only the 4 core lines used; many commercial songs share the title — never use their tunes or extra lyrics). Own music_gm melody (seed 181 prog 1). English pass = OUR OWN words ("Eighty, ninety, one hundred, go! Round and round the red thread goes! Who is next? Nobody knows!"). Never "Eeny meeny".
- Set: winter PARK by day (src_Ep038 gen_episode.py park()): pale sky gSkyP, sun world (960,470) scale .62, blurred autumn/green trees, mist band, drifting leaves. NEW hero prop: big glossy front SWING झूला (aqua A-frame, pink bar y 905 x 398–938, gold knobs, ropes 415 long, yellow plank). Layout: Golu 214/1722 (.71) · Pari 492 (.6) · Bunny on a tree stump 670/1642 (.55) · Chintu 848 (.6) · Mithu on the bar 668/893 (.62). No zoom.
- NEW prop: red YARN BALL ऊन का गोला (yarn(): gYarn, tail ≤ one ball width, optional eyes + feet). It is the धागा and the runaway "चोर" — no person or bird is ever called a thief. Thread never goes near necks, beaks or ropes.
- COUNTING DEVICE: ball lands on ONE friend per count (glow + hop). Round 1 = 16 words, circle Pari→Bunny→Chintu→Mithu (ends on Mithu); round 2 = 16 strong beats, circle Bunny→Chintu→Pari (ends on Bunny). Asserted in code. Then Chintu, Pari and Golu swing too: "सबकी बारी आएगी! / Everyone gets a turn!".
- COMPUTED MOTION (reuse!): swing angle, riders and ball are Python functions of time, written as attr-transform sets at 30 fps (frames()). Write the set times 4 ms EARLY (i/30 − .004): rounding i/30 to 3 decimals froze every third frame (QA must-fix). Ropes turn about their own rings, the plank stays level and is redrawn in front of a seated rider only.
- CHANT AUDIO (reuse!): chant.py cuts Fish takes into words and puts them on the 0.5 s beat grid; the two kids' takes are aligned word by word (a plain mix is out of step when their lengths differ).
- Mithu's 31st hat: the YARN BALL (… top, star, yarn ball) — bowed back to Golu's trunk. Next hat ideas: a pine cone, a school bell ribbon, a paper snow-hat.
- Pari's cheer arms = ±98° (±118° hides her hands behind her head); Chintu ±118° is fine. Music is generated 1.5 s longer than the video so it doesn't fade before the loop.
- Branding: BADGE_Y=.905 (badge over the grass).


## Props, sets & rigs added by Ep 39 (15 Dec 2026, गोलू की पहेली #8 — थैले में क्या है? / What's in the Bag?)
- TOUCH riddle (new mechanism): Golu feels inside a wiggling bag → texture word → hint → "तुम बताओ! / You tell!" 1 s pause → a friend answers → the thing pops out. Texture words: नरम Soft (teddy), चिकना/चिकनी Smooth (ball — गेंद is feminine), खुरदरा Rough (coconut). Don't use ऊबड़-खाबड़ or कड़क for texture; a pine cone has no everyday Hindi name.
- Golu's KITCHEN, winter evening (src_Ep039): Ep25 kitchen without clock and lamp, counter across the full width (= trophy row for the answers), cup shelf, electric string-lights. World zoom 1.1. Layout: Oonie 140 (.42) · Golu 374/1846 (.76) · bag 634/1874 · Bunny on a pink kitchen STOOL 852/1804 (.56) · Mithu on the window sill 250/1240 (.7).
- NEW mystery BAG थैला: bag_back() + objects/Chunmun/trunk + bag_front() sandwich; both halves share classes .bagw (wiggle) and .bags (squash). Always a wide-open CLOTH bag — never plastic, never tied, nobody is shut in (Chunmun's ears stay visible as he dips back).
- NEW LONG FEELING TRUNK (reuse!): #lt = a copy of the trunk as a stroked path in scene space; attr d morph D0 (normal) → D1 (reach) → D2 (inside), D3/D4 = rummage. The real #g-trunk is hidden (opacity) meanwhile; rotate it to 0 first. Needs the same head-bob tween and f3d as the head.
- NEW coconut नारियल (hairy shell + white cut piece; never draw its three dark "eyes" — it looked like a skull). Mithu's 32nd hat: a golden COIR MOP ("मेरे बाल! / My hair!"), given back for the loop. A dark spiky tuft looked like a spider and a swirl looked like droppings → flat golden fringe. Next hat ideas: a pine cone, a school bell ribbon, a paper snow-hat.
- Bunny's paw raise = right arm −108° with a small wave (−135° hides it behind her head).
- Branding: BADGE_Y=.905 (badge over the floor).

## Props, sets & rigs added by Ep 40 (17 Dec 2026, गोलू की कहानियाँ #11 — हारना ठीक है / It's Okay to Lose)
- Lemon-and-spoon RACE. NEW scrolling world (src_Ep040 gen_episode.py): one 3300 px आंगनवाड़ी courtyard strip (#bg) + scroll(sel, x0) for followers (post, ribbon, Pari); racers jog in SCREEN space with jog(hop, waddle). Reuse for any race, walk, parade or train ride. The strip has bunting swags, painted wall flowers, two neem trees, a red-white start line and the board (keep the board out of push-ins: a word card half-covers it).
- NEW props: glossy lemon नींबू (no face), wooden spoon, finish post with gold knob + green flag "फिनिश · Finish", red ribbon, green start flag (Pari). Golu holds things in his RIGHT MITTEN: spoon inside #g-armR pre-rotated +50°, so arm rotation −50° = spoon level; the lemon (#g-lem) sits beside the arm in g-body. Never in the mouth, never on the trunk.
- Falling/rolling props = Python paths at 30 fps (fr()); music stops while the lemon falls.
- Lesson rule (losing episodes): the feeling first ("तुम निराश हो?" → "निराश होना ठीक है" → one long breath), the cheer is Golu's own choice afterwards ("शाबाश, चिंटू!"). Golu does NOT win a rematch, no trophy, no consolation prize, nobody laughs, Bunny looks worried (b-sad) until the breath ends.
- Pari and Chintu have no single voices: they speak together as the kids' chorus, so solo lines go to Bunny/Mithu/Golu.
- Mithu FLIES for the first time (second wing #m-wing2 + flap()). His 33rd hat: the red FINISH RIBBON bow (… yarn ball, coir mop, ribbon), back to the post for the loop. Next hat ideas: a pine cone, a school bell ribbon, a paper snow-hat.
- GSAP/HTML rule: any effect group that starts hidden needs opacity="0" in the SVG itself (the speed streaks showed for 7 s in the first render).
- Loudness: replace the render's AAC with assets/song.mp3 (−14 LUFS) before branding, as in Ep24.
- Branding: BADGE_Y=.905, BRAND_T1=3.2 (start line), so the badge never hides the fallen lemon.

## Props, sets & rigs added by Ep 41 (18 Dec 2026, गोलू की कविता #11 — नाव चलाओ! साथ-साथ / Row, Row, Row Your Boat)
- Traditional rhyme, author unknown (broadside 1852, today's words + tune in print 1881; wording not checked against a scan): English = the 4 standard lines only, no add-on verses; Hindi = OUR OWN ("चप्पू चलाओ, नाव चलाओ! / धीरे-धीरे पानी में! / हँसते-गाते, हँसते-गाते! / सपनों की कहानी में!"); own music_gm melody (seed 223 prog 2).
- NEW set: sunny RIVER that scrolls (src_Ep041 gen_episode.py): bank_tile() 1400 px wide ×3, hills ×.18, bank ×.55, water ×.8, front water ×1.25 of X(t). speed(t) sets the ride. Reuse for any boat, train or walk. Reset X only while the set is hidden.
- NEW hero prop: the BOX BOAT = painted cardboard box (coral paint layer #paint, tape, two arrows, star, crayon wave, #flaps). Twist: at "dream" only water + bank dissolve; boat and poses stay put → Golu's Ep36 playroom, blue bedsheet, stitched toy fish. The friends' pretend games can use the box boat again.
- Layout: Bunny 172 (.62, oar) · Golu 492 (.74, oar) · Pari 792 · Chintu 936 (.56) · Mithu on the mast bar 800/1128 (.62). Cards 400–640, full width.
- NEW rowing rig: oar(t, who) computes the hand position from the arm angle and hangs the oar there, so hands never slip off. #g-armR / #b-armR are attr-transform only in this rig. Golu's tail is removed when he sits (it looks like a second handle).
- NEW life jackets: vest(w, top, bottom) for every character (RED, white bands, yellow buckles; orange clashes with Golu's scarf). Rule: every boat scene has fastened jackets on everyone from frame 1, all seated, and the line "असली नाव में? बड़ों के साथ! / With grown-ups!".
- Lesson rule: neither speed is wrong (no slow-elephant joke); it only works साथ-साथ / Together. Bunny asked "अब… थोड़ा तेज़?" and waited for the nod.
- Mithu's 34th hat: a red toy BUCKET without its handle (… coir mop, ribbon, bucket); it flies back to the water for the loop. Next hat ideas: a pine cone, a school bell ribbon, a paper snow-hat.
- QA rule: pupils stay on the eyes: Golu look ±13 / −16..+11, Bunny ±12 / ±8 (look()/blook() in src_Ep041 clamp this; reuse them).
- Water splashes are synthesised in audio.py (splash()); no splash sound is in the bundled library.
- Branding: BADGE_Y=.905, BRAND_T1=8.1, BRAND_T2=24.6 (only water there).


## Props, sets & rigs added by Ep 42 (18 Dec 2026, गोलू की पहेली #9 — भारी या हल्का? / Heavy or Light?)
- SEESAW riddle: guess, then the seesaw itself gives the answer. Words: भारी Heavy (down), हल्का Light (up), बराबर Equal; "बड़ा हमेशा भारी नहीं! / Big is not always heavy!". Things take कौन-सा (never कौन भारी?).
- NEW hero prop SEESAW सी-सॉ (src_Ep042 gen_episode.py): yellow plank, pink end caps, sky-blue seats at EQUAL distance (±330 from the bolt 500/1500), aqua A-frame. ang(t) = damped spring simulated in Python (PH table: time, target, stiffness, damping, kick); on()/seat() put any object on the moving plank. Reuse for balance, counting ("how many?") or more/less.
- Lock device: Chunmun (.76) sits at the exact centre with a red PIN; pin in = level and locked, pin out = the answer. QA rule: a loaded plank never levels by itself, only when the pin goes in.
- NEW props (no faces): pumpkin कद्दू, big red balloon without a string, pine cone. Coconut = Ep39 art.
- Set: Ep38 park re-lit at golden hour (sky #6fbef5→#b5dcf7→#ffe6cf) without the swing, autumn tree LEFT with a branch (Mithu 138/1066 .7), tall stump RIGHT (Bunny 884/1150 .56), Golu 500/1556 (.86) standing a step BEHIND the plank. Locked wide shot, no push-ins.
- Mithu's 35th hat: the PINE CONE (… ribbon, bucket, pine cone), flicked up by the seesaw; he bows it back onto the LEFT side, which tips the balance. Next hat ideas: a school bell ribbon, a paper snow-hat, a woolly mitten-string.
- Safety/body rule: only objects are weighed, characters never sit on the ends, weights are never compared; the viewer question asks for something LIGHT at home (nobody tries to lift heavy things).
- Falling props must pass to the RIGHT of Mithu (x ≥ 290 until y 1080), not through him.
- CHORUS rule (reuse kids.py): the two kids' takes differ a lot in length (6.2 s vs 3.9 s here); align them word by word, never use fish_prep's plain mix for lines with several words. tight.py shortens inner pauses of every Fish line.
- Never name an SVG gradient gTrunk: Golu's trunk uses that id (the tree turned blue). Use snap.py (Playwright seek + contact sheet) for quick checks.
- Branding: BADGE_Y=.905 (badge over the grass).

## Props, sets & rigs added by Ep 43 (20 Dec 2026, गोलू की कविता #12 — थप-थप केक / Pat-a-cake)
- Traditional rhyme (D'Urfey 1698, Mother Goose's Melody c.1765, Roud 6486, no author): English = the 4 standard lines ("Roll it, and pat it" — never "prick it"); Hindi = OUR OWN ("थप-थप, थप-थप, केक बनाओ! / जल्दी-जल्दी, जल्दी बनाओ! / बेलो, थपथपाओ, B लिख दो! / मम्मी सेंकें, सबको दो!"); own music_gm melody (seed 239 prog 0). Words: थपथपाओ Pat (not थपको), बेलो Roll, लिखो Mark.
- Golu's KITCHEN by DAY (src_Ep043 gen_episode.py kitchen()): Ep39 kitchen with a day window (sky #a9cdee→#f3f7ff, small smiling sun, cloud, white curtains), screen-blend sun patch, lamp removed, holiday string-lights kept. World zoom 1.32 (translate(−198,−792) scale(1.32)); cards top 340, badge 274.
- Layout: Bunny on her pink stool LEFT 244/1804 (.56) · Golu 540/1830 (.78) BEHIND a NEW baking table (top 1724) · NEW coral OVEN on a low cabinet RIGHT (door folds down by an attr matrix about its hinge, electric orange glow, no flame) · Mithu on the window sill 250/1280 (.7).
- NEW props: dough ball (#doughs attr matrix squash/flatten), wooden board, rolling pin (moves L-R only — a 2D rotation made it stand up over Golu's face), icing letters B/M/G (Baloo2 text, dark enough for contrast: B #c2185b), round cake tin, 3 cupcakes with letters, stack of pink paper cupcake cases. Gradient ids: never reuse gCase (props22 clock) → gPaperCase.
- NEW: Golu's MUMMY appears as an arm only — periwinkle arm (gArm) + red quilted oven MITT (gMitt) + white cuff, from the right edge. Rule: only a grown-up touches the oven ("ओवन? बड़ों का काम! / Grown-ups only!"); her arm stays at table height RIGHT of Golu's ear and rises to the oven (QA must-fix: first draft crossed his face).
- Golu pats with his TRUNK (−42° → +4° → −30°); flour patch #g-flour on the trunk tip after the hook, blinked away. Keep Golu's chin above table props (QA must-fix: GY 1880 hid the scarf knot).
- Bunny's patience arc: "मेरी बारी?" → waits for Golu's nod → "B for Bunny!". Mithu's 36th hat: a pink pleated PAPER CUPCAKE CASE (… bucket, pine cone, cupcake case), flown back to the stack for the loop. Next hat ideas: a school bell ribbon, a paper snow-hat, a woolly mitten-string.
- Branding: BADGE_Y=.905 (badge over the floor).
