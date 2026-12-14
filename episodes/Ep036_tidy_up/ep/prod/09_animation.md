# Stage 9 — Animation & build · Ep 36
- gen_episode.py (src_Ep036) built from src_Ep027 playroom + helpers, Ep21 teddy, Ep33-style striped ball; template GOLU v2 with yellow bow-knot + Ep26 scarf tail (asserted).
- Toys = <g id=tX transform> moved ONLY by attr-transform tweens (tmove with tracked state + arc mid points); spins on inner wrappers without transform attrs (#tTopz, #tBallz); pops via attr scale on #tCarz/#tTedz.
- Mithu hat #29 = top_svg(1.0) inside #m-hat (first draft at .62 read too small on a phone → enlarged).
- Bunny's zoom: #rbunny x +900 local (off-frame right) → white streak along the back wall (y 1150–1250, above everyone) → car set on the cubby shelf with a pop → Bunny back with a squash. Nobody crosses another character.
- Teddy carry: rug → right of Golu's head (636,1330) → arc ABOVE his head → cubby (first draft held it at 566,1450 and covered Golu's right eye — fixed).
- Ball parked in front of the pouf (764,1856) — first draft parked it behind the pouf (vanished) — fixed. Top fades as it sinks into the box (it was drawn over the box front) — fixed.
- Loop: magic reset (back.out springs + sparkles) to the exact P0 messy positions, Golu frame-1 pose, "अरे-अरे!" card back at DUR−0.3.
- hyperframes check: 0 errors (warnings: line_unread on the loop card — intended; file size; overlapping idle tweens). Snapshots at every shot change looked at (2 rounds).
