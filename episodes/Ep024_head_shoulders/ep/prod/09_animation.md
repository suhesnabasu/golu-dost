# Ep024 — Animation & build
- gen_episode.py (built from src_Ep023 rig + src_Ep022 kids/overlay helpers): NEW courtyard set, pose rig (pose()), glow rings (ring()), caption-pill karaoke (karaoke()), paper-boat flight via attr transform, trumpet gust, flop.
- HyperFrames 0.9.72 check: 0 errors (fixed: karaoke ids qA/qB/qC clashed with the kids' #kA/#kB groups; overlapping pose tweens → overwrite:"auto"; contrast/overlap errors on the karaoke → white caption pill + darker part colours + separators with margin; decorative wall letters removed).
- Snapshots looked at (0–54.7 s, 18 + 5 frames); camera fixes: Mithu push now translates up-left (scale 1.3 about 90,1350) so Chintu leaves the frame fully; nose close-ups reduced to 1.07–1.12 so the kids stay whole.
- Render: delivery quality, foreground with timeout 590 (6 m 22 s); audio remuxed from song.mp3 (the render's AAC came out at −11.5 LUFS).
