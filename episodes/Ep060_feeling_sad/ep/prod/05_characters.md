# Ep060 — Character & world sheet (Stage 5)

| Character | Version / source | Today's outfit & props | Expressions needed |
|---|---|---|---|
| **Golu** | v2 soft-3D (gen_episode_template GOLU via src_Ep056 golu_rig_ep20.py), f3d | Ep20 green sweater with sleeves on; orange scarf + yellow bow-knot; no cap indoors. Nani's sky-blue elephant socks (Ep56) are hidden behind the table today. Holds an ORANGE CRAYON at his trunk tip. | happy colouring (happy ^^ eyes), surprise (ears jump), SAD (#g-worry brows, #g-frown, eyes down, ears droop −14°, trunk sags +8°, body squash .96, one small TEAR on the left cheek that fades in the warm light, never drips), relieved smile, laugh, talking to camera |
| **Bunny** | v2 (bunny_v2.svg.txt, src_Ep056), f3d, scale .52 | on her pink pouf (Ep27/36) at 850/1652; later beside Golu behind the table (hug, colouring) | caring (#b-sad mouth + lean), asking (paw up), happy ^^ (#b-happy), hugging (lean −14°, both arms up-left) |
| **Mithu** | glossy v2 parrot (mithu_src.txt), f3d, scale .62 | on top of the teal toy CUPBOARD, top-left (148/1000). Hat #53 = the snapped orange CRAYON half, stuck at a tilt on his crown (Mithu-local translate(10,−250) rotate(24)), never over the eye or beak | proud (hat), soft head-tilt (sad beat), bow (hands the crayon down), bob |
| Kids chorus | voices only | — | — |

## NEW props (drawn this episode, all glossy, no outlines, origin noted)
- **Low DRAWING TABLE** (table()): warm wooden top seen slightly from above, a trapezoid from far edge y 1522 (x 220–760) to near edge y 1640 (x 190–790), front apron to 1690, two stubby legs, contact shadow. Golu sits BEHIND it (his lower body is hidden), so his trunk tip reaches the far edge of the paper.
- **CARD** on the table: white paper trapezoid (x ≈ 300–640, y 1530–1630) with a pencil-grey SUN outline (centre 470/1580, r 40, 8 rays) that fills orange (left half) and yellow (right half) with a clip reveal. There is a small crayon heart and dots in the corner, and no text.
- **CRAYON** (crayon_svg()): a plain orange cylinder with a cone tip and a slightly darker band. No wrapper text or logo. Whole (frame 1/loop) at the trunk tip inside #g-trunk (follows the trunk), and on the SNAP it swaps to a half stub at the trunk plus a flying half (#half) that becomes Mithu's hat, then Bunny's crayon.
- **TEAR** (#g-tear): a small pale-blue drop on Golu's left cheek (local −98/−350), opacity only.
- **Hearts** ×3 (hug), sparkles, helper PILLS (HTML) for the viewer pause.
- Set: Ep36 PLAYROOM re-lit for winter EVENING: the wall is warmer and deeper (#f6d9b0→#e8bb8a), the window (right) shows a night sky with a small smiling moon and 3 twinkling stars, the ceiling lamp is ON (screen-blend glow #ffd27a), bunting, the cupboard and the teal rug. #sadtint cool wash #8fa8d8 at .16 over everything for the sad beat (per 01b: background only is ideal, but a light full wash keeps faces readable at .16), and #warm screen #ffb86b .16 on the hug.
