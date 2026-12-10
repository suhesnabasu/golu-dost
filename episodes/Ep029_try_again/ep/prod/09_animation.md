# 09 — Animation & build · Ep029
gen_episode.py (Ep28 base: Golu rig ep20 + scarf tail, Mithu, Bunny, Oonie; world zoom; attr-transform prop tweens). Kite = #kite attr transforms
with optional arc mid point (k_to), string = attr d tween on a quadratic path from the spool (computed from the trunk angle) to the kite centre,
kept in sync with the kite's arcs; flight sway on an inner wrapper so the string stays attached. Acting: anticipation/squash on the flop and sit,
offset arms (L then R +0.05 s), blinks every 3.2 s offset per character, idle breathing/head bob on the beat.
`hyperframes check`: 0 errors (warnings = nod overlapping the idle head bob — intended; loop card short — intended for the seamless loop).
Snapshots at every shot change reviewed; fixes made before render: spool over Golu's right eye (trunk −50 → −35, spool .72), viewer push cut
the kite (push removed), kite tail across Bunny's face while held (hold point moved right/up), धप्प! star nudged right, Oonie 15 px left (ear
past x 930), added "फिर से कोशिश! / Trying again!" card (4 s without a beat).
