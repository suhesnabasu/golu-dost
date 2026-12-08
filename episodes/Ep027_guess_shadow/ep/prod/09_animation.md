# Ep27 Animation & build
- Composition: gen_episode.py → ep/index.html (HyperFrames 0.9.72, GSAP timeline, 1080×1920, 53.75 s, 888 timeline statements). `hyperframes check`: 0 errors.
- Built from src_Ep025 helpers (cam clamp, lip-sync with svgOrigin, Chunmun attr-transform rig, Oonie ear rig, Mithu talk) + Ep21 playroom pieces + Ep26 Golu scarf tail + yellow bow-knot.
- Shadows: flat-colour SVG filter (flood #5e557a ∩ SourceAlpha, blur 3) on id-free copies of the props/mouse; Golu's shadow is a live `<use href="#gwrap">` so it mirrors every pose (waves with him).
- Hero props reveal/exit with ATTR transform tweens on inner wrappers (#oKitez/#oBellz/#oUmbz/#oUmbs) — a GSAP scale+transformOrigin tween shifted the umbrella ~250 px left (first snapshot), attr tweens fixed it.
- Bug found and fixed: tfr(x, y, r, s) was called with (x, y, s) tuples → the "giant" shadow rendered small and rotated; tuples now carry r = 0.
- Torch orientation: lens drawn at +x, rotation −145° points it up-left at Golu (the earlier flipped version pointed down).
- Chunmun: back copy (#mz, behind the sheet in z-order = hidden shadow-maker / peeks at the right edge) + a front copy (#mz2, ids mo2-*) for the twist so he can stand on the pouf rim in front of everything.
- Acting: hook hop + arms out + ears; giggle wobble; thinking tilts in each pause; Golu nod; Bunny paw-up wait; Oonie ear perk + ear wave; Mithu talk bobs, hat squash, bow; blinks offset per character; ears flap every 3.3 s; idle breathing on the beat.
- Snapshots taken at every shot change (5 rounds) and reviewed; see 10_qa.md.
