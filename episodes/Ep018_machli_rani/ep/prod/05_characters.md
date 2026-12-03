# Ep 18 — Character & world sheet

| Character | Design version | Today | Expressions / rig needed |
|---|---|---|---|
| **Golu** | soft-3D v2 (gen_episode_template GOLU) + yellow bow-knot (Ep16 patch) + f3d | orange scarf; stands on the ghat at x≈520, scale .8 (Ep16 QA asked for ≥.8) | happy closed eyes (#g-happy), "oops" worried brows on v3 (#g-worry if present, else eyes look + trunk retreat), trunk reach to −40° only (stops above the rail — review MUST 2), gentle trunk wave (t1, g1), ears flap on the splash, look at fish (#gwrap .pup), lip-sync #g-mouth svgOrigin "-62 -314" |
| **Pari** (#kidA) | v2 template kid, f3d | pink polka-dot dress, pigtail buns; left at x≈110, scale .74 | sway, wave (armR up), "oh!" both hands up on e3, nod; mouth .kmouth/.ksmall from the kids' voice envelope; blink |
| **Chintu** (#kidB) | v2 template kid, f3d | yellow zig-zag T-shirt; x≈300, scale .74 (kids grouped LEFT so the right side stays clear for the fish and the Shorts buttons) | same as Pari, offset timing (never in unison) |
| **Mithu** | glossy v2 parrot (mithu_src from Ep16) | on the peepal branch upper-left (≈282, 958), scale .55 | talk bob ×2, wing flap; **hat #11 = pink LOTUS PETAL** (drop-in y only, ≥1.5× size) |
| **मछली रानी / Fish Queen** (NEW, prop-character, no voice) | NEW — props18.fish_queen(); glossy coral #ff7f8e→#e8435e, cream-pink belly, pink fins, tiny gold crown with a blue gem, big glossy eyes (2 catch-lights), blush; faces RIGHT | lives in the pond at x≈790; leaps (squash/stretch), bows, swims small loops | #fq-eyes / #fq-happy / #fq-wink + #fq-grin, #fq-smile / #fq-o (shy "bloop" O-mouth, never frightened eyes), #fq-tail wag (svgOrigin -62 0); f3d only when not rotating fast (Ep17 rule) — the leap rotates the inner group, so the filter sits outside the rotation |
| **3 baby fish** (NEW) | props18.baby(): yellow / sky-blue / lilac glossy, same face language | pop up at the count (x 700 / 800 / 900 waterline) | peek up + bob |

## World — village pond गाँव का तालाब (NEW set), sunny winter late morning
- Sky #9fd3f2→#eef8ff, smiling sun (860,560) with halo (outside the watermark box), blurred lilac-blue + green far hills, white mist band drifting (never grey).
- Peepal tree (left) with a branch for Mithu; far grassy bank with reeds; pond water #7ad6e6→#1c7fa3 with ripples, sun-glint sparkles, lily pads + one lotus (bob ±4 px).
- Stone ghat platform (foreground) + low wooden railing at the water's edge (y≈1468–1560). Everyone stands ON the ghat in front of the railing — nobody leans over or enters the water.
- Fish waterline at y≈1330 (clip below it so the fish "goes under"); ripple rings + splash crown + bubbles (props18.ripple/splash/bubbles).

Standalone sheet: prod/05_character_sheet.png (queen normal / happy / shy-O / wink+grin, 3 babies, lily+lotus, petal, splash, bubbles, ripple) — on-model with the v2 glossy language (no outlines, radial gradients, two catch-lights, blush).
