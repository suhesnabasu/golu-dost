# Ep 17 — Character & world sheet (Stage 5)
| character | design version | today | expressions needed |
|---|---|---|---|
| Golu | soft-3D v2 (template GOLU, f3d), orange scarf + yellow bow-knot left of collar; Ep15 #g-worry/#g-frown in #g-rest | scale .8 at (470,1830) world, steps 90 px left to catch | curious, worried (Oonie is sad, cold trunk), kind lean, happy closed eyes, shiver |
| Oonie | Ep14 oonie.py (charcoal-indigo wool, cream face, voice "nar") | behind the Ep13/14 bush, head up y 1240 all episode (sinks 40 px when sad) | startled, sad (ears droop, look down), shy smile, happy eyes, wool shake "झट-झट" |
| Bunny | v2 bunny_v2.svg (Ep13/15 rig, #b-rest) | under the mango tree (138,1800) scale .5, zooms in from the left, hops off left at the end | eager, too-short squash + 2 big jumps, sad (calls Golu), happy hops |
| Mithu | glossy v2 parrot (mithu_src) + #mlean wrapper | on the mango branch (236,1196) scale .55 | repeats twice, tug lean, proud hat, bow to drop the mitten |

## NEW props (drawn in the v2 glossy language, no outlines)
- **Red mittens दस्ताने** (`mitten(side, sc)` in gen_episode.py): one fat glossy blob (gMit #ff8a8f→#e8434f→#b52634) + thumb blob (never 5 fingers) + cream ribbed cuff (gCuff) + soft rib lines + oval specular. Pair = thumb on opposite sides (no negative scale under f3d). The flying mitten has NO f3d filter (rotation inside an f3d group renders black — seen and fixed in the first snapshot).
- **Mithu's 10th hat** = the red mitten at 1.7× (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten).
- **Trunk-tip wool puff** (#g-tippuff inside #g-trunk, Oonie's gift) and flying puff (#puffFly).
- **Gust ribbons** (#gust0-2): 3 soft white curved strokes sweeping L→R (playful, never stormy).
- **Golden-hour meadow**: Ep13/14 meadow re-lit — sky #9ec3ea→#f6d6c2→#ffe9c7, low smiling sun (905,900) with warm halo, lilac blurred hills, cream haze, warm screen glow, drifting motes.
Snapshot check (stage 5): all four characters on-model in the first contact sheet; the black spinning mitten was fixed by dropping f3d from the rotating group.
