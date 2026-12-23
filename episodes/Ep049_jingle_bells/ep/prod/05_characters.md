# 05 Characters & world — Ep049 जिंगल बेल्स
- **Golu** v2 (gen_episode_template GOLU via golu_rig_ep20.py): seated in the sled, translate(560,1542) scale .74; tail hidden (seated, Ep41 rule).
  Outfit: Ep20 green zig-zag SWEATER + pink CAP with pompom + YELLOW MITTENS shown from frame 1 (first snow); orange scarf + yellow bow-knot always.
  Expressions: looking up (pupils 2/−16), surprised take (ears out, trunk −30, squash), happy eyes (giggle, ride, laugh), worry brows (the "one-horse" look),
  laugh (trunk −44 curl, two hops). NEW part: #g-snow = snow lump on his cap (inside the rig, Golu-local translate(0,−640), lump(1.6)).
- **Bunny** v2 (bunny_v2.svg.txt): front seat LEFT translate(262,1502) scale .6. Expressions: normal, happy, look up; arms: reach (L 70°) → stop (30°),
  rope pull (L 105° → 88°). Sings along with the off-screen kids (lip-sync on kids+bunny envelopes, Ep45 rule).
- **Mithu** v2 glossy parrot (mithu_src.txt): on the sled's curled BACK post RIGHT translate(866,1150) scale .62 (face x ≤ 930 — clear of the Shorts buttons).
  Hat #42 = SNOW LUMP (Mithu-local translate(14,−226) rotate(−8), lump(1.45), #m-hatz squash wobble) — from Golu's cap; flies back to the branch for the loop.
- Kids' chorus (Pari & Chintu voices) off-screen. Mummy/Chunmun not in this episode.
- NEW set (gen_episode.py): SNOWY PINE HILL — sky gSnSky #8ec9f0→#ddf0fb, smiling sun (862,790), 2 clouds, blurred far mountains with snow caps (mtn_tile, ×.12),
  back snow bank with snowy pines + small red-roof cabin (bank_tile, ×.5), cool-blue snow field (gSnFront #f4f8ff→#cfddf2, never grey), front snow tile with
  sparkles, soft snow mounds (×1.2), 26 seeded falling flakes, START PINE at the left edge with a long snowy BRANCH over Golu (#startpine, ×.9, returns for the loop).
- NEW hero prop: Golu's SLED (sled_back/sled_front/big_bell): red painted panel (gSnRed) with gold dotted trim, cream rail, gold star, a strap of 10 small
  jingle bells (.jb/.jbi swing), wooden struts, red RUNNER that curls up at the FRONT (left) into a tall curl holding the BIG BELL (gSnBell, hang point 128/1262)
  with a red rope + knob that Bunny pulls; curled wooden BACK post + perch bar for Mithu (right). Sled moves LEFT (world scrolls right).
- Snow lump(): soft white blob with cool-blue shading (gSnL), used on the branch, Golu's cap, Mithu's head and in flight (#flyS).
- Gradient ids all prefixed gSn* (never gHead/gTrunk/gCase/gCap clashes).
