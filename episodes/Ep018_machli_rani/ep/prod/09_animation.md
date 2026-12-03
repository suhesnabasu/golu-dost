# Ep 18 — Animation & build notes

- Built with src/gen_episode.py (one root composition, one paused GSAP timeline registered as `window.__timelines["main"]`), props in src/props18.py, cast from gen_episode_template.py (GOLU v2 + yellow bow-knot, KIDS Pari/Chintu) + Ep16 glossy Mithu.
- `hyperframes check`: 0 errors. Warnings: card contrast on 2 cards (white-stroke text — readable), overlapping ear/ripple tweens (idle loops overridden by actions — intended).
- Bugs found + fixed during the build (for the bible):
  1. GSAP `svgOrigin` with absolute set coordinates (ripples, splash) scaled about a wrong point (origin ≈ 2500 px off) → ripples now tween `attr:{rx,ry}` and splashes only move in y; no scale+svgOrigin on set props.
  2. `svgOrigin:"0 0"` on the fish's rotation/squash wrappers left a residual translate (−19, +13 / +79, −51 px) after the tween → fish rotation uses `transformOrigin:"50% 50%"`; squash/stretch dropped (rotation + arc + tail wag carry the leap).
  3. Groups with a `transform` attribute (lily pads) jumped to the sky when GSAP animated them → outer group keeps the translate, GSAP animates an inner group.
  4. Timeline `onUpdate` callbacks do NOT run when the paused timeline is seeked (events suppressed) — never drive visuals from callbacks.
- Snapshots looked at: 0.05, 0.3, 0.7, 2.4, 7.4, 15.9, 17.9, 23, 25, 28.5, 30.5, 32.6, 33.6, 35.6, 40, 44.5, 48.6, 51.2 s.
