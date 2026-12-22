# Ep47 — Character & world sheet (Stage 5)
| who | design version | today | expressions / acting |
|---|---|---|---|
| Golu | v2 soft-3D (gen_episode_template GOLU) + yellow bow-knot + Ep26 scarf tail + Ep20 GREEN SWEATER only (no cap/mittens/socks) | stands BEHIND the counter as the play shopkeeper (280/1560, scale .85; world zoom 1.12) | peek (trunk up −46), startle hop + ears flap at ठक!, trunk taps (−12°) on the lid, arms wide for बड़ा (±80°), nods ×2, closed-eye laugh (#lean wobble), wave bye |
| Bunny | v2 + Ep33 paper crown + #b-rest wrapper | on her crate at the right end (848/1520, .52) | points at the small pumpkin (left arm +70°), foot taps ×2, reaches (+80°) and STOPS (+30°), paw up −108° "मेरी बारी?", happy eyes, zooms off-screen right (#dbunny x), comes back holding the last orange (#bor) |
| Mithu | v2 glossy parrot (mithu_src) | on the LEFT bamboo pole top (95/990, .7) | head-bob "Closed! Closed!", proud squash when the hat lands, bows it back at the end |
| kids' chorus | voices only (Pari & Chintu off-screen "customers") | — | English repeats, "Thank you!" |

## NEW props (src_Ep047 gen_episode.py)
- PLAY SHOP set: crate COUNTER (x 195–880, top 1470) with a painted sign "गोलू की दुकान", striped yellow/teal AWNING with scallops between two BAMBOO POLES (x 95 / 960), misty winter meadow with blurred lilac hills, 3 far huts, frost specks, small smiling sun (900/560 world).
- TIN BOX डिब्बा (blue glossy tin, gold bands + star) on a small wooden stand (392/1385): hinged LID #lid = attr rotate about its right-top hinge: 0 = closed, 172 = open (lies flat to the right, away from Golu's face — 105° stood up over his ear, QA-by-eye fix). Lid never touches the trunk.
- WICKER BASKET टोकरी (528/1470) with 6 glossy ORANGES संतरे (#or0–5, attr-transform; fly out right during the share; pop back for the loop).
- PUMPKINS कद्दू: big (150×118, #pmB) and small (62×50, #pmS), golden-orange, green stems; grow/hop by attr transform.
- Mithu hat #40 = an ORANGE with a leaf (Mithu-local translate(16,−252) scale 2.0) — floats softly from Bunny's paw (sparkle trail), bows back to the basket for the loop.
Snapshot-checked on model in the composition (no separate sheet needed for fruit/vegetable props); Golu/Bunny/Mithu unchanged rigs.
