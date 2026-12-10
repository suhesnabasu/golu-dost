# Ep028 — Animation & build
- gen_episode.py = Ep26 base (Golu v2 + Ep20 clothes + scarf tail, Bunny v2, glossy Mithu, hut, crate, camera clamp, fly/sparkle/heart helpers) + NEW lane set (wall(), charpai(), haystack(), mist), NEW Humpty rig (humpty(), hd_to/hd_arc/hd_land attr-transform tweens), muffler hat + flying muffler, inline-SVG arrow cards (fonts have no arrow glyphs), recap pills with arrows, cream card backing pills.
- HyperFrames 0.9.72 check: 0 errors (fixed: content_overlap wDown2/wSave → wDown2 now leaves before the save card). Remaining warnings: craft holds (wAgain now 1.4 s after adding 0.43 s before r1; the loop card "ऊपर? / Up?" is intentionally short — it is frame 1 of the replay).
- Snapshots looked at: 19 key frames + fix pass (धम! star moved off Golu's face; recap pills enlarged; flying muffler 1.5×).
- Render: delivery quality (setsid nohup + poll).
