# Ep32 animation & build (Stage 9)
- Built from src_Ep031 helpers (fly arcs by attr-transform, pop_in/out on inner wrappers, clamped cam, lip-sync with svgOrigin) + the Ep24 courtyard set and kids.
- New: paper garland (quadratic string, bunting triangles, 3 hero shapes with thread loops + sway), showcase (glow, big heart, 5 number pops on the star tips), flying star/heart/rectangle, rectangle long/short side highlights + labels, window glow + side highlights, Bunny's wooden stool, Mithu hat #25 (heart, beats on धक-धक), Golu tip-star inside #g-trunk.
- Windows redrawn as tall rectangles (150×250, no bars) per the script review.
- `hyperframes check`: 0 errors. Snapshots at every shot change looked at (contact sheets in prod/qa). Fixes after snapshot passes: removed a dummy rotation tween that hid the showcase star; garland raised above Golu's cap; garland shapes spaced (no overlap); tip star moved outward and enlarged; "short" label moved above the rectangle.
- Render: hyperframes 0.9.72 render -q delivery (setsid, polled).
